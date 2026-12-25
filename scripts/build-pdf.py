"""Rebuild the two cheat sheet PDFs from cheatsheet.html.

Run this after any change to cheatsheet.html:

    pip install weasyprint
    python3 scripts/build-pdf.py

Needs the Outfit and Inter fonts installed. This folder is not deployed.
"""
import re
from pathlib import Path

from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
SIZES = {
    "us-letter": ("8.5in", "11in", ".36in .5in 0", ".14in"),
    "a4": ("210mm", "297mm", ".42in .48in 0", ".2in"),
}

html = (ROOT / "cheatsheet.html").read_text(encoding="utf-8")

# WeasyPrint does not resolve <use> across separate SVGs, so inline each icon.
symbols = {
    name: (box, body)
    for name, box, body in re.findall(
        r'<symbol id="([^"]+)" viewBox="([^"]+)">(.*?)</symbol>', html, re.S
    )
}


def inline_icon(match):
    box, body = symbols[match[1]]
    return f'<svg viewBox="{box}" width="33" height="33">{body}</svg>'


html = re.sub(r'<svg aria-hidden="true"><use href="#([^"]+)"/></svg>', inline_icon, html)
html = re.sub(r"<script.*?</script>", "", html, flags=re.S)
html = re.sub(r"<header.*?</header>", "", html, flags=re.S)
html = re.sub(r'<div class="get-bar">.*?</div>\s*(?=<main)', "", html, flags=re.S)
html = re.sub(r'<div class="print-bar">.*?</div>', "", html, flags=re.S)
html = re.sub(r"<footer.*?</footer>", "", html, flags=re.S)
html = re.sub(r'<link[^>]+(?:preconnect|fonts\.googleapis)[^>]*>', "", html)
html = html.replace("var(--card-border)", "#e0d8cc")
html = html.replace('src="/favicon.svg"', f'src="{(ROOT / "favicon.svg").as_uri()}"')

for name, (width, height, pad, gap) in SIZES.items():
    fit = f"""<style>
    @page {{ size: {width} {height}; margin: 0 }}
    html, body {{ background: #fff }}
    /* WeasyPrint's grid support is partial, so lay the columns out with flex. */
    .page {{ display: block; width: {width}; max-width: none; height: auto; margin: 0;
             padding: {pad}; box-shadow: none }}
    .page > * {{ margin-bottom: {gap} }}
    .page > :last-child {{ margin-bottom: 0 }}
    .row {{ display: flex; justify-content: space-between; gap: 0 }}
    .row > .block {{ width: 48.4% }}
    .cards {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 }}
    .cards .card {{ box-sizing: border-box; width: 48.4%; padding: .05in 0 }}
    .cards .card[style] {{ width: 100% }}
    .sheet-head img {{ width: .68in; height: .68in }}
    .kittens {{ margin-top: .1in }}
    .num li {{ font-size: 9.9pt; margin-bottom: .055in }}
    .combo, .tips li, .kitten-box, .phase span {{ font-size: 9.4pt }}
    .tips li {{ margin-bottom: .045in }}
    .card .t b {{ font-size: 11pt }}
    .card .t p {{ font-size: 9.4pt }}
    .note {{ font-size: 8.8pt }}
    </style></head>"""
    out = ROOT / "downloads" / f"exploding-kittens-cheat-sheet-{name}.pdf"
    doc = HTML(string=html.replace("</head>", fit, 1), base_url=str(ROOT)).render()
    if len(doc.pages) != 1:
        raise SystemExit(f"{name}: {len(doc.pages)} pages, expected 1")
    doc.write_pdf(out)
    print(out.name, f"{out.stat().st_size // 1024} KB")
