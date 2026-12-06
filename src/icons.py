"""Drawn game icons replacing the emoji glyphs (prompts: icon_prompts.md / make_icon_prompts.py).

python src/icons.py   -> icons_src/<slug>.webp (generator output, white background) -> icons/<slug>.png (transparent, trimmed,
                     square, 256 px) and web/icons/ (same files, for the browser game)

iconify(html, prefix) swaps every icon emoji in the *text* of an HTML string (never inside tags/attributes, so
tooltips in data-tip keep their emoji) for <img class="ic" src="{prefix}icons/<slug>.png">. Used by make_pnp.py,
make_rules_pdf.py, make_expansion.py; the browser game does the same in ui.js (ICON_FILE).
"""
import re
import shutil
from pathlib import Path

from paths import ICONS, ICONS_SRC, WEB as WEB_DIR

SRC, OUT, WEB = ICONS_SRC, ICONS, WEB_DIR / "icons"
SIZE = 256

# emoji -> file slug (keep in step with ICON_FILE in web/ui.js)
ICONS = {
    "⚡": "sector-electricity", "🔥": "sector-gas", "💧": "sector-water", "♨": "sector-heat", "📡": "sector-telecom",
    "🗺": "tech-gis", "📊": "tech-business-app", "🔌": "tech-interfaces", "📱": "tech-mobile",
    "🎫": "ticket", "★": "victory-point", "🔧": "customizing", "🧬": "data-model-change", "⚙": "ship-cost",
    "💰": "license-fee", "🔁": "maintenance", "✋": "hand", "🏆": "award", "🏅": "award",
}
EMOJI_RE = re.compile("(" + "|".join(map(re.escape, ICONS)) + ")️?")
_TAG = re.compile(r"(<[^>]*>)")
_SKIP = re.compile(r"<(style|script|title)\b[^>]*>.*?</\1>", re.S | re.I)


def img(ch, prefix=""):
    ch = ch.replace("️", "")
    return f'<img class="ic" src="{prefix}icons/{ICONS[ch]}.png" alt="{ch}">'


def iconify(html, prefix=""):
    """Replace icon emoji in text nodes only (style/script/title blocks and all tag attributes stay untouched)."""
    def text(seg):
        return EMOJI_RE.sub(lambda m: img(m.group(1), prefix), seg)

    out, pos = [], 0
    for m in _SKIP.finditer(html):
        out.append(_iconify_part(html[pos:m.start()], text))
        out.append(m.group(0))
        pos = m.end()
    out.append(_iconify_part(html[pos:], text))
    return "".join(out)


def _iconify_part(part, text):
    return "".join(seg if seg.startswith("<") else text(seg) for seg in _TAG.split(part))


ICON_CSS = """
img.ic { height: 1.15em; width: 1.15em; vertical-align: -0.22em; display: inline-block; object-fit: contain; }
"""


def apply(doc, prefix=""):
    """Whole HTML document: icons in the text + the icon CSS (needs a <style> block)."""
    return iconify(doc, prefix).replace("</style>", ICON_CSS + "</style>", 1)


def build():
    """White background -> transparent (flood fill from the border, soft edge against the dark outline), trim, square."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter

    OUT.mkdir(exist_ok=True)
    for f in sorted(SRC.glob("*.webp")):
        src = Image.open(f).convert("RGB")
        rgb = np.asarray(src).astype(float)
        light = rgb.min(axis=2)                       # white and near-white background
        # background = near-white region connected to the border (enclosed whites, e.g. the gear hole, stay)
        mask = Image.fromarray(np.where(light > 225, 255, 0).astype("uint8")).copy()  # copy: fromarray images can be read-only
        w, h = mask.size
        for x, y in [(x, y) for x in range(0, w, 8) for y in (0, h - 1)] + [(x, y) for y in range(0, h, 8) for x in (0, w - 1)]:
            if mask.getpixel((x, y)) == 255:
                ImageDraw.floodfill(mask, (x, y), 128)
        bg = np.asarray(mask) == 128
        # anti-aliased fringe: pixels next to the background get alpha from how far they are from white
        near = (np.asarray(Image.fromarray((bg * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9))) > 0) & ~bg
        alpha = np.where(bg, 0.0, 1.0)
        a = np.clip((255 - light) / (255 - 40), 0, 1)
        alpha[near] = a[near]
        # un-mix the white from fringe colours
        rgba = np.dstack([rgb, alpha * 255])
        fr = near & (alpha > 0)
        for c in range(3):
            ch = rgb[..., c]
            ch[fr] = np.clip((ch[fr] - 255 * (1 - alpha[fr])) / alpha[fr], 0, 255)
            rgba[..., c] = ch
        im = Image.fromarray(rgba.astype("uint8"), "RGBA")
        im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
        side = max(im.size)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
        sq.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / f"{f.stem}.png", optimize=True)
    missing = set(ICONS.values()) - {p.stem for p in OUT.glob("*.png")}
    if missing:
        raise SystemExit("missing icons: " + ", ".join(sorted(missing)))
    if WEB.exists():
        shutil.rmtree(WEB)
    shutil.copytree(OUT, WEB)
    print(f"wrote {len(list(OUT.glob('*.png')))} icons to icons/ and web/icons/")


if __name__ == "__main__":
    build()
