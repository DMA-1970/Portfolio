"""Build the public sitemap. Run from the repository root after adding a public page."""
import argparse
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = "https://dma-1970.github.io/Portfolio/"
# Only approved landing pages. Keep test pages, reports, redirects and downloads out.
PAGES = (
    "index.html",
    "cv.html",
    "WorkProjects.html",
    "continuous-development.html",
    "university-of-essex.html",
)


def generate():
    root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in PAGES:
        if not Path(page).is_file():
            raise SystemExit(f"Missing public page: {page}")
        node = ET.SubElement(root, "url")
        ET.SubElement(node, "loc").text = BASE + ("" if page == "index.html" else page)
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("sitemap.xml"))
    args = parser.parse_args()
    args.output.write_bytes(generate())
