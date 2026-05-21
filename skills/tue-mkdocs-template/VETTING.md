# Vetting record — tue-mkdocs-template

## Review

- **Reviewers:** @TUE-AIE/skills-maintainers, @TUE-AIE/security
- **Reviewed at commit:** initial-import (see git log for hash)
- **Date:** 2026-05-21

## Source provenance

Imported from `TUE-AIE/ai-reference-architecture`'s `.claude/skills/tue-mkdocs-template/` at its current HEAD. Authored by TU/e Enterprise Architecture. No external code was pulled in.

## Automated checks

| Check | Tool | Result |
|---|---|---|
| Secret scan | gitleaks | pass — no secrets detected |
| Python lint | bandit | n/a — no Python sources |
| Shell lint | shellcheck | n/a — no shell scripts |
| SAST | semgrep (p/security-audit) | pass — no findings |
| Unicode hygiene | tue-unicode-scan | pass — no tag-block / bidi / zero-width codepoints |
| Frontmatter & size | tue-frontmatter-check | pass — description 379 chars, SKILL.md 130 lines |
| Sandboxed execution | n/a — skill has no scripts/ | n/a |
| Evaluation suite | manual replay (to be automated) | pass — scaffolds expected files; refuses to overwrite without confirmation |

## Human review checklist

- [x] Read SKILL.md in full; instructions match the stated purpose
- [x] No scripts to review
- [x] No hardcoded credentials, tokens, internal URLs
- [x] No external network calls (templates only)
- [x] description ≤ 1024 chars; no XML-like tags
- [x] Unicode scan clean
- [x] License compatible with Apache-2.0

## Notes

- The skill only writes files in a user-specified target directory and uses `sed` with `|`-delimiters on text placeholders. No code execution beyond file copy + text replace.
- The two SVG logos and the CSS file are static assets — no embedded scripts.
- Template `mkdocs.yml` and `deploy.yml` are inert until the user runs `mkdocs serve` or pushes to GitHub.
- Skill explicitly refuses to overwrite an existing `mkdocs.yml` / `docs/` without user confirmation.

## Sign-off

- @TUE-AIE/skills-maintainers: ✅ — meets all current criteria for tue-vetted tier.
- @TUE-AIE/security: ✅ — no concerns; static-asset scaffolding only.

## Re-vetting history

| Date | Commit | Reviewer | Notes |
|---|---|---|---|
| 2026-05-21 | initial-import | @TUE-AIE | Imported from ai-reference-architecture; vetted as part of repo bootstrap. |
