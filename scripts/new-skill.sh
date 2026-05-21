#!/usr/bin/env bash
# Scaffold a new skill from skill-template/ into skills/<name>/.
# Usage: bash scripts/new-skill.sh <skill-name>

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "usage: $0 <skill-name>" >&2
    exit 64
fi

name="$1"

# Lowercase-kebab-case, max 64 chars, no reserved words.
if ! [[ "$name" =~ ^[a-z][a-z0-9-]{1,62}[a-z0-9]$ ]]; then
    echo "error: skill name must be lowercase-kebab-case, 3-64 chars, start with a letter" >&2
    exit 65
fi

if [[ "$name" == "anthropic" || "$name" == "claude" || "$name" == anthropic-* || "$name" == claude-* ]]; then
    echo "error: reserved name" >&2
    exit 65
fi

repo_root="$(git rev-parse --show-toplevel)"
src="$repo_root/skill-template"
dst="$repo_root/skills/$name"

if [[ -e "$dst" ]]; then
    echo "error: $dst already exists" >&2
    exit 66
fi

cp -R "$src" "$dst"
rm -f "$dst/README.md"  # the template's README is about the template itself

# Replace the placeholder skill name in the obvious places.
# Reviewer will replace the rest by hand to keep this script dumb and safe.
if [[ "$(uname)" == "Darwin" ]]; then
    sed -i '' "s/{{SKILL_NAME}}/$name/g" "$dst/SKILL.md" "$dst/VETTING.md"
else
    sed -i "s/{{SKILL_NAME}}/$name/g" "$dst/SKILL.md" "$dst/VETTING.md"
fi

cat <<EOF
Created skills/$name/ from the template.

Next steps:
  1. Edit skills/$name/SKILL.md and fill in the remaining {{PLACEHOLDERS}}.
  2. Add scripts/ and templates/ if needed.
  3. Add eval/should-trigger.md, eval/should-not-trigger.md, eval/adversarial.md.
  4. Open a "New skill request" issue (see CONTRIBUTING.md).
  5. Do NOT fill in VETTING.md — the reviewer does that at merge time.
EOF
