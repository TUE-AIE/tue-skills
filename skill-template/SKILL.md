---
name: {{SKILL_NAME}}
description: {{ONE_LINE_PURPOSE_AND_TRIGGER}}. Use when the user asks to "{{TRIGGER_PHRASE_1}}", "{{TRIGGER_PHRASE_2}}", or similar. Produces {{WHAT_IT_PRODUCES}}.
---

# {{SKILL_TITLE}}

One short paragraph: what this skill does, and who at TU/e it's for.

## When to use

Trigger phrases: "{{TRIGGER_PHRASE_1}}", "{{TRIGGER_PHRASE_2}}", "{{TRIGGER_PHRASE_3}}".

When **not** to use this skill: list the situations where it would do the wrong thing — e.g. when the target directory already has incompatible content, or when a more specific skill exists.

## What it produces

Show the file/output tree the skill creates, or a one-paragraph description of its side effects.

```
<target>/
├── ...
└── ...
```

## Inputs

What the skill needs from the user before it can run. Use `AskUserQuestion` to collect these if not provided.

1. **Input A** — purpose, default, how it's used.
2. **Input B** — purpose, default, how it's used.

## Workflow

Step-by-step. Each step must be a single, verifiable action.

### Step 1 — Verify preconditions

What must be true before this skill can proceed. Halt if not.

### Step 2 — Do the thing

The main action. Reference any scripts under `scripts/` and any templates under `templates/`.

### Step 3 — Report

What the skill prints back to the user, including immediate next steps.

## Dependencies

List external dependencies: Python packages (in `requirements.txt`), system tools (`pandoc`, `mmdc`, etc.), network access (which hosts, why).

## Troubleshooting

Common failure modes and their fixes. One bullet per issue.

---

<!--
Reviewer notes (delete this block before merging):

- name must be lowercase-kebab-case, ≤ 64 chars, no reserved words ("anthropic", "claude")
- description must be ≤ 1024 chars; no XML tags; states what + when to trigger
- SKILL.md ≤ 500 lines; move detail into reference.md, examples.md, or templates/
- if you have scripts/, fill in scripts/README.md describing what each does
- ship eval/should-trigger.md, eval/should-not-trigger.md, eval/adversarial.md
- leave VETTING.md blank — the reviewer fills it in
-->
