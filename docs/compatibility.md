# Compatibility

The SKILL.md format used by these skills is **cross-platform**: a single file describes a skill, and most modern agent harnesses can use it. The ecosystem features around skills (auto-invocation, the `/skills` menu, plugin marketplaces) are mostly Claude-specific, but the files themselves are not.

This page is a quick reference for using TU/e skills outside Claude Code.

---

## Skills vs MCP — a one-paragraph mental model

Skills teach an agent *how to do something* (procedural knowledge). MCP servers give an agent *access to something* (tools and data). A skill can call MCP tools. The two are complementary, not competing. If you find yourself trying to choose, you probably want both.

---

## Claude Code (native)

Two install paths:

```text
# Recommended: plugin marketplace
/plugin marketplace add TUE-AIE/tue-skills
/plugin install tue-mkdocs-template@tue-skills
```

```sh
# Manual
git clone https://github.com/TUE-AIE/tue-skills.git
cp -R tue-skills/skills/<skill-name> ~/.claude/skills/
```

Personal install is `~/.claude/skills/<name>/`; project install is `<project>/.claude/skills/<name>/`. Project takes precedence.

## Claude API / Agent SDK

Upload the skill via the [skills endpoint](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/api). The API accepts a zip of the skill directory.

```sh
cd skills/tue-mkdocs-template
zip -r tue-mkdocs-template.zip . -x "*.DS_Store"
# upload via the Claude API skills endpoint
```

## claude.ai (web)

Upload the same zip via the web UI under the skills configuration. The skill is then available in all conversations on that workspace.

## Cursor

Cursor accepts SKILL.md-format files in `.cursor/rules/`. Copy the skill's `SKILL.md` to `.cursor/rules/<skill-name>.mdc`. Scripts under `scripts/` need to be invoked manually — Cursor doesn't auto-execute. Most of the procedural value still applies.

## Gemini CLI

Drop the SKILL.md content into the Gemini CLI's system-prompt directory. Same caveats as Cursor: the format is portable, the auto-invocation glue is not.

## Codex CLI / Antigravity

Both accept SKILL.md as a system-prompt fragment. Place the file in the harness's prompt directory.

---

## What doesn't port

- **Auto-invocation.** Claude Code decides which skill to load based on the `description` field. Other harnesses load everything you give them; the skill activates when the user asks for it explicitly.
- **The `/skills` slash menu.** Claude-Code-only.
- **`allowed-tools` frontmatter.** Pre-approved tools are a Claude Code feature; other harnesses fall back to whatever permissions the user grants in the harness.
- **Plugin marketplace install.** Only Claude Code currently supports the `/plugin marketplace` flow against this repo.

---

## Why this matters

You can author one skill, ship it here, and have it work in every harness your team uses. That's the bet. We follow Anthropic's authoring conventions deliberately so the files stay portable — see [Anthropic's authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).
