# {{SITE_NAME}}

> {{SITE_DESCRIPTION}}

**Authors:** {{AUTHORS}}

This is a [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) site with TU/e brand styling. The published site lives at [{{SITE_URL}}]({{SITE_URL}}).

## Local development

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Open <http://127.0.0.1:8000/>.

## Deployment

Pushed automatically to GitHub Pages on every commit to `main` via `.github/workflows/deploy.yml`.

First-time setup: in **Settings → Pages**, set **Source** to **GitHub Actions**. The workflow handles the rest.

## Structure

```
docs/
├── index.md              # homepage
└── assets/
    ├── css/tue-theme.css # TU/e brand CSS overrides
    └── img/              # logos
mkdocs.yml                # site config and navigation
requirements.txt          # Python deps (mkdocs-material)
```

Add new chapters under `docs/` and list them in `mkdocs.yml`'s `nav:` block.

## Scaffolded with

This site was scaffolded with the [`tue-mkdocs-template`](https://github.com/{{GITHUB_ORG}}/{{REPO_NAME}}) Claude Code skill.
