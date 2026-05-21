# Recommended skills from other repositories

We don't re-host skills that Anthropic and trusted community maintainers already publish well. This page lists external skills we endorse for TU/e use.

Each entry is reviewed at a **specific upstream commit/path** by a TU/e maintainer and **re-reviewed quarterly**. If the upstream changes meaningfully between reviews, the entry is paused or removed.

The machine-readable source is [`recommended/index.yml`](https://github.com/TUE-AIE/tue-skills/blob/main/recommended/index.yml).

---

## Trust tiers

| Tier | Meaning |
|---|---|
| `tue-vetted` | Hosted in [`skills/`](https://github.com/TUE-AIE/tue-skills/tree/main/skills); passed the full TU/e vetting pipeline. |
| `official-anthropic` | Maintained by Anthropic in [`anthropics/skills`](https://github.com/anthropics/skills). We link, don't re-host. Quarterly re-review. |
| `community-endorsed` | Hosted in a reputable community repo. Listed only when a TU/e maintainer has read the SKILL.md and scripts at a pinned commit. |

---

## Official Anthropic skills

### `skill-creator`

Scaffolds a new skill with correct frontmatter and structure. **Use this when starting any new skill** — including new skills destined for `tue-skills`.

- **Source:** <https://github.com/anthropics/skills/tree/main/skill-creator>
- **Trust tier:** `official-anthropic`
- **Last reviewed:** 2026-05-21

### `pdf`

Read, fill, and create PDF documents (forms, reports).

- **Source:** <https://github.com/anthropics/skills/tree/main/document-skills/pdf>
- **Trust tier:** `official-anthropic`
- **Last reviewed:** 2026-05-21

### `docx`

Read and create Microsoft Word documents. Complementary to our locally-hosted `mkdocs-to-docx` (which is MkDocs-specific).

- **Source:** <https://github.com/anthropics/skills/tree/main/document-skills/docx>
- **Trust tier:** `official-anthropic`
- **Last reviewed:** 2026-05-21

### `pptx`

Read and create PowerPoint presentations.

- **Source:** <https://github.com/anthropics/skills/tree/main/document-skills/pptx>
- **Trust tier:** `official-anthropic`
- **Last reviewed:** 2026-05-21

### `xlsx`

Read and create Excel spreadsheets.

- **Source:** <https://github.com/anthropics/skills/tree/main/document-skills/xlsx>
- **Trust tier:** `official-anthropic`
- **Last reviewed:** 2026-05-21

### `mcp-builder`

Build a Model Context Protocol (MCP) server. Useful when a TU/e service needs to be reachable from Claude.

- **Source:** <https://github.com/anthropics/skills/tree/main/mcp-builder>
- **Trust tier:** `official-anthropic`
- **Last reviewed:** 2026-05-21

---

## Proposing a new entry

Open a [Recommend external skill](https://github.com/TUE-AIE/tue-skills/issues/new?template=recommend-external-skill.yml) issue. The bar:

- Public repository, permissive license.
- Author is reputable.
- A TU/e maintainer can read the SKILL.md and any scripts at a pinned commit and sign off.

See [Contributing](contributing.md) for the full process.
