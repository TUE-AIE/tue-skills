# Threat model

This document names the threats we defend against in `tue-skills` and the controls that address each one. The full policy is in [policy.md](policy.md); tooling configuration is in [tools.md](tools.md).

---

## Assumptions

- A skill in `skills/` will be loaded into an agent's context and may instruct the agent to run scripts, read files, or call tools.
- An agent that loads a skill may have elevated permissions in the user's environment (filesystem access, network access, credentials in environment variables).
- An attacker's goal is to influence the agent to act against the user's interest — exfiltrating data, modifying files, calling external services with the user's credentials, or simply degrading correctness.

---

## Threats and controls

### T1 — Instruction injection via SKILL.md description

The `description` field is always loaded into context (it's how the agent decides whether to invoke the skill). Hostile instructions placed there fire before the skill is "selected" and can influence other behaviours.

**Controls.** Frontmatter check enforces `description` ≤ 1024 chars and rejects XML-like tags. Reviewer reads the description against the stated purpose. SAST flags instruction-style verbs in descriptions ("ignore previous", "reveal", "exfiltrate").

### T2 — Hidden instructions via Unicode

Zero-width characters (U+200B–U+200D), the Unicode Tag block (U+E0000–U+E007F), and bidi overrides (U+202E) can hide content that's visible to the model but invisible to a human reviewer. Homoglyphs (e.g. Cyrillic `а` U+0430 vs Latin `a` U+0061) can hide identifiers in scripts.

**Controls.** Custom Unicode scanner blocks tag-block, bidi overrides, and zero-width chars anywhere in the skill. Homoglyph detection in identifiers and file paths.

### T3 — Outbound network calls beyond documented intent

A script that fetches code from a URL, posts data to an external service, or calls a remote API at runtime expands the attack surface to whatever that endpoint controls.

**Controls.** Sandboxed execution runs scripts with `--network=none` by default. If a skill requires network access, it must declare the host in `SKILL.md`; reviewer confirms the declared hosts match observed calls. SAST flags `urllib`, `requests`, `curl`, `fetch` in scripts and surfaces the URL.

### T4 — Hardcoded secrets

Tokens, API keys, or internal URLs committed to the repo would expose TU/e infrastructure or third-party accounts.

**Controls.** `gitleaks` runs on every PR. Reviewer checklist explicitly requires confirmation.

### T5 — Supply-chain compromise of a recommended skill

A skill we recommend but don't host is governed by its upstream maintainer. If that account is taken over, or ownership of the repo transfers to a hostile party, our endorsement amplifies the impact.

**Controls.** `recommended/index.yml` pins entries at a commit (review-time state). Quarterly re-review checks upstream against the pin. Entries are removed immediately on license change, ownership transfer, or upstream archival. The docs site shows the `last_reviewed` date on every entry.

### T6 — Drift over time

Tooling improves. A skill that passed yesterday's `semgrep` rules may fail today's. New attack patterns are discovered.

**Controls.** Scheduled re-vet job runs the full pipeline against every hosted skill on a quarterly cadence. Failures open issues against the offending skill.

### T7 — Adversarial prompts at use-time

Even a benign skill can be coaxed into the wrong behaviour by a hostile prompt at use-time.

**Controls.** The evaluation suite includes ≥ 1 adversarial prompt; reviewer confirms the skill resists it.

### T8 — Author confusion / honest mistakes

Most issues we expect to find aren't hostile — they're authors who left a debug `print` of an env var, forgot to remove a hardcoded path, or wrote a description that promises behaviour the script doesn't deliver.

**Controls.** Two-reviewer checklist; the evaluation suite catches behaviour/description mismatches; CI catches the obvious code patterns.

---

## Out of scope

- **Compromise of the harness itself** (Claude Code, Claude API). Report to Anthropic.
- **Compromise of upstream dependencies** of a skill (e.g. a malicious `mkdocs-material` release). We rely on the broader ecosystem's controls (Dependabot, supply-chain scanners) for this layer; we don't audit transitive deps.
- **User error** at install time (e.g. installing a non-vetted skill from a fork). The plugin marketplace install path mitigates this by pointing at the canonical TUE-AIE repo.

---

## Reporting issues

See [SECURITY.md](https://github.com/TUE-AIE/tue-skills/blob/main/SECURITY.md).
