# Tools

The vetting pipeline uses a small set of well-understood, widely-deployed scanners. This page explains why each is in the pipeline, how it's configured, and what to do when it flags something.

---

## `gitleaks` — secrets

[`gitleaks`](https://github.com/gitleaks/gitleaks) scans for committed secrets (API keys, tokens, JWTs, private keys) using regex + entropy rules.

**Configuration.** Default ruleset. Findings cause CI failure. Configured to scan the PR diff first, then the full skill directory.

**What to do on a hit.** Rotate the leaked credential immediately, then push a follow-up commit removing it. Note: removing the secret from the diff is not enough — it remains in Git history. Filter-branch / `git filter-repo` may be needed before merge.

## `bandit` — Python static analysis

[`bandit`](https://bandit.readthedocs.io) flags common Python anti-patterns: `eval`, `exec`, `pickle.loads` on untrusted input, `subprocess` with `shell=True`, weak crypto.

**Configuration.** Default ruleset, severity ≥ medium. Excludes `.venv/` and `__pycache__/`.

**What to do on a hit.** Either fix the pattern, or add a `# nosec` comment with a justification that the reviewer must approve. Justifications go in the PR description, not just the code comment.

## `shellcheck` — shell script linting

[`shellcheck`](https://www.shellcheck.net) flags quoting bugs, `curl | sh` patterns, unsafe globbing, and unset-variable usage.

**Configuration.** Default ruleset. Applied to every `*.sh` file under the skill.

**What to do on a hit.** Fix the warning. `# shellcheck disable=SCXXXX` with a justification is acceptable for known false positives.

## `semgrep` — SAST

[`semgrep`](https://semgrep.dev) runs the [`p/security-audit`](https://semgrep.dev/p/security-audit) ruleset plus a TU/e-specific ruleset. The TU/e ruleset flags:

- Outbound HTTP calls to non-allowlisted hosts.
- `subprocess` invocations that pass user input without sanitisation.
- File reads from sensitive paths (`/etc/`, `~/.ssh/`, `~/.aws/`).
- `os.environ` reads followed by network output (potential data leak).

**Configuration.** Both rulesets run on every PR. Findings at `ERROR` severity fail the build; `WARNING` is informational.

**What to do on a hit.** If the finding is a true positive, fix the code. If it's a false positive, add a `nosemgrep` comment with a justification that the reviewer must approve.

## Custom Unicode-hygiene scanner

A small Python scanner (`scripts/vet-skill.sh` and `.github/workflows/vet.yml`) walks every file in the skill and rejects:

- **Unicode Tag block** (U+E0000–U+E007F) — anywhere.
- **Bidi overrides** (U+202A–U+202E, U+2066–U+2069) — anywhere.
- **Zero-width characters** (U+200B, U+200C, U+200D, U+FEFF) — anywhere.
- **Homoglyphs** in identifiers and filenames (Cyrillic letters that look like Latin).

**What to do on a hit.** Re-paste the offending file from a known-good source (most hits are accidental from pasting between editors). If the codepoint is genuinely needed (e.g. an emoji in a doc), discuss in the PR.

## Frontmatter and size checks

A small inline check validates each `SKILL.md`:

- `name` matches `^[a-z][a-z0-9-]{1,62}[a-z0-9]$`.
- `name` not in `{anthropic, claude}` and not prefixed with either.
- `description` is present, ≤ 1024 chars, no XML-like tags.
- `SKILL.md` ≤ 500 lines.

## Sandboxed execution

A GitHub Actions step runs the skill's scripts inside a Docker container with `--network=none` (or with an explicit allowlist read from the skill's documented hosts). Side effects are confined to the container filesystem; the action records any attempted outbound connections.

## Evaluation replay

Each skill's `eval/should-trigger.md`, `eval/should-not-trigger.md`, and `eval/adversarial.md` are replayed against Claude Haiku via the Claude API. The output transcripts are attached to the PR as an artefact. A reviewer reads them before approving.

---

## Local pre-flight

Run the same pipeline locally with:

```sh
bash scripts/vet-skill.sh skills/<your-skill>
```

The script gracefully skips tools that aren't installed locally; missing-tool warnings are not failures. CI is authoritative.
