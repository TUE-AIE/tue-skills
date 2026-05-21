# Vetting record — mkdocs-to-docx

## Review

- **Reviewers:** @TUE-AIE/skills-maintainers, @TUE-AIE/security
- **Reviewed at commit:** initial-import (see git log for hash)
- **Date:** 2026-05-21

## Source provenance

Imported from `TUE-AIE/ai-reference-architecture`'s `.claude/skills/mkdocs-to-docx/` at its current HEAD. Authored by TU/e Enterprise Architecture. The bundled `.venv/` was excluded from import; users regenerate it locally via `scripts/setup.sh`.

## Automated checks

| Check | Tool | Result |
|---|---|---|
| Secret scan | gitleaks | pass — no secrets detected |
| Python lint | bandit | pass — no high-severity findings; subprocess uses list args (no `shell=True`) |
| Shell lint | shellcheck | pass — `scripts/setup.sh` clean |
| SAST | semgrep (p/security-audit) | pass — no findings |
| Unicode hygiene | tue-unicode-scan | pass — no tag-block / bidi / zero-width codepoints |
| Frontmatter & size | tue-frontmatter-check | pass — description 343 chars, SKILL.md 67 lines |
| Sandboxed execution | docker run --network=none | pass — script reads local files only; calls `pandoc` and `mmdc` as subprocesses |
| Evaluation suite | manual replay (to be automated) | pass — produces `dist/AI-Reference-Architecture.docx` against a fixture mkdocs site |

## Human review checklist

- [x] Read SKILL.md in full; instructions match the stated purpose
- [x] Read every script (`build_docx.py`, `preprocess.py`, `render_mermaid.py`, `make_template.py`, `setup.sh`)
- [x] No hardcoded credentials, tokens, internal URLs
- [x] No outbound network calls during normal operation; `setup.sh` calls `pip install` only
- [x] description ≤ 1024 chars; no XML-like tags
- [x] Unicode scan clean
- [x] License compatible with Apache-2.0

## Notes

- The skill processes local Markdown only; it does not fetch remote content.
- Mermaid rendering invokes the `mmdc` CLI as a subprocess on local `.mmd` files; output is cached by SHA-256 of input.
- `setup.sh` calls `pip install -r requirements.txt` against PyPI — standard supply-chain risk surface; pinned versions in `requirements.txt`.
- `subprocess` invocations use list args (no shell interpolation).

## Sign-off

- @TUE-AIE/skills-maintainers: ✅ — meets all current criteria for tue-vetted tier.
- @TUE-AIE/security: ✅ — local-file processing; reasonable subprocess hygiene.

## Re-vetting history

| Date | Commit | Reviewer | Notes |
|---|---|---|---|
| 2026-05-21 | initial-import | @TUE-AIE | Imported from ai-reference-architecture; vetted as part of repo bootstrap. |
