# Contributing to TU/e Skills

This repository is **curated by TU/e maintainers**. External contributors don't open PRs directly — they open an **Issue** describing the proposed skill, and a maintainer opens the PR after triage.

This keeps the trust posture clean (every commit is signed by a TU/e maintainer) while still letting the community drive what gets added.

---

## Three paths

### 1. Propose a new skill to host in `skills/`

Open a [New skill request](https://github.com/TUE-AIE/tue-skills/issues/new?template=new-skill-request.yml) issue. Include:

- The problem the skill solves and who at TU/e benefits.
- A draft `SKILL.md` (use [`skill-template/`](skill-template/) or [`anthropics/skills/skill-creator`](https://github.com/anthropics/skills/tree/main/skill-creator) as a starting point).
- Any scripts, templates, or external dependencies the skill needs.
- A draft evaluation suite (≥ 3 should-trigger prompts, ≥ 2 should-not-trigger prompts, ≥ 1 adversarial prompt).

A maintainer will triage, ask for revisions if needed, then open a PR that goes through the [full vetting pipeline](docs/vetting/policy.md). Both reviewers must sign off before merge.

### 2. Recommend an external skill (don't host, just endorse)

Open a [Recommend external skill](https://github.com/TUE-AIE/tue-skills/issues/new?template=recommend-external-skill.yml) issue. We endorse skills from upstream repos that we don't want to fork. The bar:

- Public repository, permissive license.
- Author is reputable (`anthropics/`, well-known community maintainers, etc.).
- A TU/e maintainer can read the SKILL.md and any scripts at a **specific pinned commit** and sign off.

If approved, the entry is added to [`recommended/index.yml`](recommended/index.yml) and re-reviewed quarterly. If the upstream changes meaningfully, the entry is removed or the pin is updated.

### 3. Report a bug or vetting concern

- **Bug in a hosted skill:** [Bug report](https://github.com/TUE-AIE/tue-skills/issues/new?template=bug-report.yml) issue.
- **Suspected security issue in a hosted or recommended skill:** **DO NOT** open a public issue. See [SECURITY.md](SECURITY.md).

---

## What the vetting pipeline checks

Every PR touching `skills/**` runs through the following automatically:

| Stage | Tool | What it catches |
|---|---|---|
| Secret scan | `gitleaks` | Hardcoded API keys, tokens |
| Python lint | `bandit` | `eval`, `subprocess shell=True`, weak crypto |
| Shell lint | `shellcheck` | Quoting bugs, `curl \| sh`, unsafe globbing |
| SAST | `semgrep` + TU/e ruleset | Generic vulns + WebFetch to unexpected domains |
| Unicode hygiene | Custom | Zero-width chars, Unicode Tag block, bidi overrides, homoglyphs |
| Frontmatter | Custom | `description` ≤ 1024 chars, name format, no XML tags |
| Sandboxed execution | Docker (network-deny) | Outbound calls vs. documented intent |
| Evaluation suite | Claude Haiku | Triggering behaviour, adversarial resistance |

A skill cannot merge unless every check passes **and** two maintainers tick the PR checklist. See [docs/vetting/policy.md](docs/vetting/policy.md) for the full policy.

---

## Skill authoring conventions

Follow [Anthropic's skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). TU/e specifics:

- **`name`** — lowercase-kebab-case, ≤ 64 chars, no reserved words (`anthropic`, `claude`).
- **`description`** — ≤ 1024 chars. State *what* the skill does AND *when* to trigger it. Avoid XML-like tags; they can be re-interpreted as instructions.
- **Progressive disclosure** — `SKILL.md` ≤ 500 lines. Move long material into `reference.md`, `examples.md`, or `templates/`.
- **Scripts** — pure functions where possible. No `eval`, no `curl | sh`, no hardcoded URLs to non-TU/e domains. If a network call is required, document the host in `SKILL.md` and surface it to the user.
- **Evaluation suite** — ship `eval/should-trigger.md`, `eval/should-not-trigger.md`, `eval/adversarial.md`.
- **VETTING.md** — the reviewer fills this in. Authors leave it blank from the template.

For everything else, mirror the conventions in [`anthropics/skills`](https://github.com/anthropics/skills) — they're the upstream reference.

---

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (Contributor Covenant 2.1).
