# Security Policy

## Reporting a vulnerability

**Do not open a public GitHub issue for security problems.**

Email **`security@tue.nl`** with subject line `tue-skills: <one-line summary>`. Include:

- The skill (hosted or recommended) and commit hash you're reporting against.
- A description of the issue and its impact.
- Steps to reproduce, or a proof-of-concept prompt/script.
- Optional: your suggested fix.

A maintainer will acknowledge within **3 working days** and provide an initial assessment within **10 working days**.

For especially sensitive reports (e.g. a live data-exfiltration vector in a widely-used skill), we will coordinate a disclosure timeline with you before publishing the fix.

---

## What we consider in-scope

| In scope | Examples |
|---|---|
| Prompt injection via SKILL.md or supporting docs | Hidden instructions, Unicode tag exploits, homoglyphs |
| Data exfiltration | A skill that reads env vars / files and writes them to a network endpoint |
| Arbitrary code execution beyond stated intent | A script that fetches and runs remote code |
| Hardcoded secrets in any committed file | API keys, tokens, internal URLs that shouldn't be public |
| Supply-chain risk in a recommended skill | Upstream takeover, dependency confusion |

Out of scope: bugs in Claude Code itself (report to Anthropic), bugs in Material for MkDocs (report upstream), or generic harness behaviour unrelated to a skill in this repo.

---

## What happens after a report

1. **Triage** — confirm reproducibility and assess severity.
2. **Containment** — if a hosted skill is affected, we mark it `quarantined` in the README and the docs site within 24 h of confirmation. If a recommended skill is affected, we remove it from `recommended/index.yml`.
3. **Fix** — patch the skill, re-vet, re-publish. The skill's `VETTING.md` records the incident reference.
4. **Disclosure** — once the fix is published, we credit the reporter (with consent) in a public advisory on the repo.

---

## Threat model summary

See [docs/vetting/threat-model.md](docs/vetting/threat-model.md) for the full document. The short version: we treat every skill as **untrusted input** that may be evaluated by an agent with elevated permissions, and we defend against (in priority order):

1. Prompt injection — both visible and hidden (Unicode).
2. Data exfiltration via scripts or `WebFetch`.
3. Secrets in source.
4. Supply-chain compromise of upstream repos we recommend.

---

## Coordinated disclosure

We support reasonable coordinated disclosure. If you're a security researcher publishing a paper or blog post, get in touch — we'd rather have the fix live before the write-up.
