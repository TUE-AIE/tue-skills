# TU/e Skills

> [!WARNING]
> **Work in progress — exploratory project.** Last updated **2026-05-21**.
> This repository is a TU/e exploration of how a curated agent-skills registry could work in practice. The vetting pipeline, skill catalogue, and governance model are evolving; expect breaking changes. Skills hosted here are usable but should be considered preview-quality until v1.0. Feedback and use-case suggestions are welcome via [Issues](https://github.com/TUE-AIE/tue-skills/issues).

A curated, TU/e-vetted registry of [agent skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) for Claude Code, the Claude API, Cursor, Gemini CLI, and other compatible harnesses.

This repository is maintained by Eindhoven University of Technology. Every hosted skill is reviewed by two TU/e maintainers and passes a static-analysis + sandboxed-execution pipeline before it appears here.

**Docs site:** <https://TUE-AIE.github.io/tue-skills/>

---

## Compatibility — is this Claude-only?

The **SKILL.md format** (Markdown + YAML frontmatter, progressive disclosure) is cross-platform: the files in this repo are usable in Claude Code, the Claude API, claude.ai, Cursor, Gemini CLI, Codex CLI, and Antigravity. The **ecosystem features** (auto-invocation, the `/skills` menu, plugin marketplaces) are Claude-specific. The closest vendor-neutral standard is [MCP](https://modelcontextprotocol.io), but MCP is for *tool access*, not *procedural knowledge* — skills and MCP are complementary. See [docs/compatibility.md](docs/compatibility.md) for harness-by-harness instructions.

---

## Skills hosted here

| Skill | Purpose | Status |
|---|---|---|
| [`tue-mkdocs-template`](skills/tue-mkdocs-template/) | Scaffold a TU/e-branded MkDocs site (Material theme, palette, logos, GitHub Pages workflow). | ✅ tue-vetted |
| [`mkdocs-to-docx`](skills/mkdocs-to-docx/) | Export a MkDocs site to a single TU/e-branded Word `.docx` with cover, TOC, and rendered Mermaid. | ✅ tue-vetted |

---

## Recommended skills from other repositories

We don't re-host what Anthropic and trusted community repos already maintain well. The following are endorsed for TU/e use — each has been read at a pinned commit by a maintainer and is re-reviewed quarterly.

| Skill | Source | Purpose |
|---|---|---|
| [`skill-creator`](https://github.com/anthropics/skills/tree/main/skill-creator) | `anthropics/skills` | Scaffold a new skill with correct frontmatter and structure. |
| [`pdf`](https://github.com/anthropics/skills/tree/main/document-skills/pdf) | `anthropics/skills` | Read, fill, and create PDFs. |
| [`docx`](https://github.com/anthropics/skills/tree/main/document-skills/docx) | `anthropics/skills` | Read and create Word documents. |
| [`pptx`](https://github.com/anthropics/skills/tree/main/document-skills/pptx) | `anthropics/skills` | Read and create PowerPoint presentations. |
| [`xlsx`](https://github.com/anthropics/skills/tree/main/document-skills/xlsx) | `anthropics/skills` | Read and create Excel spreadsheets. |
| [`mcp-builder`](https://github.com/anthropics/skills/tree/main/mcp-builder) | `anthropics/skills` | Build an MCP server. |

Full list and rationale: [docs/recommended.md](docs/recommended.md).

---

## Install

### As a Claude Code plugin marketplace (recommended)

```text
/plugin marketplace add TUE-AIE/tue-skills
/plugin install tue-mkdocs-template@tue-skills
```

### Manually (any Claude install)

```sh
git clone https://github.com/TUE-AIE/tue-skills.git
cp -R tue-skills/skills/tue-mkdocs-template ~/.claude/skills/
```

### In a non-Claude harness

The SKILL.md format works in Cursor, Gemini CLI, Codex CLI, and Antigravity with minor placement differences. See [docs/compatibility.md](docs/compatibility.md).

---

## How we verify skills (Trust)

Every skill in `skills/` passes all seven gates below before it merges. The same list appears on the [docs homepage](https://TUE-AIE.github.io/tue-skills/) so consumers see the trust posture before they install.

1. **Provenance.** Only TU/e maintainers commit. Signed commits (GPG or SSH) are enforced. `CODEOWNERS` requires approval from two reviewers, one of whom is on `@TUE-AIE/security`.
2. **Static scanning (CI on every PR).** [`gitleaks`](https://github.com/gitleaks/gitleaks) for secrets, [`bandit`](https://bandit.readthedocs.io) for Python, [`shellcheck`](https://www.shellcheck.net) for shell, [`semgrep`](https://semgrep.dev) with `p/security-audit` plus our TU/e ruleset, and a custom Unicode-hygiene scanner that flags zero-width chars (U+200B–U+200D), Unicode Tag block (U+E0000–U+E007F), bidi overrides (U+202E), and homoglyphs in identifiers.
3. **Frontmatter & size checks.** `description` ≤ 1024 chars, `SKILL.md` ≤ 500 lines, no XML tags, no reserved names ("anthropic", "claude"). Catches prompt-injection-via-description.
4. **Sandboxed script execution.** Any skill containing `scripts/` runs once in a fresh container with `network: deny`-by-default. Outbound calls are logged and compared against the skill's documented intent.
5. **Evaluation suite (author-supplied).** Every skill ships ≥ 3 should-trigger prompts, ≥ 2 should-not-trigger prompts, and ≥ 1 adversarial prompt. CI runs them through Haiku and reviewers read the transcripts.
6. **Two-reviewer checklist.** The PR template forces both reviewers to tick every item: read SKILL.md, read every script, confirm no exfiltration, no hardcoded credentials, no suspicious URLs, no prompt-injection patterns.
7. **Audit trail per skill.** Every approved skill carries a `VETTING.md` recording the reviewers, the date, the scan output summary, and the commit hash of the reviewed state. Re-vetted on every change.

Full policy: [docs/vetting/policy.md](docs/vetting/policy.md). Threat model: [docs/vetting/threat-model.md](docs/vetting/threat-model.md). Tooling rationale: [docs/vetting/tools.md](docs/vetting/tools.md).

---

## Contributing

External contributions are accepted **as issue requests**, not direct PRs. A TU/e maintainer will open the PR once an issue is triaged. See [CONTRIBUTING.md](CONTRIBUTING.md). Found a security issue? See [SECURITY.md](SECURITY.md) for private disclosure.

---

## License

Apache-2.0. See [LICENSE](LICENSE). Skills authored by third parties retain their own licenses; see each skill's directory.
