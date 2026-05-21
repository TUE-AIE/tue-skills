# Skill template

Copy this directory to `skills/<your-skill-name>/`, fill in the placeholders, ship an evaluation suite under `eval/`, and open an issue (see [CONTRIBUTING.md](../CONTRIBUTING.md)). A maintainer will open the PR after triage.

## Quick start

```sh
bash scripts/new-skill.sh my-new-skill
# → creates skills/my-new-skill/ from this template
```

## What lives where

- `SKILL.md` — the canonical skill definition (Markdown + YAML frontmatter). The only required file.
- `VETTING.md` — left blank by the author; the reviewer fills it in at merge time.
- `scripts/` (optional) — executable helpers; if present, the sandboxed-execution gate runs against them.
- `templates/` (optional) — static files the skill copies into a target project.
- `eval/` (optional but required for hosted skills) — should-trigger, should-not-trigger, and adversarial prompts.

## Placeholders to replace

`{{SKILL_NAME}}`, `{{SKILL_TITLE}}`, `{{ONE_LINE_PURPOSE_AND_TRIGGER}}`, `{{TRIGGER_PHRASE_1..3}}`, `{{WHAT_IT_PRODUCES}}`.

## Reference

- Anthropic's authoring guidance: <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
- Anthropic's skill-creator skill: <https://github.com/anthropics/skills/tree/main/skill-creator>
- TU/e vetting policy: [../docs/vetting/policy.md](../docs/vetting/policy.md)
