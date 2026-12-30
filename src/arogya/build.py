"""Assemble the page from content and templates."""

from pathlib import Path

from . import content
from .render import fill, render_page

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "index.html"


def build_page():
    """Return the complete HTML document."""
    return render_page(content)


def build_files():
    """Return the files that help search engines find the page."""
    return {
        name: fill(name, site_url=content.CLINIC.site_url)
        for name in ("robots.txt", "sitemap.xml")
    }


def main():
    """Write the page to the repository root, where GitHub Pages serves it."""
    OUTPUT.write_text(build_page(), encoding="utf-8")
    files = build_files()
    for name, text in files.items():
        (ROOT / name).write_text(text, encoding="utf-8")
    print("Wrote", ", ".join([OUTPUT.name, *files]))
