# exploding-kittens-site

Interactive Exploding Kittens rules guide: setup by player count, every card explained, turn flow, combos, FAQ, tips, and a printable one-page cheat sheet.

Live site: [explodingkittensrules.com](https://explodingkittensrules.com/)

## Local preview

```bash
npx serve .
```

Links use clean addresses like `/cheatsheet`, so use a server that supports them.

- Rules: `index.html`
- Cheat sheet: `cheatsheet.html`
- Question pages: `how-many-defuse-cards.html`, `nope-skip-attack.html`, `five-different-cards.html`, `party-pack.html`
- Page not found: `404.html`
- Shared styles: `site.css` (the cheat sheet keeps its own styles so it prints cleanly)

## Cheat sheet PDFs

The files in `downloads/` are made from `cheatsheet.html`. After changing it, run:

```bash
pip install weasyprint
python3 scripts/build-pdf.py
```

## Rules source

Checked against the publisher's 2025 Original Edition rulebook. The question pages also use the 2015, 2017, 2022 and 2023 rulebooks and say where they differ.

## Deploy

The site is static HTML. Vercel is configured in `vercel.json` (`cleanUrls`, security headers, cache rules).

## Note

Exploding Kittens™ is a trademark of its owner. This is a fan-made interactive rules guide, not affiliated with Exploding Kittens, Inc.
