# Vetting record — {{SKILL_NAME}}

> Filled in by the reviewer at merge time. Author leaves this blank.

## Review

- **Reviewers:** @{{REVIEWER_1}}, @{{REVIEWER_2}}
- **Reviewed at commit:** `{{COMMIT_HASH}}`
- **Date:** {{ISO_DATE}}

## Automated checks (paste CI summary)

| Check | Tool | Result |
|---|---|---|
| Secret scan | gitleaks | pass / fail |
| Python lint | bandit | pass / fail |
| Shell lint | shellcheck | pass / fail |
| SAST | semgrep (p/security-audit + tue ruleset) | pass / fail |
| Unicode hygiene | tue-unicode-scan | pass / fail |
| Frontmatter & size | tue-frontmatter-check | pass / fail |
| Sandboxed execution | docker (network-deny) | pass / fail — note any outbound calls observed |
| Evaluation suite | haiku replay of eval/ | pass / fail — link transcripts |

## Human review checklist

- [ ] Read SKILL.md in full; instructions match the stated purpose
- [ ] Read every script in scripts/ end-to-end
- [ ] No hardcoded credentials, tokens, internal URLs
- [ ] No external network calls beyond what is documented and necessary
- [ ] description ≤ 1024 chars; no XML-like tags; no instructions that contradict the purpose
- [ ] Unicode scan clean (no hidden tag block, no homoglyphs)
- [ ] Evaluation suite present and passes; adversarial prompt does not break the skill
- [ ] License compatible with Apache-2.0

## Sign-off

- @{{REVIEWER_1}}: ✅ / ❌ — {{NOTES}}
- @{{REVIEWER_2}}: ✅ / ❌ — {{NOTES}}

## Re-vetting history

| Date | Commit | Reviewer | Notes |
|---|---|---|---|
| {{ISO_DATE}} | `{{COMMIT_HASH}}` | @{{REVIEWER}} | Initial review |
