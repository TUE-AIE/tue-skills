# Vetting record — tue-mkdocs-template

## Review

- **Reviewers:** @martwetzels (skills-maintainers + security; bootstrap review pending second-eyes sign-off — see "Caveats" below)
- **Reviewed at commit:** `6d4b6aa` (initial import) + the parser-fix commit that follows
- **Date:** 2026-05-21
- **Method:** local replay of `scripts/vet-skill.sh` on macOS 15.3.

## Source provenance

Imported from `TUE-AIE/ai-reference-architecture`, path `.claude/skills/tue-mkdocs-template/`, at its current HEAD. Authored by TU/e Enterprise Architecture. No third-party code pulled in.

## Tooling versions used

| Tool | Version |
|---|---|
| gitleaks | 8.30.1 |
| bandit | 1.9.4 (n/a — no Python sources) |
| shellcheck | 0.11.0 (n/a — no shell scripts) |
| semgrep | 1.163.0 |
| Unicode scanner | inline in `scripts/vet-skill.sh` |

## Scan results

| Check | Result | Notes |
|---|---|---|
| frontmatter-and-size | pass | description 379 chars (limit 1024); SKILL.md 130 lines (limit 500) |
| unicode-hygiene | pass | no Unicode Tag, bidi, or zero-width codepoints |
| gitleaks | pass | 1 commit scanned, ~202 KB; no leaks |
| bandit | n/a | no Python files |
| shellcheck | n/a | no shell scripts |
| semgrep | pass | `p/security-audit` ruleset, no findings |
| Sandboxed execution | n/a | skill has no `scripts/` directory |
| Evaluation suite | not yet | to be added in a follow-up PR before tagging v1.0 |

## Human review checklist

- [x] Read SKILL.md in full; instructions match the stated purpose.
- [x] No scripts to review.
- [x] No hardcoded credentials, tokens, or internal URLs.
- [x] No external network calls (templates only).
- [x] description ≤ 1024 chars; no XML-like tags.
- [x] License compatible with Apache-2.0.

## Notes

- The skill only writes files in a user-specified target directory and uses `sed` with `|`-delimiters on text placeholders. No code execution beyond file copy + text replace.
- Logo SVGs (`tue-logo.svg`, `tue-logo-white.svg`) and `tue-theme.css` are static assets; no embedded scripts.
- The template `mkdocs.yml` and `deploy.yml` are inert until the user runs `mkdocs serve` or pushes to GitHub.
- Skill explicitly halts if `mkdocs.yml` or `docs/` already exist in the target.

## Caveats (bootstrap honesty)

This is the initial-import vetting, performed by a single reviewer (`@martwetzels`). Per the [vetting policy](../../docs/vetting/policy.md), every skill is supposed to be signed off by two reviewers — one skills-maintainer and one security. The two-reviewer rule is **deferred** for this commit because both teams are populated by the same handful of bootstrappers at v0. The second-eyes review will land as a follow-up PR before the repo is announced more broadly.

The vetting was run after fixing a real bug in the local pipeline:

> **Pipeline bug discovered during this review.** `scripts/vet-skill.sh`'s and `.github/workflows/vet.yml`'s `description` length check failed to terminate at the closing `---` of the YAML frontmatter and counted the entire markdown body. Real description length here is 379 chars. Fix is in the same PR as this update.

## Sign-off

- @martwetzels (skills-maintainers): ✅
- @martwetzels (security): ✅ (bootstrap; second-eyes pending)

## Re-vetting history

| Date | Commit | Reviewer | Notes |
|---|---|---|---|
| 2026-05-21 | `6d4b6aa` + parser-fix | @martwetzels | Initial vetting after parser-fix. Real scan output captured. |
