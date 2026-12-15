#!/usr/bin/env python3
"""Build StealthMax_Manual.pdf from StealthMax_Manual.md.

The Markdown is converted to HTML with print styling, then printed to PDF by a
headless Chrome/Chromium. Images are downscaled to JPEG first to keep the PDF small.

Requirements:
    pip install markdown pillow beautifulsoup4
    Google Chrome or Chromium (set the CHROME environment variable if it is not found)

Usage (from anywhere; defaults to the files next to this script):
    python3 build_pdf.py [manual.md] [output.pdf]
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

import markdown
from bs4 import BeautifulSoup, Tag
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
@page { size: A4; margin: 14mm 13mm 16mm 13mm;
  @bottom-center { content: counter(page) " / " counter(pages); font: 9pt sans-serif; color:#666; } }
body { font: 10pt/1.38 -apple-system, "Helvetica Neue", Arial, sans-serif; color:#1b1b1b; }
h1 { font-size: 21pt; margin: 0 0 6pt; color:#b3121b; }
h2 { font-size: 14.5pt; color:#b3121b; border-bottom: 1.5pt solid #b3121b; padding-bottom: 2pt;
     margin: 14pt 0 6pt; break-after: avoid; }
h3 { font-size: 11.5pt; margin: 10pt 0 4pt; break-after: avoid; }
hr { display:none; }
table { border-collapse: collapse; margin: 4pt 0 8pt; font-size: 8.8pt; break-inside: avoid; }
th, td { border: 0.6pt solid #bbb; padding: 2.5pt 5pt; vertical-align: top; }
th { background: #f1f1f1; }
code { font-size: 8.6pt; background:#f3f3f3; padding: 0 2pt; border-radius: 2pt; }
blockquote { margin: 6pt 0; padding: 4pt 8pt; border-left: 3pt solid #e0a100; background:#fff8e5;
             break-inside: avoid; }
blockquote p { margin: 2pt 0; }
p:has(> img) { break-inside: avoid; margin: 4pt 0 8pt; }
img { max-height: 62mm; object-fit: contain; vertical-align: top; }
img[alt="Wiring schematic"] { max-height: none; }
img[align="right"] { float: right; max-height: 85mm; margin: 0 0 4pt 8pt; }
/* Switchwire section starts a page so its floated diagram sits beside the steps */
[id="10c-voron-switchwire-dopm"] { break-before: page; margin-top: 0; }
ol, ul { margin: 3pt 0 6pt; padding-left: 18pt; }
li { margin: 1.5pt 0; }
a { color: #0b5cad; text-decoration: none; }
.keep { break-inside: avoid; }
"""

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]


def find_chrome():
    for c in [os.environ.get("CHROME")] + CHROME_CANDIDATES:
        if not c:
            continue
        path = c if os.path.isfile(c) else shutil.which(c)
        if path:
            return path
    sys.exit("Chrome/Chromium not found. Set the CHROME environment variable to its executable.")


def slug(value, sep):
    """GitHub-style heading anchors, so in-document links match GitHub's rendering."""
    v = re.sub(r"<[^>]+>", "", value).strip().lower()
    v = re.sub(r"[^\w\- ]", "", v)
    return v.replace(" ", sep)


def shrink(src, md_dir, img_dir):
    """Downscale an image referenced by the manual to a JPEG and return its file:// URL."""
    path = os.path.normpath(os.path.join(md_dir, src))
    key = hashlib.md5(path.encode()).hexdigest()[:10]
    im = Image.open(path)
    has_alpha = im.mode in ("RGBA", "LA", "P")
    im = im.convert("RGBA" if has_alpha else "RGB")
    im.thumbnail((1100, 1100))
    if has_alpha:
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    dst = os.path.join(img_dir, key + ".jpg")
    im.save(dst, quality=82, optimize=True)
    return "file://" + dst


def keep_headings_with_content(html):
    """Wrap each heading, any headings directly under it, and the following blocks up to
    the first substantial one (table, list, image, callout) in an unbreakable group, so a
    heading never ends up alone at the bottom of a page."""
    soup = BeautifulSoup(html, "html.parser")
    headings = {"h1", "h2", "h3", "h4"}

    def substantial(el):
        return el.name in {"table", "ol", "ul", "blockquote"} or (
            el.name == "p" and el.find("img") is not None)

    for h in list(soup.find_all(["h2", "h3"])):
        parent = h.parent
        if parent is not None and parent.name == "div" and "keep" in parent.get("class", []):
            continue  # already grouped under the heading above it
        group, plain = [h], 0
        for sib in list(h.next_siblings):
            if not isinstance(sib, Tag):
                continue
            if sib.name == "hr":
                break
            group.append(sib)
            if sib.name in headings:
                continue
            plain += 1
            if substantial(sib) or plain >= 3:
                break
        wrap = soup.new_tag("div", attrs={"class": "keep"})
        h.insert_before(wrap)
        for el in group:
            wrap.append(el.extract())
    return str(soup)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("md", nargs="?", default=os.path.join(HERE, "StealthMax_Manual.md"))
    ap.add_argument("pdf", nargs="?", default=os.path.join(HERE, "StealthMax_Manual.pdf"))
    args = ap.parse_args()

    md_dir = os.path.dirname(os.path.abspath(args.md))
    out = os.path.abspath(args.pdf)
    chrome = find_chrome()

    with tempfile.TemporaryDirectory() as work:
        img_dir = os.path.join(work, "img")
        os.makedirs(img_dir)

        with open(args.md, encoding="utf-8") as f:
            text = f.read()
        html = markdown.markdown(text, extensions=["tables", "toc", "md_in_html", "sane_lists"],
                                 extension_configs={"toc": {"slugify": slug}})
        html = re.sub(r'src="([^"]+)"', lambda m: f'src="{shrink(m.group(1), md_dir, img_dir)}"', html)
        html = keep_headings_with_content(html)

        doc = ("<!doctype html><html><head><meta charset='utf-8'>"
               "<title>Nevermore StealthMax Assembly Manual</title>"
               f"<style>{CSS}</style></head><body>{html}</body></html>")
        html_path = os.path.join(work, "manual.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(doc)

        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--allow-file-access-from-files", f"--print-to-pdf={out}",
                        "file://" + html_path],
                       check=True, capture_output=True)
    print("wrote", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
