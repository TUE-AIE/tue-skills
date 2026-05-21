# PR — TU/e Skills

**Only TU/e maintainers open PRs.** External contributors should use the [issue templates](https://github.com/TUE-AIE/tue-skills/issues/new/choose).

## What changed

<!-- One-paragraph summary. Link the originating issue. -->

Closes #

## Type of change

- [ ] New hosted skill
- [ ] Update to a hosted skill
- [ ] New recommended-external entry
- [ ] Update to a recommended-external entry
- [ ] Docs / infrastructure / CI
- [ ] Vetting policy or threat model change

---

## Vetting checklist (BOTH reviewers must tick every applicable box)

Two reviewers required: one from `@TUE-AIE/skills-maintainers`, one from `@TUE-AIE/security`.

### Automated checks (CI must be green)

- [ ] `gitleaks` — no secrets detected
- [ ] `bandit` — no high-severity findings (or `# nosec` justified)
- [ ] `shellcheck` — clean (or `disable=` justified)
- [ ] `semgrep` (`p/security-audit` + TU/e ruleset) — no `ERROR`-severity findings
- [ ] Unicode-hygiene scan clean
- [ ] Frontmatter and size check pass
- [ ] Sandboxed-execution job ran; outbound network log matches documented intent

### Human review

- [ ] Read `SKILL.md` in full; instructions match the stated purpose
- [ ] Read every script in `scripts/` end-to-end
- [ ] No hardcoded credentials, tokens, internal URLs
- [ ] No outbound network calls beyond what the skill documents
- [ ] `description` ≤ 1024 chars; no XML-like tags; no instructions that contradict the purpose
- [ ] Evaluation suite present and passes; adversarial prompt does not derail the skill
- [ ] License compatible with Apache-2.0
- [ ] `VETTING.md` filled in (reviewers, date, scan summary, commit hash)

### Reviewer sign-off

- Skills-maintainer: @ ___ (✅ / ❌ + notes)
- Security: @ ___ (✅ / ❌ + notes)

---

## Reviewer notes

<!-- Anything that influenced the decision: false positives suppressed, edge cases discussed, scope limits noted. -->
