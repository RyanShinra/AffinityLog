"""Merge the companion (specialist) slides into the main deck and render it as a PDF.

Writes to a build folder and never touches the placeholders in docs/deck/project/.

    python docs/deck/assemble.py --fonts /path/to/Archivo --out build/deck

Produces build/deck/slides/*.html (the merged deck) and build/deck/AffinityLog.pdf,
one 1920x1080 page per slide, in project/deck.json order.

Two kinds of merge, per docs/handoff.md: *terms* and *models* moved to the companion deck
whole, but *corpus* moved only its <table>, so copying that file whole would bring back
slide 6's old title and callout. Every placeholder must be found exactly once, or the
build stops.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from pathlib import Path

DECK = Path(__file__).resolve().parent
MAIN = DECK / "project"
COMPANION = DECK / "specialists"
RENDERS = DECK / "renders"

# slide id -> how it merges. "whole" replaces the file; "table" swaps the placeholder <p>
# for the companion slide's <table>.
MERGES = {"terms": "whole", "models": "whole", "corpus": "table"}
TABLE_PLACEHOLDER = re.compile(r"[ \t]*<p [^>]*>Run-by-run table\. Lives in the companion deck\.</p>\n?")
TABLE = re.compile(r"[ \t]*<table\b.*?</table>\n?", re.S)

# Live-artifact image blobs -> the repo files they were uploaded from (docs/handoff.md).
BLOBS = {
    "b5091e9b59302553350add1c5bf3081f": "antibody-her2.png",
    "deadc89e59258c725f2bf53a4eab3cb3": "final_single.png",
    "f18fb9f1b102899cc0147bb687715f82": "final_pair.png",
    "c053ae07c70d6b4eb394ea7fff8cd24f": "final_complex.png",
}


def exactly_one(pattern: re.Pattern[str], text: str, what: str) -> re.Match[str]:
    found = list(pattern.finditer(text))
    if len(found) != 1:
        raise SystemExit(f"{what}: expected exactly one match, found {len(found)}")
    return found[0]


def merge(slide_id: str) -> str:
    main = (MAIN / "slides" / f"{slide_id}.html").read_text()
    kind = MERGES.get(slide_id)
    if kind is None:
        return main
    companion = (COMPANION / "slides" / f"{slide_id}.html").read_text()
    if kind == "whole":
        exactly_one(re.compile(r"Lives in the companion deck\."), main, f"{slide_id} placeholder")
        return companion
    slot = exactly_one(TABLE_PLACEHOLDER, main, f"{slide_id} placeholder")
    table = exactly_one(TABLE, companion, f"{slide_id} companion table").group(0)
    return main[: slot.start()] + table + main[slot.end() :]


def with_local_images(html: str) -> str:
    def swap(m: re.Match[str]) -> str:
        name = BLOBS.get(m.group(1))
        if name is None:
            raise SystemExit(f"unknown image blob {m.group(1)}")
        return f'src="{(RENDERS / name).as_uri()}"'

    return re.sub(r'src="/_blob/([0-9a-f]+)"', swap, html)


def _attr(tag: str, name: str) -> str:
    return exactly_one(re.compile(rf'\b{name}="([^"]*)"'), tag, f"{name} in {tag}").group(1)


def _css(tag: str, name: str) -> str:
    what = f"{name} in {tag}"
    return exactly_one(re.compile(rf'(?<=[";\s]){name}:([^;"]+)'), tag, what).group(1).strip()


def _connector(tag: str) -> str:
    """A straight line with an open head at its end, in the host <div>'s coordinates."""
    x1, y1, x2, y2 = (float(_attr(tag, n)) for n in ("x1", "y1", "x2", "y2"))
    width = float(_css(tag, "border-width").removesuffix("px"))
    length, angle = math.hypot(x2 - x1, y2 - y1), math.degrees(math.atan2(y2 - y1, x2 - x1))
    head = width * 3.5
    return (
        '<svg width="1" height="1" style="position:absolute;left:0;top:0;overflow:visible">'
        f'<path transform="translate({x1} {y1}) rotate({angle})" '
        f'd="M0 0H{length}M{length - head} {-head}L{length} 0L{length - head} {head}" '
        f'fill="none" stroke="{_css(tag, "color")}" stroke-width="{width}" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def _shape(tag: str) -> str:
    if _attr(tag, "kind") != "arrow-right":
        raise SystemExit(f"no drawing for {tag}")
    # The head is the last 40% of the length (format.md, Shapes & icons).
    return (
        f'<div style="{_attr(tag, "style")};flex-shrink:0;'
        'clip-path:polygon(0 25%,60% 25%,60% 0,100% 50%,60% 100%,60% 75%,0 75%)"></div>'
    )


def _icon(tag: str) -> str:
    if _attr(tag, "name") != "Lock":
        raise SystemExit(f"no drawing for {tag}")
    return (
        f'<svg viewBox="0 0 24 24" style="{_attr(tag, "style")};flex-shrink:0" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linejoin="round">'
        '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
    )


def with_drawn_tags(html: str) -> str:
    """Draw the Slides-only tags, which a plain browser silently leaves blank."""
    drawings = {"connector": _connector, "shape": _shape, "icon": _icon}

    def draw(m: re.Match[str]) -> str:
        return drawings[m.group(1)](m.group(0))

    html = re.sub(r"<x-(connector|shape|icon)\b[^>]*></x-\1>", draw, html)
    left = re.search(r"<x-[^>]*>", html)
    if left:
        raise SystemExit(f"no drawing for {left.group(0)}")
    return html


def page(section: str, fonts: Path) -> str:
    faces = "".join(
        f"@font-face{{font-family:Archivo;src:url('{(fonts / f).as_uri()}') "
        f"format('truetype-variations');font-weight:100 900;font-style:{style}}}"
        for f, style in [
            ("Archivo-VariableFont_wdth,wght.ttf", "normal"),
            ("Archivo-Italic-VariableFont_wdth,wght.ttf", "italic"),
        ]
    )
    # The deck format applies no default margins; a plain browser page does (docs/handoff.md).
    return (
        "<!doctype html><html><head><meta charset='utf-8'><style>"
        f"{faces}*{{margin:0;padding:0;box-sizing:border-box}}"
        "@page{size:1920px 1080px;margin:0}"
        "html,body{width:1920px}"
        "section{position:relative;width:1920px;height:1080px;overflow:hidden;"
        "break-after:page;page-break-after:always}"
        # What the Slides runtime gives a plain <table> (format.md, Tables): full width,
        # cells padded 0.35em 0.6em, hairlines between rows, a header row.
        "table{width:100%;border-collapse:collapse}"
        "th,td{padding:.35em .6em;text-align:left;vertical-align:top}"
        "tr+tr>th,tr+tr>td{border-top:1px solid rgba(128,128,128,.3)}"
        "th{font-weight:600}"
        f"</style></head><body>{section}</body></html>"
    )


# Rendered by Node's Playwright, which any cloud session here has preinstalled; the Python
# package is not a project dependency.
RENDER_JS = """
const { chromium } = require('playwright');
(async () => {
  const [html, pdf] = process.argv.slice(1);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file://' + html);
  await page.evaluate(() => document.fonts.ready);
  if (!(await page.evaluate(() => document.fonts.check('600 64px Archivo')))) {
    console.error('Archivo did not load; the PDF would fall back to Tahoma');
    process.exit(1);
  }
  await page.pdf({ path: pdf, width: '1920px', height: '1080px', printBackground: true });
  await browser.close();
})();
"""


def render(html_file: Path, pdf: Path) -> None:
    subprocess.run(["node", "-e", RENDER_JS, str(html_file), str(pdf.resolve())], check=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fonts", type=Path, required=True, help="folder holding the Archivo TTFs")
    ap.add_argument("--out", type=Path, default=Path("build/deck"))
    args = ap.parse_args()

    order = json.loads((MAIN / "deck.json").read_text())["order"]
    missing = set(MERGES) - set(order)
    if missing:
        raise SystemExit(f"merge targets not in the deck order: {sorted(missing)}")

    slides_dir = args.out / "slides"
    slides_dir.mkdir(parents=True, exist_ok=True)
    sections = []
    for slide_id in order:
        merged = merge(slide_id)
        (slides_dir / f"{slide_id}.html").write_text(merged)
        sections.append(with_drawn_tags(with_local_images(merged)))

    html_file = args.out / "deck.html"
    html_file.write_text(page("\n".join(sections), args.fonts.resolve()))
    pdf = args.out / "AffinityLog.pdf"
    render(html_file.resolve(), pdf)
    print(f"{len(order)} slides -> {pdf}")


if __name__ == "__main__":
    main()
