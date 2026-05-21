#!/usr/bin/env bash
# One-time setup for the mkdocs-to-docx skill.
# Creates .venv and installs Python deps. Checks for pandoc and mmdc and
# prints install commands if missing (does not install them).

set -euo pipefail

skill_dir="$(cd "$(dirname "$0")/.." && pwd)"
venv="$skill_dir/.venv"

if [ ! -d "$venv" ]; then
  echo "Creating virtualenv at $venv"
  python3 -m venv "$venv"
fi

"$venv/bin/pip" install --quiet --upgrade pip
"$venv/bin/pip" install --quiet -r "$skill_dir/requirements.txt"

missing=()
command -v pandoc >/dev/null 2>&1 || missing+=("pandoc — install: brew install pandoc")
command -v mmdc   >/dev/null 2>&1 || missing+=("mmdc   — install: npm install -g @mermaid-js/mermaid-cli")

if [ "${#missing[@]}" -ne 0 ]; then
  echo
  echo "Missing system tools:"
  for m in "${missing[@]}"; do echo "  - $m"; done
  exit 1
fi

echo "Setup complete. Run: $venv/bin/python $skill_dir/scripts/build_docx.py"
