"""Raster card illustrations: art_raster/<slug>.png (originals from the image generator, see illustration_prompts.md)
-> art_print/<slug>.jpg (1400 px wide, for the PnP / print PDFs) and web/art/<slug>.webp (480 px wide, browser game).

python src/make_art.py

The originals are large (~2 MB each) and stay out of git; art_print/ is the committed master for all builds.
make_pnp.py / make_expansion.py / export_web_data.py prefer the raster image and fall back to art/<slug>.svg.
"""
from pathlib import Path

from PIL import Image

from paths import ART_PRINT, ART_RASTER

SRC, PRINT = ART_RASTER, ART_PRINT
PRINT_W, WEB_W = 1400, 480


def resized(im, w):
    return im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def main():
    PRINT.mkdir(exist_ok=True)
    n = 0
    for f in sorted(SRC.glob("*")):
        if f.suffix.lower() not in (".png", ".webp", ".jpg", ".jpeg"):
            continue
        im = Image.open(f).convert("RGB")
        resized(im, PRINT_W).save(PRINT / f"{f.stem}.jpg", quality=90, optimize=True, progressive=True)
        n += 1
    print(f"wrote {n} images to assets/art_print/")


if __name__ == "__main__":
    main()
