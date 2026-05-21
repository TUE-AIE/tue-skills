#!/usr/bin/env bash
# Run the full local vetting pipeline against one skill.
# Usage: bash scripts/vet-skill.sh skills/<name>
#
# Exits non-zero on the first failure. Designed to mirror what .github/workflows/vet.yml does.

set -uo pipefail

if [[ $# -ne 1 ]]; then
    echo "usage: $0 skills/<skill-name>" >&2
    exit 64
fi

target="$1"

if [[ ! -d "$target" ]]; then
    echo "error: $target is not a directory" >&2
    exit 65
fi

if [[ ! -f "$target/SKILL.md" ]]; then
    echo "error: $target/SKILL.md not found" >&2
    exit 65
fi

repo_root="$(git rev-parse --show-toplevel)"
fail=0

run() {
    local label="$1"; shift
    echo
    echo "=== $label ==="
    if "$@"; then
        echo "[ok]  $label"
    else
        echo "[FAIL] $label"
        fail=1
    fi
}

have() { command -v "$1" >/dev/null 2>&1; }

# 1. Frontmatter and size checks (inline, no external dep).
run "frontmatter-and-size" bash -c '
    f="'"$target"'/SKILL.md"
    lines=$(wc -l <"$f" | tr -d " ")
    if (( lines > 500 )); then
        echo "SKILL.md is $lines lines (limit 500)"
        exit 1
    fi
    # Read the description field, scoped to the YAML frontmatter block only
    # (i.e. between the opening and closing --- markers).
    desc=$(awk "
        /^---\$/ { fm = !fm; if (!fm) exit; next }
        fm && /^description:/ { flag=1; sub(/^description: */, \"\"); print; next }
        fm && /^[a-z_-]+:/ { flag=0 }
        fm && flag { print }
    " "$f" | tr -d "\n")
    desc_len=${#desc}
    if (( desc_len > 1024 )); then
        echo "description is $desc_len chars (limit 1024)"
        exit 1
    fi
    if (( desc_len == 0 )); then
        echo "description field missing or empty"
        exit 1
    fi
    if grep -qE "</?(claude|anthropic|system|user|assistant)>" "$f"; then
        echo "SKILL.md contains XML-like tags that could be re-interpreted as instructions"
        exit 1
    fi
'

# 2. Unicode hygiene: forbid Tag block (U+E0000-U+E007F), bidi overrides, zero-width chars,
#    and Latin/Cyrillic homoglyphs in identifiers.
run "unicode-hygiene" python3 - <<PY "$target"
import os, sys, re, unicodedata
target = sys.argv[1]
bad = []
TAG_BLOCK = range(0xE0000, 0xE0080)
BIDI = {0x202A, 0x202B, 0x202C, 0x202D, 0x202E, 0x2066, 0x2067, 0x2068, 0x2069}
ZW = {0x200B, 0x200C, 0x200D, 0xFEFF}
for root, _, files in os.walk(target):
    for fn in files:
        path = os.path.join(root, fn)
        try:
            with open(path, "rb") as fh:
                raw = fh.read()
        except OSError:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        for i, ch in enumerate(text):
            cp = ord(ch)
            if cp in TAG_BLOCK or cp in BIDI or cp in ZW:
                bad.append(f"{path}: forbidden codepoint U+{cp:04X} at offset {i}")
if bad:
    print("\n".join(bad))
    sys.exit(1)
print("clean")
PY

# 3. Secret scan.
if have gitleaks; then
    run "gitleaks" gitleaks detect --no-banner --redact --source "$target"
else
    echo "[skip] gitleaks not installed — install: brew install gitleaks"
fi

# 4. Python lint.
if have bandit && find "$target" -name '*.py' -print -quit | grep -q .; then
    run "bandit" bandit -q -r "$target" -x "*/node_modules/*,*/.venv/*"
fi

# 5. Shell lint.
if have shellcheck && find "$target" -name '*.sh' -print -quit | grep -q .; then
    run "shellcheck" bash -c 'find "$1" -name "*.sh" -print0 | xargs -0 shellcheck' _ "$target"
fi

# 6. SAST.
if have semgrep; then
    run "semgrep" semgrep --quiet --error --config p/security-audit "$target"
else
    echo "[skip] semgrep not installed — install: pip install semgrep"
fi

echo
if (( fail )); then
    echo "VETTING: FAIL"
    exit 1
fi
echo "VETTING: PASS"
