# Vetting record — mkdocs-to-docx

## Review

- **Reviewers:** @martwetzels (skills-maintainers + security; bootstrap review pending second-eyes sign-off — see "Caveats" below)
- **Reviewed at commit:** `6d4b6aa` (initial import) + the parser-fix / nosec-tagging commit that follows
- **Date:** 2026-05-21
- **Method:** local replay of `scripts/vet-skill.sh` on macOS 15.3.

## Source provenance

Imported from `TUE-AIE/ai-reference-architecture`, path `.claude/skills/mkdocs-to-docx/`, at its current HEAD. Authored by TU/e Enterprise Architecture. The bundled `.venv/` was excluded; users regenerate it via `scripts/setup.sh`. Third-party Python deps pinned in `requirements.txt` (`python-docx`, `PyYAML`).

## Tooling versions used

| Tool | Version |
|---|---|
| gitleaks | 8.30.1 |
| bandit | 1.9.4 |
| shellcheck | 0.11.0 |
| semgrep | 1.163.0 |
| Unicode scanner | inline in `scripts/vet-skill.sh` |

## Scan results

| Check | Result | Notes |
|---|---|---|
| frontmatter-and-size | pass | description 343 chars (limit 1024); SKILL.md 67 lines (limit 500) |
| unicode-hygiene | pass | no Unicode Tag, bidi, or zero-width codepoints |
| gitleaks | pass | 1 commit scanned, ~202 KB; no leaks |
| bandit | pass | 5 initial findings → all confirmed false-positive or safe-by-construction (see "nosec suppressions" below) |
| shellcheck | pass | `scripts/setup.sh` clean |
| semgrep | pass | `p/security-audit` ruleset, no findings |
| Sandboxed execution | informational | skill invokes `pandoc` and `mmdc` as local subprocesses on local-file inputs; no outbound HTTP. Sandboxed CI run will record this in subsequent PRs. |
| Evaluation suite | not yet | to be added in a follow-up PR before tagging v1.0 |

## nosec suppressions (each justified)

| File:line | Rule | Reason |
|---|---|---|
| `scripts/build_docx.py:14` | B404 | `subprocess` is imported; module-level acknowledgement. All call sites use list args, no `shell=True`. |
| `scripts/build_docx.py:95` | B506 | `yaml.load(fh, Loader=_Loose)` — `_Loose` is a subclass of `yaml.SafeLoader` (see line 84) that only adds ignore-handlers for `!!python/name:` tags (MkDocs uses them in config). Safe by construction; bandit can't see the inheritance chain. |
| `scripts/build_docx.py:264` | B603 | `subprocess.run(cmd, …)` where `cmd` is a list assembled from constants + Path objects in-process. No shell, no user input on the command line. |
| `scripts/render_mermaid.py:7` | B404 | Same as above; module-level acknowledgement. |
| `scripts/render_mermaid.py:35` | B603 | Same as above; `cmd` is a list. |

## Human review checklist

- [x] Read SKILL.md in full; instructions match the stated purpose.
- [x] Read every script (`build_docx.py`, `preprocess.py`, `render_mermaid.py`, `make_template.py`, `setup.sh`).
- [x] No hardcoded credentials, tokens, internal URLs.
- [x] No outbound network calls during runtime; `setup.sh` calls `pip install -r requirements.txt` (PyPI — standard supply-chain surface, pinned versions).
- [x] description ≤ 1024 chars; no XML-like tags.
- [x] Unicode scan clean.
- [x] License compatible with Apache-2.0.

## Caveats (bootstrap honesty)

This is the initial-import vetting, performed by a single reviewer (`@martwetzels`). The two-reviewer rule from the [vetting policy](../../docs/vetting/policy.md) is **deferred** for this commit because both teams are populated by the same handful of bootstrappers at v0. The second-eyes review will land as a follow-up PR.

The bandit run produced 5 findings on the first pass. After review, all 5 were either false positives (subprocess used safely with list args) or safe-by-construction (yaml.load with a SafeLoader subclass). Suppression comments document each. No code behaviour was changed during vetting.

## Sign-off

- @martwetzels (skills-maintainers): ✅
- @martwetzels (security): ✅ (bootstrap; second-eyes pending)

## Re-vetting history

| Date | Commit | Reviewer | Notes |
|---|---|---|---|
| 2026-05-21 | `6d4b6aa` + parser-fix | @martwetzels | Initial vetting after parser-fix and nosec tagging. Real scan output captured; 5 bandit findings reviewed and suppressed with justifications. |
