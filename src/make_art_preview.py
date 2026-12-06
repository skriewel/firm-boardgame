"""One A4 sheet with every card that already has art (art/*.svg), for reviewing illustrations.

python src/make_art_preview.py            -> art_preview_v<VERSION>.pdf
python src/make_art_preview.py --lang de  -> art_preview_v<VERSION>_de.pdf
"""
import re
import subprocess
import sys

import build_cards as B
import make_pnp as P

if "--lang" in sys.argv:
    P.LANG = sys.argv[sys.argv.index("--lang") + 1]

picked, seen = [], set()
for card in P.main_cards() + P.customer_cards() + P.other_cards():
    if "pic" not in card:
        continue
    name = re.search(r'class="name"[^>]*>([^<]*)<', card).group(1)
    if name not in seen:
        seen.add(name)
        picked.append(card)

doc = (f"<!doctype html><html><head><meta charset='utf-8'><title>Art preview</title><style>{P.CSS}</style></head>"
       f"<body>{''.join(P.sheets(picked))}</body></html>")
out_html = P.out_path(f"art_preview_v{B.VERSION}{P.suffix()}.html")
out_pdf = out_html.with_suffix(".pdf")
out_html.write_text(doc, encoding="utf-8")
P.print_pdf(out_html, out_pdf)
print(f"wrote {out_pdf.name} ({len(picked)} cards)")
