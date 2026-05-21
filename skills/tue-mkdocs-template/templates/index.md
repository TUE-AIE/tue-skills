# {{SITE_NAME}}

**Eindhoven University of Technology**

**Authors:** {{AUTHORS}}

> {{SITE_DESCRIPTION}}

## Getting Started

This site is built with [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) and the TU/e brand theme.

### Local preview

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000/>.

### Deployment

A GitHub Actions workflow at `.github/workflows/deploy.yml` builds and publishes the site to GitHub Pages on every push to `main`. Enable Pages once under **Settings → Pages → Source: GitHub Actions**.

## TU/e Theme Helpers

The bundled CSS (`docs/assets/css/tue-theme.css`) ships with a few reusable building blocks. Strip what you don't need.

### Requirement chips

Inline `<span>` chips to tag obligations as legal vs institutional:

<span class="req-legal">Legal</span> &nbsp;Binding under EU regulation.
<span class="req-institutional">Institutional</span> &nbsp;TU/e adds this on top.

### Three-domain cards

A common TU/e pattern — three side-by-side domain cards:

<div class="domain-spectrum">
  <div class="domain-card research">
    <h4>Research</h4>
    <p><strong>Open, innovation-driven</strong></p>
  </div>
  <div class="domain-card education">
    <h4>Education</h4>
    <p><strong>Hybrid</strong></p>
  </div>
  <div class="domain-card operations">
    <h4>Operations</h4>
    <p><strong>Standardized</strong></p>
  </div>
</div>

### Cross-cutting banner

For non-negotiable principles that span all domains:

<div class="cross-cutting">SOMETHING IMPORTANT — Applies everywhere</div>

### Open question callout

For known gaps to flag for stakeholder input:

<div class="open-question">
What is still undecided here?
</div>

## Next Steps

Edit this page, add chapters under `docs/`, and update `nav:` in `mkdocs.yml`.
