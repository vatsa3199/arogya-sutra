"""Assemble the page from content and templates."""

from pathlib import Path

from . import content
from .render import render_page

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "index.html"


def build_page():
    """Return the complete HTML document."""
    return render_page(content)


def main():
    """Write the page to the repository root, where GitHub Pages serves it."""
    OUTPUT.write_text(build_page(), encoding="utf-8")
    print(f"Wrote {OUTPUT.name}")
