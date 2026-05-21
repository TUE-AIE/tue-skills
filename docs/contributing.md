# Contributing

This page summarises the contribution model for the docs site. The authoritative source is [CONTRIBUTING.md](https://github.com/TUE-AIE/tue-skills/blob/main/CONTRIBUTING.md) in the repository.

---

## Three paths

1. **Propose a new skill to host.** Open a [New skill request](https://github.com/TUE-AIE/tue-skills/issues/new?template=new-skill-request.yml) issue. Include a draft `SKILL.md`, any scripts, and a draft evaluation suite.
2. **Recommend an external skill.** Open a [Recommend external skill](https://github.com/TUE-AIE/tue-skills/issues/new?template=recommend-external-skill.yml) issue. Link to the upstream repo + a specific commit.
3. **Report a bug or vetting concern.** [Bug report](https://github.com/TUE-AIE/tue-skills/issues/new?template=bug-report.yml) for functional bugs. For suspected security issues, see [SECURITY.md](https://github.com/TUE-AIE/tue-skills/blob/main/SECURITY.md) — do not open a public issue.

External contributors do **not** open PRs directly. A TU/e maintainer opens the PR after triaging the issue, and the PR goes through the full [vetting pipeline](vetting/policy.md). This keeps commits to `main` signed by TU/e maintainers.

---

## Authoring conventions

- Start from `skill-template/` or Anthropic's [`skill-creator`](https://github.com/anthropics/skills/tree/main/skill-creator).
- `name` lowercase-kebab-case, ≤ 64 chars, no reserved words (`anthropic`, `claude`).
- `description` ≤ 1024 chars; state what + when to trigger.
- `SKILL.md` ≤ 500 lines.
- Ship `eval/should-trigger.md`, `eval/should-not-trigger.md`, `eval/adversarial.md`.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](https://github.com/TUE-AIE/tue-skills/blob/main/CODE_OF_CONDUCT.md).
