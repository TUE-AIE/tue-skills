# tue-mkdocs-template

Scaffolds a Material-for-MkDocs site with TU/e brand styling and a ready-to-go GitHub Pages deployment workflow.

**Status:** ✅ tue-vetted (last reviewed 2026-05-21)
**Source:** [`skills/tue-mkdocs-template/`](https://github.com/TUE-AIE/tue-skills/tree/main/skills/tue-mkdocs-template)
**License:** Apache-2.0

---

## When to use

Trigger phrases: "start a TU/e docs site", "scaffold MkDocs with TU/e branding", "set up TU/e MkDocs", "create a new TU/e docs project", "new TU/e MkDocs repo", "TU/e MkDocs starter".

Do **not** use this skill on a directory that already has a non-trivial MkDocs setup — the scaffold writes files at known paths and would overwrite existing `mkdocs.yml`, `docs/index.md`, and the CSS/asset files. The skill refuses to overwrite without user confirmation.

## What it produces

```
<target>/
├── mkdocs.yml                              # TU/e-branded Material theme config
├── requirements.txt                        # mkdocs-material + extensions
├── .gitignore                              # site/, build/, dist/, venv/
├── README.md                               # starter project README
├── docs/
│   ├── index.md                            # homepage with TU/e wordmark + cards
│   └── assets/
│       ├── css/
│       │   └── tue-theme.css               # full TU/e CSS theme
│       └── img/
│           ├── tue-logo.svg                # red wordmark (favicon, white-bg use)
│           └── tue-logo-white.svg          # white wordmark (header on red bar)
└── .github/
    └── workflows/
        └── deploy.yml                      # GitHub Pages deployment workflow
```

## Inputs

When invoked, the skill collects:

1. **Site name** (e.g. "AI Reference Architecture").
2. **Site description** (one sentence).
3. **GitHub org/user and repo name** — used to build `site_url: https://<org>.github.io/<repo>/`.
4. **Authors** (optional, free text).
5. **Target directory** — defaults to current working directory if empty.

## Install and use

```sh
# Option A: via the Claude Code plugin marketplace
/plugin marketplace add TUE-AIE/tue-skills
/plugin install tue-mkdocs-template@tue-skills

# Option B: manual copy
git clone https://github.com/TUE-AIE/tue-skills.git
cp -R tue-skills/skills/tue-mkdocs-template ~/.claude/skills/
```

Then in Claude Code:

```text
> Scaffold a TU/e MkDocs site for "My New Docs" in the current directory.
```

## Dependencies

- `mkdocs-material >= 9.5` (transitively brings `pymdown-extensions`).
- Python 3.10+.
- For the deploy workflow: GitHub Actions with Pages enabled (`Source: GitHub Actions`).

## Vetting status

- **Last reviewed:** 2026-05-21
- **Reviewers:** TU/e skills-maintainers + TU/e security
- **Record:** [`skills/tue-mkdocs-template/VETTING.md`](https://github.com/TUE-AIE/tue-skills/blob/main/skills/tue-mkdocs-template/VETTING.md)

## Troubleshooting

- **Existing files clash** — the skill halts and asks before overwriting; merge by hand if you have customisations.
- **`mkdocs serve` fails on unrecognised extension** — confirm `pip install -r requirements.txt` ran in the active venv.
- **GitHub Pages 404 after first push** — enable Pages with source "GitHub Actions" under repo Settings → Pages.
- **Logo invisible in header** — `theme.logo` in `mkdocs.yml` must point to `assets/img/tue-logo-white.svg`; the red variant is favicon-only.
