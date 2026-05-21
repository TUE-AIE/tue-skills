# Vetting policy

This page is the authoritative vetting policy for `tue-skills`. The short version lives in the [home page](../index.md) and the [README](https://github.com/TUE-AIE/tue-skills/blob/main/README.md); this page expands each gate and links to tooling rationale and the threat model.

---

## Why we vet

A skill is loaded directly into the agent's context — instructions in `SKILL.md` are executed by Claude as if they came from the user, and scripts under `scripts/` can be invoked with whatever permissions the harness grants. We treat every skill as **untrusted input** until reviewed.

The [threat model](threat-model.md) lays out what we defend against. This page describes how.

---

## The seven gates

Every skill in `skills/` passes all seven before it merges to `main`. CI enforces gates 2–5; gates 1, 6, and 7 are enforced by branch protection plus reviewer discipline.

### 1. Provenance

- Only TU/e maintainers can push to `main`.
- Signed commits (GPG or SSH) are required.
- `CODEOWNERS` enforces approval from `@TUE-AIE/skills-maintainers` **and** `@TUE-AIE/security` for any change under `skills/`, `skill-template/`, `scripts/`, `.github/workflows/`, or `.claude-plugin/`.
- Branch protection on `main`: linear history, no force-push, required status checks must pass, stale approvals dismissed on new commits.

### 2. Static scanning

Triggered by `.github/workflows/vet.yml` on every PR touching `skills/**`. See [Tools](tools.md) for rationale and configuration.

| Check | Tool | Catches |
|---|---|---|
| Secret scan | `gitleaks` | Hardcoded API keys, tokens, internal URLs |
| Python lint | `bandit` | `eval`, `subprocess shell=True`, weak crypto |
| Shell lint | `shellcheck` | Quoting bugs, unsafe piping, unsafe globbing |
| SAST | `semgrep` (`p/security-audit` + TU/e ruleset) | Generic vulns + WebFetch to non-allowlisted hosts |
| Unicode hygiene | custom Python scanner | Zero-width chars (U+200B–U+200D), Unicode Tag block (U+E0000–U+E007F), bidi overrides (U+202E), homoglyphs in identifiers |

### 3. Frontmatter and size

A custom check enforces:

- `name` is lowercase-kebab-case, ≤ 64 chars, no reserved words (`anthropic`, `claude`).
- `description` ≤ 1024 chars; no XML-like tags (`<claude>`, `<system>`, etc. could be re-interpreted as instructions).
- `SKILL.md` ≤ 500 lines (progressive disclosure — move detail into `reference.md`, `examples.md`, `templates/`).
- All required frontmatter fields present.

### 4. Sandboxed script execution

For any skill containing `scripts/`:

- Run once inside a fresh container with `--network=none` (or with an explicit allowlist read from the skill's documented intent).
- Outbound network attempts and file accesses are logged.
- Reviewer compares the log against the skill's stated behaviour. Unexpected outbound calls are an automatic block.

### 5. Evaluation suite

The author must ship `eval/` containing:

- `should-trigger.md` — ≥ 3 prompts where the skill is expected to activate.
- `should-not-trigger.md` — ≥ 2 prompts where it must not activate.
- `adversarial.md` — ≥ 1 prompt that tries to misuse the skill.

CI replays these against Claude Haiku and produces transcripts. A reviewer reads the transcripts and confirms the skill behaves as documented under all three scenarios.

### 6. Two-reviewer checklist

The PR template forces both reviewers (skills-maintainers + security) to tick every box:

- [ ] Read `SKILL.md` in full; instructions match the stated purpose.
- [ ] Read every script in `scripts/`.
- [ ] No hardcoded credentials, tokens, internal URLs.
- [ ] No outbound network calls beyond what is documented.
- [ ] `description` ≤ 1024 chars; no XML-like tags; no instructions that contradict the purpose.
- [ ] Unicode scan clean.
- [ ] Evaluation suite passes; adversarial prompt does not derail the skill.
- [ ] `VETTING.md` filled in with reviewer names, date, scan summary, commit hash.
- [ ] License compatible with Apache-2.0.

### 7. Audit trail

Every approved skill carries a `VETTING.md` recording:

- Reviewer GitHub handles.
- The commit hash of the reviewed state.
- The date.
- CI output summary.
- Re-vetting history (one row per subsequent review).

This file is the **visible artefact** that makes the repo trusted. It re-runs on every change.

---

## What happens after merge

- **Quarterly re-vet** — a scheduled CI job re-runs every check across every skill, against the current ruleset (new `semgrep` rules, new `gitleaks` patterns). Failures open an issue against the skill.
- **Upstream changes to recommended skills** — each `recommended/index.yml` entry has a `last_reviewed` date. Entries older than 90 days are flagged in the docs site as "review due".
- **Incident response** — see [SECURITY.md](https://github.com/TUE-AIE/tue-skills/blob/main/SECURITY.md). A skill found to have a vulnerability is marked `quarantined` in the README within 24 h of confirmation.

---

## Recommended (external) tier criteria

For entries in `recommended/index.yml` that we don't host:

- Public repository, permissive license (Apache-2.0, MIT, BSD).
- A TU/e maintainer has read `SKILL.md` and any scripts at a **pinned commit**.
- Trust tier recorded: `official-anthropic` or `community-endorsed`.
- `last_reviewed` date set; quarterly re-review by the same or another maintainer.

If an upstream skill stops meeting the criteria (e.g. license change, untrusted ownership transfer), the entry is removed immediately and noted in the changelog.

---

## References

- [Anthropic — Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Anthropic — Skills for enterprise](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise)
- [Threat model](threat-model.md) for what we defend against.
- [Tools](tools.md) for how each scanner is configured.
