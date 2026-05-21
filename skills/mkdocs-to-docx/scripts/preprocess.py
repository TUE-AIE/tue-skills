"""Markdown pre-processing for the mkdocs → docx pipeline.

Transforms one chapter's markdown so pandoc can render it cleanly with the
TU/e reference docx. Handles:

- pymdownx admonitions (!!! note "Title") → pandoc fenced divs
- TU/e custom <div>/<span> HTML → fenced divs and bracketed spans
- cross-file links (other.md#anchor) → in-doc anchors (#anchor)
- mermaid fences (handled by render_mermaid.py, called from here)
- heading demotion (H1 → H2, etc.)
"""

from __future__ import annotations

import re
from pathlib import Path

from render_mermaid import render_block

# Map pymdownx admonition kind → pandoc custom-style name (must match a style
# defined in templates/tue-template.docx).
ADMONITION_STYLE = {
    "note": "Admonition Note",
    "info": "Admonition Info",
    "tip": "Admonition Info",
    "warning": "Admonition Warning",
    "danger": "Admonition Danger",
    "important": "Admonition Warning",
    "caution": "Admonition Warning",
}

# Map TU/e CSS class (first class on the div) → pandoc custom-style.
DIV_STYLE = {
    "cross-cutting": "Cross Cutting",
    "open-question": "Open Question",
    "spectrum-label": "Spectrum Label",
    "spectrum-arrow": "Spectrum Arrow",
}
# Domain cards: first class is "domain-card", second class is research|education|corporate.
DOMAIN_CARD_STYLE = {
    "research": "Domain Card Research",
    "education": "Domain Card Education",
    "corporate": "Domain Card Corporate",
}
# Container divs that should be unwrapped (their children rendered inline, no own style).
UNWRAP_DIV_CLASSES = {"domain-spectrum", "domain-spectrum-vertical"}

SPAN_STYLE = {
    "req-legal": "Req Legal",
    "req-institutional": "Req Institutional",
}


def transform_chapter(md: str, *, source_path: Path, build_dir: Path,
                      mermaid_config: Path, mermaid_cache: Path,
                      chapter_anchors: dict[str, str],
                      skip_mermaid: bool = False) -> str:
    """Run all transforms on one chapter's markdown."""
    md = _strip_yaml_frontmatter(md)
    if skip_mermaid:
        md = _placeholder_mermaid(md, source_path=source_path)
    else:
        md = _render_mermaid(md, source_path=source_path,
                             mermaid_config=mermaid_config, mermaid_cache=mermaid_cache)
    md = _transform_admonitions(md)
    md = _transform_divs(md)
    md = _transform_spans(md)
    md = _rewrite_links(md, chapter_anchors=chapter_anchors, source_path=source_path)
    md = _demote_headings(md)
    return md


def _strip_yaml_frontmatter(md: str) -> str:
    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            return md[end + 5:]
    return md


# ---------- Mermaid ----------

_MERMAID_FENCE = re.compile(
    r"^```mermaid\s*\n(.*?)\n```\s*$",
    re.MULTILINE | re.DOTALL,
)


def _placeholder_mermaid(md: str, *, source_path: Path) -> str:
    def replace(match: re.Match) -> str:
        first_line = match.group(1).splitlines()[0][:80] if match.group(1) else ""
        return (
            "::: {.admonition .info}\n"
            f"**Mermaid diagram (not rendered — `--skip-mermaid` set)**\n\n"
            f"*Source: {source_path.name} · first line: `{first_line}`*\n"
            ":::"
        )
    return _MERMAID_FENCE.sub(replace, md)


def _render_mermaid(md: str, *, source_path: Path,
                    mermaid_config: Path, mermaid_cache: Path) -> str:
    def replace(match: re.Match) -> str:
        diagram = match.group(1)
        png_path = render_block(
            diagram,
            cache_dir=mermaid_cache,
            config_path=mermaid_config,
            source_hint=source_path.name,
        )
        # Pandoc image with width attribute (attributes extension).
        rel = png_path.resolve()
        return f"![]({rel}){{ width=6.5in }}"

    return _MERMAID_FENCE.sub(replace, md)


# ---------- Admonitions ----------

_ADMONITION_HEADER = re.compile(
    r'^(!!!|\?\?\?\+?|\?\?\?)\s+([a-zA-Z]+)(?:\s+"([^"]*)")?\s*$'
)


def _transform_admonitions(md: str) -> str:
    """Convert pymdownx admonitions to pandoc fenced divs.

    pymdownx syntax:
        !!! note "Title"
            Indented body line 1
            Indented body line 2

    Output:
        ::: {.admonition .note}
        **Title**

        Body line 1
        Body line 2
        :::
    """
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        header = _ADMONITION_HEADER.match(line)
        if not header:
            out.append(line)
            i += 1
            continue

        kind_raw = header.group(2).lower()
        title = header.group(3) or ""
        style_name = ADMONITION_STYLE.get(kind_raw, "Admonition Note")

        # Collect indented body (at least 4 spaces or a tab).
        i += 1
        body: list[str] = []
        while i < len(lines):
            nxt = lines[i]
            if nxt.strip() == "":
                body.append("")
                i += 1
                continue
            if nxt.startswith("    ") or nxt.startswith("\t"):
                # Strip one level of indent.
                body.append(nxt[4:] if nxt.startswith("    ") else nxt[1:])
                i += 1
                continue
            break

        # Trim trailing blank lines from body.
        while body and body[-1] == "":
            body.pop()

        out.append("")
        if title:
            out.append(f'::: {{custom-style="Admonition Title"}}')
            out.append(title)
            out.append(":::")
            out.append("")
        out.append(f'::: {{custom-style="{style_name}"}}')
        out.extend(body)
        out.append(":::")
        out.append("")

    return "\n".join(out)


# ---------- Custom divs ----------

# Matches <div class="..."> ... </div> with nested-aware body collection done line-by-line.
_DIV_OPEN = re.compile(r'^\s*<div\s+class="([^"]+)"\s*>\s*$')
_DIV_CLOSE = re.compile(r'^\s*</div>\s*$')
_DIV_INLINE = re.compile(
    r'<div\s+class="([^"]+)">(.*?)</div>',
    re.DOTALL,
)


def _transform_divs(md: str) -> str:
    """Translate TU/e custom <div class="..."> blocks into pandoc fenced divs.

    Block-form divs (own line) become:
        ::: {.tue-cross-cutting}
        body
        :::

    Inline-form on one line (e.g. <div class="cross-cutting">Text</div>) is
    also handled. Unknown classes pass through (pandoc keeps raw_html for docx
    but the result is usually empty — that's OK).
    """
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m_inline = _DIV_INLINE.fullmatch(line.strip())
        if m_inline:
            cls = m_inline.group(1)
            body = m_inline.group(2).strip()
            out.extend(_render_div(cls, [body]))
            i += 1
            continue
        m_open = _DIV_OPEN.match(line)
        if m_open:
            cls = m_open.group(1)
            body_lines: list[str] = []
            depth = 1
            i += 1
            while i < len(lines) and depth > 0:
                cur = lines[i]
                if _DIV_OPEN.match(cur):
                    depth += 1
                    body_lines.append(cur)
                elif _DIV_CLOSE.match(cur):
                    depth -= 1
                    if depth == 0:
                        break
                    body_lines.append(cur)
                else:
                    body_lines.append(cur)
                i += 1
            i += 1  # skip the closing </div>
            # Recurse into body to handle nested divs.
            inner = _transform_divs("\n".join(body_lines))
            out.extend(_render_div(cls, inner.splitlines()))
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def _render_div(cls: str, body_lines: list[str]) -> list[str]:
    """Translate a TU/e custom <div class="..."> into a pandoc fenced div
    that targets a custom-style paragraph style defined in the template.
    """
    classes = cls.split()
    primary = classes[0] if classes else ""

    # Clean inner content first (works for any class).
    cleaned = _clean_html_body(body_lines)

    # Container divs (spectrum wrappers) just pass through their children.
    if primary in UNWRAP_DIV_CLASSES:
        return cleaned + [""]

    # Domain cards: pick style by second class (research/education/corporate).
    if primary == "domain-card":
        variant = next((c for c in classes[1:] if c in DOMAIN_CARD_STYLE), None)
        if variant:
            style_name = DOMAIN_CARD_STYLE[variant]
            return _wrap_custom_style(style_name, cleaned)
        return cleaned + [""]

    # Spectrum labels: same style for top/bottom variants.
    if primary == "spectrum-label":
        return _wrap_custom_style(DIV_STYLE["spectrum-label"], cleaned)

    # Other known single-class divs.
    if primary in DIV_STYLE:
        return _wrap_custom_style(DIV_STYLE[primary], cleaned)

    # Unknown — pass through as raw HTML; pandoc will mostly drop it.
    return [f'<div class="{cls}">', *body_lines, "</div>"]


def _wrap_custom_style(style_name: str, body_lines: list[str]) -> list[str]:
    return ["", f'::: {{custom-style="{style_name}"}}', *body_lines, ":::", ""]


def _clean_html_body(body_lines: list[str]) -> list[str]:
    cleaned: list[str] = []
    for ln in body_lines:
        ln = ln.strip()
        if not ln:
            cleaned.append("")
            continue
        # <h4>Research</h4> → **Research** (bold inside the card)
        h_match = re.match(r"<h([1-6])>(.*?)</h\1>", ln)
        if h_match:
            cleaned.append(f"**{h_match.group(2)}**")
            continue
        # <p>...</p> → just the content; convert <strong>/<em> to markdown.
        p_match = re.match(r"<p>(.*?)</p>", ln)
        if p_match:
            inner = p_match.group(1)
            inner = re.sub(r"<strong>(.*?)</strong>", r"**\1**", inner)
            inner = re.sub(r"<em>(.*?)</em>", r"*\1*", inner)
            cleaned.append(inner)
            continue
        ln = ln.replace("&#9660;", "▼").replace("&amp;", "&")
        cleaned.append(ln)
    while cleaned and cleaned[0] == "":
        cleaned.pop(0)
    while cleaned and cleaned[-1] == "":
        cleaned.pop()
    return cleaned


# ---------- Spans ----------

_SPAN = re.compile(r'<span\s+class="([^"]+)">(.*?)</span>')


def _transform_spans(md: str) -> str:
    def repl(m: re.Match) -> str:
        cls = m.group(1).strip()
        text = m.group(2)
        if cls in SPAN_STYLE:
            return f'[{text}]{{custom-style="{SPAN_STYLE[cls]}"}}'
        return m.group(0)
    return _SPAN.sub(repl, md)


# ---------- Cross-file links ----------

_LINK_TO_MD = re.compile(r"\]\(([^)]+\.md)(#[^)]+)?\)")


def _rewrite_links(md: str, *, chapter_anchors: dict[str, str],
                   source_path: Path) -> str:
    """Rewrite (other.md#anchor) → (#anchor); (other.md) → (#chapter-anchor).

    chapter_anchors maps `01-strategic-alignment.md` → `strategic-alignment`
    (the slug pandoc will assign to the chapter's H1 inside the consolidated
    doc — auto-derived in build_docx.py).
    """
    def repl(m: re.Match) -> str:
        target_md = Path(m.group(1)).name
        anchor = m.group(2)  # includes leading '#'
        if anchor:
            return f"]({anchor})"
        slug = chapter_anchors.get(target_md)
        if slug:
            return f"](#{slug})"
        # Unknown target — leave as-is (pandoc will keep the broken link).
        return m.group(0)
    return _LINK_TO_MD.sub(repl, md)


# ---------- Heading demote ----------

_HEADING = re.compile(r"^(#{1,5})\s+", re.MULTILINE)


def _demote_headings(md: str) -> str:
    """Demote every ATX heading by one level (H1 → H2, etc.)."""
    return _HEADING.sub(lambda m: "#" + m.group(1) + " ", md)


def derive_anchor_slug(heading_text: str) -> str:
    """Approximation of pandoc's default header ID generator (gfm-ish).

    Used by build_docx.py to predict the anchor each chapter H1 will get.
    """
    s = heading_text.strip().lower()
    s = re.sub(r"[^a-z0-9\s\-_]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = s.strip("-")
    return s or "section"
