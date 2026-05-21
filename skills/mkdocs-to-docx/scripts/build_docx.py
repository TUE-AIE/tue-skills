"""Build a single consolidated TU/e-branded .docx from this project's MkDocs.

Usage (from repo root):
    python .claude/skills/mkdocs-to-docx/scripts/build_docx.py
    python .claude/skills/mkdocs-to-docx/scripts/build_docx.py --output dist/foo.docx
    python .claude/skills/mkdocs-to-docx/scripts/build_docx.py --no-cache
"""

from __future__ import annotations

import argparse
import datetime as dt
import shutil
# subprocess used with list args only; no shell=True anywhere in this module.
import subprocess  # nosec B404
import sys
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

from preprocess import derive_anchor_slug, transform_chapter  # noqa: E402


def project_root() -> Path:
    """Walk up from this script's location to find mkdocs.yml."""
    here = SCRIPT_DIR
    for parent in (here, *here.parents):
        if (parent / "mkdocs.yml").exists():
            return parent
    raise SystemExit("ERROR: could not find mkdocs.yml in any parent directory")


def require(condition: bool, message: str) -> None:
    if not condition:
        print(f"ERROR: {message}", file=sys.stderr)
        raise SystemExit(2)


def check_dependencies(skip_mermaid: bool = False) -> None:
    missing: list[tuple[str, str]] = []
    if shutil.which("pandoc") is None:
        missing.append(("pandoc", "brew install pandoc"))
    if not skip_mermaid and shutil.which("mmdc") is None:
        missing.append(("mmdc (Mermaid CLI)", "npm install -g @mermaid-js/mermaid-cli"))
    try:
        import yaml  # noqa: F401
    except ImportError:
        missing.append(("python-yaml", "pip install pyyaml"))
    try:
        import docx  # noqa: F401
    except ImportError:
        missing.append(("python-docx", "pip install python-docx"))

    if missing:
        print("ERROR: missing prerequisites:", file=sys.stderr)
        for name, install in missing:
            print(f"  - {name}: {install}", file=sys.stderr)
        raise SystemExit(2)


def parse_nav(nav: list, docs_dir: Path) -> list[tuple[str, Path]]:
    """Walk a mkdocs nav structure (mix of dicts and lists) → ordered chapter list."""
    chapters: list[tuple[str, Path]] = []

    def walk(items):
        for item in items:
            if not isinstance(item, dict):
                continue
            for label, value in item.items():
                if isinstance(value, str):
                    chapters.append((label, docs_dir / value))
                elif isinstance(value, list):
                    walk(value)

    walk(nav)
    return chapters


def load_mkdocs_config(root: Path) -> dict:
    import yaml

    class _Loose(yaml.SafeLoader):
        pass

    # MkDocs uses !!python/name tags in the config — ignore them.
    def ignore_unknown(loader, tag_suffix, node):
        return None

    _Loose.add_multi_constructor("tag:yaml.org,2002:python/name:", ignore_unknown)
    _Loose.add_multi_constructor("!", ignore_unknown)

    with (root / "mkdocs.yml").open("r", encoding="utf-8") as fh:
        # _Loose subclasses yaml.SafeLoader; safe-by-construction.
        return yaml.load(fh, Loader=_Loose) or {}  # nosec B506


def read_chapter_h1(path: Path) -> str:
    """First ATX-H1 line, stripped of leading '# '."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def build_cover_md(site_name: str, description: str, copyright_line: str) -> str:
    """Body markdown for the cover page.

    pandoc renders --metadata title|author|date as Title/Author/Date paragraphs,
    so we don't repeat the site name here. We add an italic subtitle line and
    the department/copyright line, then a page break.
    """
    today = dt.date.today().isoformat()
    return "\n".join([
        f"*{description}*" if description else "",
        "",
        copyright_line,
        "",
        f"Generated: {today}",
        "",
        '```{=openxml}',
        '<w:p><w:r><w:br w:type="page"/></w:r></w:p>',
        '```',
        "",
    ])


def build_toc_md() -> str:
    return "\n".join([
        "# Contents",
        "",
        # Pandoc's --toc renders the TOC where it likes; we add a manual page
        # break so the body chapters start on a fresh page.
        '```{=openxml}',
        '<w:p><w:r><w:br w:type="page"/></w:r></w:p>',
        '```',
        "",
    ])


def post_process_docx(docx_path: Path) -> None:
    """Force Word to update field codes (TOC, page count) on first open."""
    if not docx_path.exists():
        return
    tmp = docx_path.with_suffix(".docx.tmp")
    with zipfile.ZipFile(docx_path, "r") as src, \
         zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "word/settings.xml":
                text = data.decode("utf-8")
                if "<w:updateFields" not in text:
                    text = text.replace(
                        "<w:settings ",
                        '<w:settings ',
                        1,
                    )
                    # Inject before </w:settings>
                    text = text.replace(
                        "</w:settings>",
                        '<w:updateFields w:val="true"/></w:settings>',
                    )
                data = text.encode("utf-8")
            dst.writestr(item, data)
    tmp.replace(docx_path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=None,
                        help="Output .docx path (default: dist/<site_name>.docx)")
    parser.add_argument("--no-cache", action="store_true",
                        help="Re-render every mermaid diagram (clear cache first)")
    parser.add_argument("--skip-mermaid", action="store_true",
                        help="Replace mermaid diagrams with a placeholder caption (no mmdc needed)")
    args = parser.parse_args()

    check_dependencies(skip_mermaid=args.skip_mermaid)
    root = project_root()
    config = load_mkdocs_config(root)
    docs_dir = root / (config.get("docs_dir") or "docs")
    site_name = config.get("site_name", "Documentation")
    description = config.get("site_description", "")
    copyright_line = config.get("copyright", "")

    nav = config.get("nav", [])
    chapters = parse_nav(nav, docs_dir)
    if not chapters:
        print("ERROR: mkdocs.yml has no usable nav entries.", file=sys.stderr)
        return 2

    build_dir = root / "build" / "docx"
    mermaid_cache = build_dir / "mermaid"
    if args.no_cache and mermaid_cache.exists():
        shutil.rmtree(mermaid_cache)
    build_dir.mkdir(parents=True, exist_ok=True)
    mermaid_cache.mkdir(parents=True, exist_ok=True)

    template_path = SKILL_DIR / "templates" / "tue-template.docx"
    mermaid_config = SKILL_DIR / "templates" / "mermaid-config.json"
    require(template_path.exists(),
            f"missing reference template: {template_path}\n"
            f"  Generate with: python {SCRIPT_DIR / 'make_template.py'}")
    require(mermaid_config.exists(), f"missing mermaid config: {mermaid_config}")

    # Build map: md filename → predicted anchor slug (from its H1, demoted to H2).
    chapter_anchors: dict[str, str] = {}
    for _, path in chapters:
        if not path.exists():
            print(f"WARN: chapter not found, skipping: {path}", file=sys.stderr)
            continue
        h1 = read_chapter_h1(path)
        chapter_anchors[path.name] = derive_anchor_slug(h1)

    # Transform each chapter.
    transformed: list[str] = []
    for label, path in chapters:
        if not path.exists():
            continue
        md = path.read_text(encoding="utf-8")
        out = transform_chapter(
            md,
            source_path=path,
            build_dir=build_dir,
            mermaid_config=mermaid_config,
            mermaid_cache=mermaid_cache,
            chapter_anchors=chapter_anchors,
            skip_mermaid=args.skip_mermaid,
        )
        # Page break between chapters via raw OpenXML.
        transformed.append(
            '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
            + out.strip() + "\n"
        )

    cover = build_cover_md(site_name, description, copyright_line)
    combined_md = cover + "\n".join(transformed)
    combined_path = build_dir / "combined.md"
    combined_path.write_text(combined_md, encoding="utf-8")

    output = args.output or (root / "dist" / f"{site_name.replace(' ', '-')}.docx")
    output.parent.mkdir(parents=True, exist_ok=True)

    # Default `markdown` includes pipe_tables, raw_html, fenced_divs,
    # bracketed_spans, header_attributes, link_attributes, fenced_code_attributes,
    # raw_attribute, fancy_lists, task_lists. We add grid_tables explicitly
    # because some chapter tables use that form, and keep the rest at defaults.
    from_format = "markdown+grid_tables"

    cmd = [
        "pandoc",
        str(combined_path),
        f"--from={from_format}",
        "--to=docx",
        f"--reference-doc={template_path}",
        "--toc",
        "--toc-depth=3",
        "--metadata", f"title={site_name}",
        "--metadata", "author=TU/e — LIS — Enterprise Architecture",
        "--metadata", f"date={dt.date.today().isoformat()}",
        "-o", str(output),
    ]
    print("Running:", " ".join(cmd))
    # cmd is a list assembled in-process; no shell, no user input.
    result = subprocess.run(cmd, capture_output=True, text=True)  # nosec B603
    if result.returncode != 0:
        print(result.stdout, file=sys.stdout)
        print(result.stderr, file=sys.stderr)
        print(f"ERROR: pandoc exited {result.returncode}", file=sys.stderr)
        return result.returncode
    if result.stderr.strip():
        print(result.stderr, file=sys.stderr)

    post_process_docx(output)
    size_kb = output.stat().st_size / 1024
    print(f"Wrote {output} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
