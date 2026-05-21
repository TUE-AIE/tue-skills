"""Render a Mermaid source block to a PNG via the mmdc CLI, cached by content."""

from __future__ import annotations

import hashlib
import shutil
# subprocess used with list args only; no shell=True anywhere in this module.
import subprocess  # nosec B404
import sys
import tempfile
from pathlib import Path


def render_block(diagram: str, *, cache_dir: Path, config_path: Path,
                 source_hint: str = "") -> Path:
    """Render one mermaid diagram. Return the PNG path. Cached by sha256."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(diagram.encode("utf-8")).hexdigest()[:16]
    png_path = cache_dir / f"{digest}.png"
    if png_path.exists():
        return png_path

    with tempfile.NamedTemporaryFile("w", suffix=".mmd", delete=False) as tmp:
        tmp.write(diagram)
        mmd_path = Path(tmp.name)

    cmd = [
        "mmdc",
        "-i", str(mmd_path),
        "-o", str(png_path),
        "-c", str(config_path),
        "-b", "white",
        "-w", "1400",
    ]
    try:
        # cmd is a list assembled in-process; no shell, no user input.
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)  # nosec B603
    except FileNotFoundError:
        print(
            "ERROR: mmdc not found. Install with:\n"
            "  npm install -g @mermaid-js/mermaid-cli",
            file=sys.stderr,
        )
        raise SystemExit(2)

    if result.returncode != 0 or not png_path.exists():
        failed_dir = cache_dir / "failed"
        failed_dir.mkdir(exist_ok=True)
        saved = failed_dir / f"{source_hint}-{digest}.mmd"
        shutil.copy(mmd_path, saved)
        print(
            f"ERROR: mmdc failed for mermaid block from {source_hint or '<unknown>'}.\n"
            f"  Source saved to: {saved}\n"
            f"  stderr: {result.stderr.strip()}",
            file=sys.stderr,
        )
        raise SystemExit(3)

    mmd_path.unlink(missing_ok=True)
    return png_path
