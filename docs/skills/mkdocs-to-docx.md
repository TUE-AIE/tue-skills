# mkdocs-to-docx

Converts a MkDocs documentation site into a single consolidated, TU/e-branded `.docx` for institutional review and circulation.

**Status:** ✅ tue-vetted (last reviewed 2026-05-21)
**Source:** [`skills/mkdocs-to-docx/`](https://github.com/TUE-AIE/tue-skills/tree/main/skills/mkdocs-to-docx)
**License:** Apache-2.0

---

## When to use

Trigger phrases: "export to Word", "build a docx", "generate a Word document", "convert mkdocs to Word", "export docs to .docx", "make a Word version".

## One-time setup

```sh
.claude/skills/mkdocs-to-docx/scripts/setup.sh
```

Creates `.venv/`, installs Python deps, and checks for `pandoc` + `mmdc`. If either is missing, the script prints the install command and exits non-zero.

System prerequisites:

- `pandoc` — `brew install pandoc`
- `mmdc` (Mermaid CLI) — `npm install -g @mermaid-js/mermaid-cli`

## Usage

From the MkDocs project root:

```sh
.claude/skills/mkdocs-to-docx/.venv/bin/python \
  .claude/skills/mkdocs-to-docx/scripts/build_docx.py
```

Output: `dist/<site-name>.docx`.

Flags:

- `--output PATH` — override output path.
- `--no-cache` — re-render every Mermaid diagram (otherwise cached by content hash in `build/docx/mermaid/`).

## What it does

1. Parses `mkdocs.yml` to get chapter order, site name, description, copyright.
2. For each chapter:
    - Renders Mermaid fences to PNG via `mmdc` (cached by SHA-256).
    - Translates `pymdownx` admonitions (`!!! note "Title"`) to pandoc fenced divs.
    - Rewrites custom HTML classes (`.domain-card`, `.req-legal`) to pandoc-friendly equivalents that pick up Word template styles.
    - Rewrites cross-file links (`02-x.md#anchor`) to in-doc anchors.
    - Demotes headings by one level so each chapter starts at H2.
3. Concatenates a cover page + chapters into `build/docx/combined.md`.
4. Calls `pandoc` with `--reference-doc=templates/tue-template.docx` and `--toc`.
5. Post-processes the `.docx` to force TOC field update on first open.

## Dependencies

- Python: `python-docx >= 1.1`, `PyYAML >= 6.0` (pinned in `requirements.txt`).
- System: `pandoc`, `mmdc`.

## Vetting status

- **Last reviewed:** 2026-05-21
- **Reviewers:** TU/e skills-maintainers + TU/e security
- **Sandboxed execution:** ran with `--network=none`; local-file processing only.
- **Record:** [`skills/mkdocs-to-docx/VETTING.md`](https://github.com/TUE-AIE/tue-skills/blob/main/skills/mkdocs-to-docx/VETTING.md)

## Troubleshooting

- **"mmdc not found"** — `npm install -g @mermaid-js/mermaid-cli` (requires Node).
- **Mermaid block fails to render** — the script keeps a copy of the offending `.mmd` in `build/docx/mermaid/failed/`. Fix the source markdown.
- **Admonition body missing** — `pymdownx` requires the body indented by 4 spaces under `!!! note`.
- **TOC empty on open** — in Word: right-click TOC → Update Field.
