# TU/e Skills

!!! warning "Work in progress — exploratory project"
    **Last updated 2026-05-21.** This repository is a TU/e exploration of how a curated agent-skills registry could work in practice. The vetting pipeline, skill catalogue, and governance model are evolving; expect breaking changes. Skills hosted here are usable but should be considered preview-quality until v1.0. Feedback and use-case suggestions are welcome via the [issue tracker](https://github.com/TUE-AIE/tue-skills/issues).

A curated, TU/e-vetted registry of [agent skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) for Claude Code, the Claude API, Cursor, Gemini CLI, and other compatible harnesses.

This site is maintained by Eindhoven University of Technology. Every hosted skill is reviewed by two TU/e maintainers and passes a static-analysis + sandboxed-execution pipeline before it appears here.

**Repository:** <https://github.com/TUE-AIE/tue-skills>

---

## Compatibility — is this Claude-only?

The **SKILL.md format** (Markdown + YAML frontmatter, progressive disclosure) is cross-platform: the files in this repo are usable in Claude Code, the Claude API, claude.ai, Cursor, Gemini CLI, Codex CLI, and Antigravity. The **ecosystem features** (auto-invocation, the `/skills` menu, plugin marketplaces) are Claude-specific. The closest vendor-neutral standard is [MCP](https://modelcontextprotocol.io), but MCP is for *tool access*, not *procedural knowledge* — skills and MCP are complementary. See [Compatibility](compatibility.md) for harness-by-harness instructions.

---

## Skills hosted here

| Skill | Purpose | Status |
|---|---|---|
| [`tue-mkdocs-template`](skills/tue-mkdocs-template.md) | Scaffold a TU/e-branded MkDocs site (Material theme, palette, logos, GitHub Pages workflow). | ✅ tue-vetted |
| [`mkdocs-to-docx`](skills/mkdocs-to-docx.md) | Export a MkDocs site to a single TU/e-branded Word `.docx` with cover, TOC, and rendered Mermaid. | ✅ tue-vetted |

## Recommended skills from other repositories

See [Recommended](recommended.md) for the full curated list of upstream skills we endorse (especially from `anthropics/skills`).

---

## How we verify skills (Trust)

Every skill in `skills/` passes all seven gates below before it merges. The same list appears in the [README](https://github.com/TUE-AIE/tue-skills/blob/main/README.md).

1. **Provenance.** Only TU/e maintainers commit. Signed commits (GPG or SSH) are enforced. `CODEOWNERS` requires approval from two reviewers, one of whom is on `@TUE-AIE/security`.
2. **Static scanning (CI on every PR).** `gitleaks` for secrets, `bandit` for Python, `shellcheck` for shell, `semgrep` with `p/security-audit` plus our TU/e ruleset, and a custom Unicode-hygiene scanner.
3. **Frontmatter & size checks.** `description` ≤ 1024 chars, `SKILL.md` ≤ 500 lines, no XML-like tags, no reserved names ("anthropic", "claude").
4. **Sandboxed script execution.** Any skill containing `scripts/` runs once in a fresh container with `network: deny`-by-default. Outbound calls are logged and compared against the skill's documented intent.
5. **Evaluation suite (author-supplied).** Every skill ships ≥ 3 should-trigger prompts, ≥ 2 should-not-trigger prompts, and ≥ 1 adversarial prompt. CI runs them through Haiku and reviewers read the transcripts.
6. **Two-reviewer checklist.** The PR template forces both reviewers to tick every item before approval.
7. **Audit trail per skill.** Every approved skill carries a `VETTING.md` recording the reviewers, the date, the scan output summary, and the commit hash of the reviewed state. Re-vetted on every change.

Full policy: [Vetting policy](vetting/policy.md). Threat model: [Threat model](vetting/threat-model.md). Tooling rationale: [Tools](vetting/tools.md).

---

## Install

### As a Claude Code plugin marketplace (recommended)

```text
/plugin marketplace add TUE-AIE/tue-skills
/plugin install tue-mkdocs-template@tue-skills
```

### Manually

```sh
git clone https://github.com/TUE-AIE/tue-skills.git
cp -R tue-skills/skills/tue-mkdocs-template ~/.claude/skills/
```

### In a non-Claude harness

See [Compatibility](compatibility.md).

---

## Contributing

External contributions are accepted **as issue requests**, not direct PRs. A TU/e maintainer will open the PR once an issue is triaged. See [Contributing](contributing.md).
