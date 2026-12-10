"""Exports the card data from build_cards.py to web/data.js for the browser game.

python src/export_web_data.py
"""
import json
import random
import re
import shutil
from pathlib import Path

import build_cards as B
import expansion as X
import booster as BO
import booster2 as B2
import i18n_de as T

from paths import ART, ART_PRINT, COVER, WEB, out_path, strip_assets

OUT = WEB / "data.js"
ART_SRC = ART
ART_OUT = OUT.parent / "art"
ART_RASTER = ART_PRINT   # raster illustrations (make_art.py); preferred over the SVGs
USED_ART = set()
WEB_W = 480


def art(en):
    """Relative web path of the card illustration (raster art_print/<slug>.jpg -> art/<slug>.webp, else
    art/<slug>.svg; slug of the English name, same rule as make_pnp.py), or ''."""
    slug = re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")
    if (ART_RASTER / f"{slug}.jpg").exists():
        USED_ART.add(slug)
        return f"art/{slug}.webp"
    if not (ART_SRC / f"{slug}.svg").exists():
        return ""
    USED_ART.add(slug)
    return f"art/{slug}.svg"


def copy_art():
    """Mirror the used SVGs into web/art/ (plain <img> files, so the game still works from file://)."""
    if ART_OUT.exists():
        shutil.rmtree(ART_OUT)
    ART_OUT.mkdir(parents=True)
    for slug in sorted(USED_ART):
        jpg = ART_RASTER / f"{slug}.jpg"
        if jpg.exists():
            from PIL import Image
            im = Image.open(jpg).convert("RGB")
            if im.width > WEB_W:
                im = im.resize((WEB_W, round(im.height * WEB_W / im.width)), Image.LANCZOS)
            im.save(ART_OUT / f"{slug}.webp", quality=82, method=6)
        else:
            shutil.copy(ART_SRC / f"{slug}.svg", ART_OUT / f"{slug}.svg")


def tde(text):
    """German card text (from i18n_de.py, the same source as the German PnP/rules); fails loudly if missing."""
    return T.TEXT[text] if text else text


def kw_de(kw):
    """Short German keyword list, e.g. "Committee; National" -> "Gremium; Bundesweit"."""
    return "; ".join(T.KEYWORD_TEXT[k.strip()].split(":")[0].split(" Nimm")[0].rstrip(".") for k in kw.split(";") if k.strip())


def export_expansion():
    """Expansion 'Change Request' E0.6 (expansion.py): core pack + the two optional modules."""
    ctype_de = T.CUSTOMER_TYPE | X.EXP_CUSTOMER_TYPES
    import make_pnp  # English keyword texts of the base game (expansion customers may reuse base keywords)
    kwt = lambda k: X.EXP_KEYWORDS.get(k) or (make_pnp.KEYWORD_TEXT[k], T.KEYWORD_TEXT[k])
    kws = lambda kw, i: "; ".join((kwt(k.strip())[i].split(":")[0] if k.strip() in X.EXP_KEYWORDS else (k.strip() if i == 0 else kw_de(k)))
                                  for k in kw.split(";") if k.strip())
    kwfull = lambda kw, i: " ".join(kwt(k.strip())[i] for k in kw.split(";") if k.strip())
    return dict(
        roles=[dict(art=art(r[0]), name=r[0], nameDe=r[1], key=r[2], keyDe=T.ROLE_LABEL[r[2]], abil=r[3], ability=r[4], abilityDe=r[5],
                    flavor=r[6], flavorDe=r[7], exp=True) for r in X.EXP_ROLES],
        customers=[dict(id=f"X{i:02d}", art=art(c[0]), name=c[0], nameDe=c[1], type=c[2], sectors=c[3], tech=c[4], fee=c[5],
                        payout=c[6], maint=c[7], stars=c[8], kw=c[9], typeDe=ctype_de[c[2]], kwDe=kws(c[9], 1),
                        kwText=kwfull(c[9], 0), kwTextDe=kwfull(c[9], 1), exp=True) for i, c in enumerate(X.EXP_CUSTOMERS, 1)],
        events=[dict(art=art(e[0]), name=e[0], nameDe=e[1], effect=e[2], effectDe=e[3], exp=True) for e in X.EXP_EVENTS],
        awards=[dict(art=art(a[0]), name=a[0], nameDe=a[1], cond=a[2], condDe=a[3], exp=True) for a in X.EXP_AWARDS],
        objectives=[dict(art=art(o[0]), name=o[0], nameDe=o[1], cond=o[2], condDe=o[3], stars=o[4], key=o[5]) for o in X.OBJECTIVES],
        objectiveFlavor=X.OBJECTIVE_FLAVOR[0], objectiveFlavorDe=X.OBJECTIVE_FLAVOR[1],
        mottos=[dict(art=art(m[0]), name=m[0], nameDe=m[1], rule=m[2], ruleDe=m[3], key=m[4]) for m in X.MOTTOS],
    )


def export_booster():
    """Mini expansion 'Hotfix' (booster.py): awards and events; target agreements and mottos for the two modules."""
    return dict(
        version=BO.VERSION,
        awards=[dict(art=art(a[0]), name=a[0], nameDe=a[1], cond=a[2], condDe=a[3], booster=True) for a in BO.AWARDS],
        events=[dict(art=art(e[0]), name=e[0], nameDe=e[1], effect=e[2], effectDe=e[3], booster=True) for e in BO.EVENTS],
        objectives=[dict(art=art(o[0]), name=o[0], nameDe=o[1], cond=o[2], condDe=o[3], stars=o[4], key=o[5], booster=True) for o in BO.OBJECTIVES],
        mottos=[dict(art=art(m[0]), name=m[0], nameDe=m[1], rule=m[2], ruleDe=m[3], key=m[4], booster=True) for m in BO.MOTTOS],
    )


def export_booster2():
    """Second expansion 'Test Case' / 'Testfall' (booster2.py, formerly 'Hotfix 2'): the roles Management (counts as Sales, ability key CEO) and
    Training (counts as Consultant, ability key Training) and the award Year-End Closer."""
    return dict(
        version=B2.VERSION,
        roles=[dict(art=art(r[0]), name=r[0], nameDe=r[1], key=r[2], keyDe=T.ROLE_LABEL[r[2]], abil=r[3], ability=r[4], abilityDe=r[5],
                    flavor=r[6], flavorDe=r[7], hotfix2=True) for r in B2.ROLES],
        awards=[dict(art=art(a[0]), name=a[0], nameDe=a[1], cond=a[2], condDe=a[3], hotfix2=True) for a in B2.AWARDS],
        # T0.4: replacement for the base game's Project Development role card (3 🔧, no 🎫 per covered sector)
        replaceRoles=[dict(art=art(r[0]), name=r[0], nameDe=r[1], key=r[2], keyDe=T.ROLE_LABEL[r[2]], ability=r[4], abilityDe=r[5],
                           flavor=r[6], flavorDe=r[7], sectorTools=B2.SECTOR_TOOLS[0], sectorTix=B2.SECTOR_TOOLS[1], hotfix2=True)
                      for r in B2.REPLACEMENT_ROLES],
        # T0.3: 24 main-deck cards, same fields as the base game's main cards
        main=[dict(c, art=art(c["name"]), roleDe=T.ROLE_LABEL[c["role"]], hotfix2=True) for c in B2.main_cards()],
    )


RULES_OUT = OUT.parent / "rules"


def copy_rules():
    """Copy the current rules (HTML, made by make_rules_pdf.py / make_expansion.py) and their cover images to web/rules/
    under stable names, so the game's links never change."""
    here = Path(__file__).parent
    exp = re.search(r'^EXP = "([^"]+)"', (here / "make_expansion.py").read_text(encoding="utf-8"), re.M).group(1)
    RULES_OUT.mkdir(exist_ok=True)
    for old in RULES_OUT.glob("*"):
        old.unlink()
    for src, dst in ((f"rules_v{B.VERSION}.html", "rules_en.html"), (f"rules_v{B.VERSION}_de.html", "rules_de.html"),
                     (f"rules_change-request_E{exp}_de.html", "rules_change-request_de.html"),
                     (f"rules_change-request_E{exp}_en.html", "rules_change-request_en.html"),
                     (f"rules_hotfix_H{BO.VERSION}_de.html", "rules_hotfix_de.html"),
                     (f"rules_hotfix_H{BO.VERSION}_en.html", "rules_hotfix_en.html"),
                     (f"rules_test-case_T{B2.VERSION}_de.html", "rules_test-case_de.html"),
                     (f"rules_test-case_T{B2.VERSION}_en.html", "rules_test-case_en.html")):
        if not out_path(src).exists():
            print(f"warning: {src} missing (run make_rules_pdf.py / make_expansion.py first)")
            continue
        html = strip_assets(out_path(src).read_text(encoding="utf-8"))
        for img in set(re.findall(r'src="cover/([^"]+)"', html)):
            shutil.copyfile(COVER / img, RULES_OUT / img)
        html = html.replace('src="cover/', 'src="').replace('src="icons/', 'src="../icons/')
        # sample cards use the print raster art_print/<slug>.jpg; on the web the same picture is web/art/<slug>.webp
        html = re.sub(r'src="art_print/([a-z0-9-]+)\.jpg"',
                      lambda m: f'src="../art/{m.group(1)}.webp"' if (ART_OUT / f"{m.group(1)}.webp").exists() else m.group(0), html)
        (RULES_OUT / dst).write_text(html, encoding="utf-8")


HERO_OUT = WEB / "img"
HERO_BOX = (0.325, 0.241, 0.638, 0.895)  # the rocket on the base-game cover (left, top, right, bottom as fractions)


def make_hero():
    """Cut the rocket out of the base-game cover (one per language: its sticker is translated) for the start page."""
    from PIL import Image
    HERO_OUT.mkdir(exist_ok=True)
    for lang in ("de", "en"):
        src = COVER / f"cover_v{B.VERSION}_{lang}.png"
        if not src.exists():
            print(f"warning: {src.name} missing, start page keeps its old rocket")
            continue
        im = Image.open(src).convert("RGB")
        w, h = im.size
        im = im.crop(tuple(round(f * s) for f, s in zip(HERO_BOX, (w, h, w, h))))
        im.thumbnail((360, 720))
        im.save(HERO_OUT / f"rocket_{lang}.webp", quality=82, method=6)


APP_ICON_BOX = (0.32, 0.255, 0.68, 0.615)  # square around the rocket's nose and BIS label on the cover (above the translated sticker)


def make_app_icons():
    """App icons for the installable web app (manifest, favicon, home screen) from the English base-game cover.
    Normal icons show the crop edge to edge; the maskable one puts it on a blurred, enlarged copy of itself, so Android's
    round or squircle mask (safe zone: the inner 80 %) never cuts the nose and never shows a seam."""
    from PIL import Image, ImageFilter
    src = COVER / f"cover_v{B.VERSION}_en.png"
    if not src.exists():
        print(f"warning: {src.name} missing, app icons stay as they are")
        return
    im = Image.open(src).convert("RGB")
    w, h = im.size
    sq = im.crop(tuple(round(f * s) for f, s in zip(APP_ICON_BOX, (w, h, w, h))))
    for size, name in ((512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png"), (48, "favicon-48.png")):
        sq.resize((size, size), Image.LANCZOS).save(HERO_OUT / name, optimize=True)
    bg = sq.resize((512, 512), Image.LANCZOS).filter(ImageFilter.GaussianBlur(24))
    fade = Image.new("L", (420, 420), 0)
    fade.paste(255, (18, 18, 402, 402))
    bg.paste(sq.resize((420, 420), Image.LANCZOS), (46, 46), fade.filter(ImageFilter.GaussianBlur(9)))  # soft edge, no seam
    bg.save(HERO_OUT / "icon-maskable-512.png", optimize=True)


def write_precache():
    """web/precache.json: every picture the game shows (art, icons, start page, app icons). The service worker (web/sw.js)
    loads them when it is installed, so the installed app has all card pictures offline, not only the ones already seen."""
    files = sorted(p.relative_to(WEB).as_posix() for d in ("art", "icons", "img") for p in (WEB / d).iterdir()
                   if p.suffix.lower() in (".webp", ".png", ".jpg", ".svg"))
    (WEB / "precache.json").write_text(json.dumps(files, indent=0) + "\n", encoding="utf-8")


def main():
    import make_pnp  # STD_LINES: standard-action lines of the employee types
    tops = [(en, de, role, cost, s, ab) for en, de, role, cost, skills, ab in B.EMPLOYEES for s in skills]
    bots = B.BOTTOMS[:]
    random.Random(B.SEED).shuffle(bots)  # same pairing as spreadsheet, PnP and simulator
    main_cards = []
    for i, ((en, de, role, cost, skills, ab), b) in enumerate(zip(tops, bots), 1):
        main_cards.append(dict(id=f"M{i:02d}", art=art(en), name=en, nameDe=de, role=role, cost=cost, skills=skills, ability=ab, abilityDe=tde(ab), roleDe=T.ROLE_LABEL[role],
                               btype=b[0], bname=b[1], bnameDe=b[2], bicons=b[3], ship=b[4], stars=b[5], dm=b[6],
                               flavor=b[7], flavorDe=tde(b[7])))
    customers = [dict(id=f"C{i:02d}", art=art(c[0]), name=c[0], nameDe=c[1], type=c[2], sectors=c[3], tech=c[4], fee=c[5],
                      payout=c[6], maint=c[7], stars=c[8], kw=c[9],
                      typeDe=T.CUSTOMER_TYPE[c[2]], kwDe=kw_de(c[9])) for i, c in enumerate(B.CUSTOMERS, 1)]
    data = dict(
        version=B.VERSION,
        main=main_cards,
        customers=customers,
        roles=[dict(art=art(r[0]), name=r[0], nameDe=r[1], key=r[2], keyDe=T.ROLE_LABEL[r[2]], ability=r[3], abilityDe=tde(r[3]),
                    flavor=r[4], flavorDe=tde(r[4])) for r in B.ROLES],
        events=[dict(art=art(e[0]), name=e[0], nameDe=e[1], effect=e[2], effectDe=tde(e[2])) for e in B.EVENTS],
        awards=[dict(art=art(a[0]), name=a[0], nameDe=a[1], cond=a[2], condDe=tde(a[2])) for a in B.AWARDS],
        quarters=[dict(art=art(q[0]), name=q[0], nameDe=q[1], rule=q[2], ruleDe=tde(q[2])) for q in B.QUARTERS],
        core=dict(art=art(B.CORE[0]), name=B.CORE[0], nameDe=B.CORE[1], icons=B.CORE[2], text=B.CORE[3]),
        roleLabelDe=T.ROLE_LABEL,
        # standard actions per employee type, shown above the card's own ability (same lines as the print, make_pnp.py)
        stdLines={role: [dict(name=n, nameDe=nd, text=t, textDe=td) for n, nd, t, td in lines]
                  for role, lines in make_pnp.STD_LINES.items()},
        close=B.CLOSE,  # 🎫 per "Close tickets" by employee name ({n} in the Support line); default 1
        exp=export_expansion(),
        booster=export_booster(),
        booster2=export_booster2(),
    )
    OUT.parent.mkdir(exist_ok=True)
    copy_art()
    copy_rules()
    make_hero()
    make_app_icons()
    write_precache()
    OUT.write_text("// Generated by export_web_data.py from build_cards.py — do not edit by hand.\n"
                   "window.GAME_DATA = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(f"wrote {OUT} (v{B.VERSION}: {len(main_cards)} main, {len(customers)} customers, {len(USED_ART)} illustrations; expansion: "
          f"{len(data['exp']['customers'])} customers, {len(data['exp']['objectives'])} objectives, {len(data['exp']['mottos'])} mottos)")
    allart = {f.stem for f in ART_SRC.glob("*.svg")} | {f.stem for f in ART_RASTER.glob("*.jpg")}
    missing = [k for k, v in [("main", main_cards), ("customers", customers)] for c in v if not c["art"]]
    if allart - USED_ART:
        print("  art files not matching any card:", ", ".join(sorted(allart - USED_ART)))
    if missing:
        print("  cards without art:", len(missing))


if __name__ == "__main__":
    main()
