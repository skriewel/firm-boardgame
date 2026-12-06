"""Rules explainer video (German) for 'Raus damit!'.

python src/make_video.py  -> regelvideo_v<VERSION>_E<EXP>_de.mp4 (+ .srt, _skript.md): base game + expansion "Change Request"

Each scene is a 1920x1080 HTML graphic built from the real card renders (make_pnp / make_expansion, German, with
card art from art_print/, drawn icons from icons/ and the covers from cover/) that
reveals step by step; each step has one narration line (Azure AI Speech, multilingual voice "Seraphina", English words tagged) that is also
burned in as a caption. Needs: Microsoft Edge (Playwright channel "msedge"), imageio-ffmpeg, an Azure Speech key.
Intermediate files go to video_build/.
"""
import json
import re
import subprocess
import wave
from pathlib import Path

import imageio_ffmpeg
from playwright.sync_api import sync_playwright

import build_cards as B
import icons as IC
import make_expansion as XP  # also sets make_pnp to German
import make_pnp as P

P.LANG = "de"
from paths import ASSETS, BUILD, VIDEO

HERE = ASSETS  # base href of the slide HTML: src="cover/…", "art_print/…", "icons/…"
WORK = BUILD / "video_build"
OUT = VIDEO / f"regelvideo_v{B.VERSION}_E{XP.EXP}_de.mp4"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
VOICE = "de-DE-SeraphinaMultilingualNeural"  # Azure AI Speech neural voice (key/region from AZURE_SPEECH_KEY / AZURE_SPEECH_REGION)
FPS = 25

MAIN, CUST, OTHER = P.main_cards(), P.customer_cards(), P.other_cards()
ROLE_CARDS, EVENT_CARDS, AWARD_CARDS = OTHER[0:6], OTHER[6:18], OTHER[18:27]
QUARTER_CARDS, CORE_CARD = OTHER[27:31], OTHER[31]
X_ROLES, X_CUST, X_EA, X_OM = XP.role_cards(), XP.customer_cards(), XP.event_award_cards(), XP.objective_motto_cards()

# Pronunciation, checked by ear with the user (captions keep the normal spelling):
# - English words are marked English, so the multilingual voice says them natively.
#   English parts are slowed down (EN_RATE), because the voice speaks them faster than German.
# - "Raus damit": no stress override (testing the voice's own reading).
# - BIS / GIS are spelled out by the voice unless replaced by the plain words "Biss" / "Giss".
# - A bare "Modul" is read as the maths term (der Modul, MO-dul); IPA and respellings did not help.
#   Only compounds (Fachmodul, Softwaremodul) come out right, so the narration avoids a bare "Modul".
# - "Repository" is narrated as "Repo".
PRON = [
    (r"\bStandup\b", "en", "stand-up"),
    (r"\bService Release\b", "en", "service release"),
    (r"\bCustomizings\b", "en", "customizings"), (r"\bCustomizing\b", "en", "customizing"),
    (r"\bJira\b", "en", "Jira"),
    (r"\bChange Request\b", "en", "change request"),
    (r"\bBIS\b", "sub", "Biss"), (r"\bGIS\b", "sub", "Giss"),
]
RATE = "+25%"  # speaking rate
EN_RATE = "-15%"  # relative slow-down for English parts
TTS_FORMAT = "riff-24khz-16bit-mono-pcm"


def say(text):
    """Narration text -> SSML fragment (English tags / IPA for the words above)."""
    from xml.sax.saxutils import escape, quoteattr
    out, pos = [], 0
    pats = [(re.compile(p), kind, val) for p, kind, val in PRON]
    while pos < len(text):
        best = None
        for rx, kind, val in pats:
            m = rx.search(text, pos)
            if m and (best is None or m.start() < best[0].start()):
                best = (m, kind, val)
        if not best:
            out.append(escape(text[pos:]))
            break
        m, kind, val = best
        out.append(escape(text[pos:m.start()]))
        if kind == "ipa":
            out.append(f'<phoneme alphabet="ipa" ph={quoteattr(val)}>{escape(m.group(0))}</phoneme>')
        elif kind == "sub":
            out.append(f'<sub alias={quoteattr(val)}>{escape(m.group(0))}</sub>')
        else:
            out.append(f'<lang xml:lang="en-US"><prosody rate="{EN_RATE}">{escape(val)}</prosody></lang>')
        pos = m.end()
    return "".join(out)


def azure_creds():
    """Key/region from the environment, or from the user's registry settings (no restart needed). Never printed."""
    import os
    vals = {n: os.environ.get(n) for n in ("AZURE_SPEECH_KEY", "AZURE_SPEECH_REGION")}
    if not all(vals.values()):
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            for n in vals:
                if not vals[n]:
                    vals[n] = winreg.QueryValueEx(k, n)[0]
    return vals["AZURE_SPEECH_KEY"], vals["AZURE_SPEECH_REGION"]


def synth(ssml_fragment, wav_path):
    import urllib.error
    import urllib.request
    key, region = azure_creds()
    ssml = (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="de-DE">'
            f'<voice name="{VOICE}"><prosody rate="{RATE}">{ssml_fragment}</prosody></voice></speak>')
    req = urllib.request.Request(
        f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml.encode("utf-8"), method="POST",
        headers={"Ocp-Apim-Subscription-Key": key, "Content-Type": "application/ssml+xml",
                 "X-Microsoft-OutputFormat": TTS_FORMAT, "User-Agent": "rules-video-builder"})
    import http.client
    for attempt in range(4):  # the service occasionally drops a response mid-stream
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                Path(wav_path).write_bytes(r.read())
            return
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                raise SystemExit(f"Azure TTS error {e.code}: {e.read()[:300]!r}") from None
        except (http.client.IncompleteRead, urllib.error.URLError, TimeoutError):
            pass
        __import__("time").sleep(2 * (attempt + 1))
    raise SystemExit("Azure TTS: no complete response after 4 attempts")


def card(html, zoom=1.0, cls="", extra=""):
    return f'<div class="cw {cls}" style="zoom:{zoom}">{html}{extra}</div>'


def find(cards, text):
    return next(c for c in cards if text in c)


# ---------------------------------------------------------------- scenes
# Each scene: (title, html, [narration per step]). In the html, class sN = visible from step N on,
# oN = visible only in step N, hN = highlighted in step N.
def scenes():
    demo = MAIN[46]
    verband = find(CUST, "Wasser- und Abwasserverband")
    S = []

    S.append(("", f"""
<div class="title">
  <img class="vcover big" src="cover/cover_v{B.VERSION}_de.png" alt="">
  <div class="ttext"><h1>Raus damit!</h1><p>Die Spielregeln in wenigen Minuten</p>
  <p class="small">Grundspiel v{B.VERSION} · mit Erweiterung Change Request E{XP.EXP}</p></div>
</div>""", ["Willkommen bei Raus damit! Dem Kartenspiel über den ganz normalen Wahnsinn in einer Softwarefirma. "
            "In wenigen Minuten erklären wir dir die Regeln, und am Ende die Erweiterung Change Request."]))

    S.append(("Thema & Ziel", f"""
<div class="col center">
  <div class="row big s1"><div class="pill">🏢 FIRMA</div><div class="arrow">entwickelt</div>
     <div class="pill blue">BIS</div><div class="arrow">für</div><div class="pill">{P.chips('⚡🔥💧♨📡')}</div></div>
  <div class="row big s2">{''.join(f'<div class="q">Q{i}</div>' for i in range(1, 5))}<div class="arrow">➜</div>
     <div class="pill gold">🏆 Mitarbeiter des Jahres</div></div>
  <div class="row big s3"><div class="pill">Service Release</div><div class="arrow">➜</div><div class="pill">🔧 kaputt</div>
     <div class="arrow">➜</div><div class="pill red">🎫 Tickets = −1★</div></div>
</div>""", [
        "Ihr arbeitet alle bei FIRMA, dem Hersteller von BIS: einem Betriebsinformationssystem mit GIS "
        "und vielen Fachmodulen für Versorger und Netzbetreiber.",
        "Ein Spiel dauert ein Geschäftsjahr, also vier Quartale. Wer danach die meisten Sterne hat, wird Mitarbeiter des Jahres.",
        "Aber Vorsicht: Bei jedem Service Release gehen Customizings kaputt. Wer viele Customizings hat, sammelt Tickets. "
        "Und die kosten am Ende Punkte.",
    ]))

    overlay = '<div class="ov o2" style="top:1.3mm;height:15mm"></div><div class="ov o3" style="top:56.6mm;height:30.2mm"></div>'
    S.append(("Die Mehrzweckkarte", f"""
<div class="row">
  {card(demo, 2.35, '', overlay)}
  <div class="col left gap">
    <div class="note o2">Oben: <b>Einstellungskosten</b> (Kreis), <b>Rolle</b>, <b>Fähigkeiten</b> und Sonderfähigkeit des Mitarbeiters</div>
    <div class="note o3">Unten: <b>Feature oder Modul</b> mit Symbolen, <b>⚙ Entwicklungskosten</b> und <b>★ Punkten</b></div>
    <div class="use s4 h4"><span>①</span><b>Einstellen</b> → Mitarbeiter in deinem Team</div>
    <div class="use s5 h5"><span>②</span><b>Entwickeln</b> → Feature in deinem Repository</div>
    <div class="use s6 h6"><span>③</span><b>Bezahlen</b> → 1 Karte = 1 Geld<br><small>Geld = Handkarten</small></div>
  </div>
</div>""", [
        "Das Herzstück ist die Mehrzweckkarte. Oben ist ein Mitarbeiter, unten ein Feature oder ein Fachmodul.",
        "Oben siehst du die Einstellungskosten im Kreis, die Rolle und die Fähigkeiten des Mitarbeiters.",
        "Unten stehen die Symbole des Features, seine Entwicklungskosten und seine Punkte.",
        "Jede Karte nutzt du auf genau eine von drei Arten. Erstens: einstellen. Dann arbeitet sie als Mitarbeiter in deinem Team.",
        "Zweitens: entwickeln. Dann kommt sie als Feature in dein Repo.",
        "Drittens: bezahlen. Jede Handkarte ist ein Geld wert. Um etwas zu bezahlen, wirfst du entsprechend viele andere Karten ab.",
    ]))

    def icon_row(items):
        return "".join(f'<div class="itile"><div>{i}</div><span>{t}</span></div>' for i, t in items)
    S.append(("Symbole", f"""
<div class="col center gap">
  <div class="icrow s1"><div class="lab">Sparten</div>{icon_row([(P.chips('⚡'), 'Strom'), (P.chips('🔥'), 'Gas'), (P.chips('💧'), 'Wasser'), (P.chips('♨'), 'Fernwärme'), (P.chips('📡'), 'Telko')])}</div>
  <div class="icrow s2"><div class="lab">Technik</div>{icon_row([(P.chips('🗺'), 'GIS'), (P.chips('📊'), 'Fachanwendung'), (P.chips('🔌'), 'Schnittstellen'), (P.chips('📱'), 'Außendienst')])}</div>
  <div class="icrow s3"><div class="lab">Sonstiges</div>{icon_row([('🧬', 'Datenmodell'), ('🔧', 'Customizing'), ('🎫', 'Ticket'), ('★', 'Punkte')])}</div>
</div>""", [
        "Es gibt fünf Sparten: Strom, Gas, Wasser, Fernwärme und Telekommunikation. Auf den Karten stehen sie auf orangen Quadraten.",
        "Dazu vier Technikbereiche, auf blauen Kreisen: GIS, Fachanwendung, Schnittstellen und Außendienst.",
        "Außerdem: Datenmodelländerungen, Customizings, Tickets und natürlich Sterne.",
    ]))

    # Setup: at least 2 market contracts need only ⚡ and/or 💧 (Kleinkleckersdorf, Regionaler Stromversorger).
    market = "".join(card(CUST[i], 0.82, "h4" if i in (1, 6) else "") for i in (1, 2, 6, 7, 16))
    hand = "".join(card(c, 0.82, "hand") for c in MAIN[10:15])
    S.append(("Aufbau", f"""
<div class="setup">
  <div class="zone s4"><div class="zl">Markt (Personen + 2, davon mind. 2 nur ⚡/💧)</div><div class="row tight">{market}</div></div>
  <div class="zone s1"><div class="zl">BIS-Kern</div>{card(CORE_CARD, 0.82)}</div>
  <div class="zone s2"><div class="zl">Deine Rolle</div>{card(ROLE_CARDS[0], 0.82)}</div>
  <div class="zone s3"><div class="zl">5 Handkarten</div><div class="row tight">{hand}</div></div>
  <div class="zone s5"><div class="zl">3 Auszeichnungen</div><div class="row tight">{''.join(card(c, 0.82) for c in AWARD_CARDS[:3])}</div></div>
</div>""", [
        "Zum Aufbau legt ihr den BIS-Kern in die Mitte. Er liefert schon Strom, Wasser, GIS und Fachanwendung.",
        "Jede Person bekommt eine Rollenkarte, also ihre Abteilung. Zu zweit oder zu dritt zieht ihr zwei und behaltet eine. "
        "Zu viert gibt es eine Rolle, und zwei liegen zum Tauschen offen aus.",
        "Alle bekommen fünf Karten auf die Hand.",
        "In die Mitte kommen so viele Kundenverträge, wie Personen mitspielen, plus zwei. Das ist der Markt. "
        "Mindestens zwei davon dürfen nur Strom oder Wasser verlangen, damit ihr schon im ersten Quartal verkaufen könnt. "
        "Deckt so lange Kunden auf, bis das passt, und mischt den Rest zurück.",
        "Und drei Auszeichnungen zeigen, in welchen Kategorien es dieses Jahr Extrapunkte gibt.",
    ]))

    def repo(name, icons):
        return f'<div class="repo"><b>{name}</b>' + "".join(f'<span class="rchip">{P.chips(c)}</span>' for c in icons) + "</div>"
    S.append(("Deine Spielfläche", f"""
<div class="row gap">
  <div class="area o1 big">
    <div class="arow"><span class="lab">Team</span><span class="c role">Rollenkarte</span><span class="c">Mitarbeiter</span><span class="c">Mitarbeiter</span><span class="c ghost">… max. 5</span></div>
    <div class="arow"><span class="lab">Repository</span><span class="c feat">Feature</span><span class="c feat">Feature</span><span class="c feat side">ausstehend</span></div>
    <div class="arow"><span class="lab">Kunden</span><span class="c cust">Vertrag 🔧</span><span class="c cust">Vertrag</span></div>
  </div>
  <div class="col center gap o2">
    <div class="row gap">{repo('Kern', ['⚡', '💧', '🗺', '📊'])}{repo('Anna', ['📱', '🔥'])}{repo('Ben', ['🔌', '♨'])}{repo('Cem', ['📡'])}</div>
    <div class="arrow down">⬇</div>
    <div class="pill blue wide">BIS = Kern + alle veröffentlichten Features</div>
    <div class="note">Alle verkaufen alles. Die ★ eines Features bekommt, wer es entwickelt hat.</div>
  </div>
</div>""", [
        "Vor dir entstehen drei Reihen: dein Team, dein Repo und deine Kunden.",
        "Wichtig: BIS gehört allen. Der Kern und alle veröffentlichten Features in allen Repos bilden zusammen das Produkt. "
        "Alle dürfen alles verkaufen. Die Sterne eines Features bekommt aber, wer es entwickelt hat.",
    ]))

    S.append(("Ein Quartal", f"""
<div class="col center gap">
  <div class="row gap">
    <div class="phase s1 h1"><div>☕</div><b>Standup</b><span>Quartalskarte + Ereignis</span></div><div class="arrow">➜</div>
    <div class="phase s2 h2"><div>🏃</div><b>Sprint</b><span>reihum je 1 Aktion, bis alle 3 hatten (zu zweit 4)</span></div><div class="arrow">➜</div>
    <div class="phase s3 h3"><div>🚀</div><b>Review</b><span>Release, Migration, Einnahmen, Retro</span></div>
  </div>
  <div class="row gap s4">{card(MAIN[20], 0.9)}<div class="arrow">⟳</div>{card(MAIN[20], 0.9, 'exh')}
    <div class="note">Erschöpfen = quer drehen.<br>Bereit erst wieder in der Retro.</div></div>
</div>""", [
        "Jedes Quartal hat drei Phasen. Im Standup deckt ihr die Quartalskarte und ein Ereignis auf.",
        "Im Sprint macht ihr reihum je eine Aktion, bis alle drei Aktionen hatten. Zu zweit sind es vier.",
        "Im Review wird veröffentlicht, migriert und kassiert.",
        "Für die meisten Aktionen erschöpfst du einen Mitarbeiter: Du drehst ihn quer. Erst in der Retro wird er wieder bereit. "
        "Auch deine Rollenkarte zählt als Mitarbeiter.",
    ]))

    acts = [("👋", "Einstellen", "ins Team legen oder befördern"), ("⚙", "Entwickeln", "Standardentwickler baut Feature"),
            ("🤝", "Verkaufen", "Vertrag aus dem Markt nehmen"), ("⏱", "Stunden buchen", "1 Karte, abrechenbar 2"),
            ("🎫", "Tickets schließen", "1× pro Quartal ohne Aktion"), ("🧹", "Standardisieren", "−1 🔧 irgendwo, +1★"),
            ("✨", "Fähigkeit / Passen", "AKTION-Fähigkeit oder nichts")]
    tiles = "".join(f'<div class="tile h{i}"><div>{ic}</div><b>{n}</b><span>{t}</span></div>' for i, (ic, n, t) in enumerate(acts, 1))
    S.append(("Aktionen", f'<div class="tiles">{tiles}</div>', [
        "Die Aktionen. Einstellen: Du legst eine Karte ins Team und zahlst ihre Kosten. Höchstens fünf Mitarbeiter. "
        "Du kannst auch befördern: Ein teurerer Mitarbeiter derselben Art ersetzt einen aus deinem Team, "
        "und du zahlst nur die Differenz, mindestens eine Karte.",
        "Entwickeln: Ein Standardentwickler mit passender Fähigkeit baut das Feature. Du zahlst die Kosten, "
        "und die Karte liegt quer bis zum nächsten Release.",
        "Verkaufen: Du nimmst einen Vertrag aus dem Markt. Dazu gleich ein Beispiel.",
        "Stunden buchen: Du ziehst eine Karte. Setzt du dafür einen Projektentwickler oder Berater ein, sind es zwei, "
        "denn deren Stunden sind abrechenbar.",
        "Tickets schließen: Ein Supportler entfernt deine Tickets. Einmal pro Quartal geht das sogar, ohne eine Aktion auszugeben.",
        "Standardisieren: Ein Standardentwickler entfernt ein Customizing von irgendeinem Vertrag, gegen eine Karte. Das bringt einen Stern.",
        "Außerdem kannst du eine Sonderfähigkeit mit dem Wort Aktion nutzen, oder passen.",
    ]))

    S.append(("Verkaufen: ein Beispiel", f"""
<div class="row gap">
  {card(verband, 1.6)}
  <div class="col left gap tightcol">
    <div class="check s2">{P.chips('💧')} Sparte <b class="ok">✔ BIS-Kern</b></div>
    <div class="check s2">{P.chips('🗺📊')} Technik <b class="ok">✔ BIS-Kern</b></div>
    <div class="check s2">{P.chips('🗺')} zweites GIS <b class="no">✘ BIS hat nur eins</b></div>
    <div class="check s2">{P.chips('📱')} Außendienst <b class="no">✘ BIS hat keins</b></div>
    <div class="opt s3 h3"><b>Berater</b> deckt das zweite {P.chips('🗺')} ab → ohne 🔧<br><small>nur Symbole, die BIS schon hat · nie {P.chips('🔌')}</small></div>
    <div class="opt s4 h4"><b>Projektentwickler</b> deckt {P.chips('📱')} ab → <b>+1 🔧</b></div>
    <div class="opt s5 h5 gold">💰 3 Lizenzgebühr + 2 Projekterlös = <b>5 Karten</b> · dann jedes Quartal Wartung · am Ende ★</div>
  </div>
</div>""", [
        "Ein Beispiel: Der Wasser- und Abwasserverband will Wasser, zweimal GIS, Fachanwendung und Außendienst. "
        "Im Produkt steckt bisher nur der BIS-Kern.",
        "Jede Sparte muss im Produkt sein, und Wasser ist da. GIS und Fachanwendung liefert der Kern auch. "
        "Es fehlen aber ein zweites GIS und der Außendienst.",
        "Fehlende Technik können Mitarbeiter abdecken. Für das zweite GIS setzt du einen Berater ein. "
        "Er konfiguriert nur, was BIS schon hat, und Schnittstellen nie.",
        "Außendienst hat BIS noch gar nicht. Den muss ein Projektentwickler programmieren, und auf den Vertrag kommt ein Customizing. "
        "Das bringt sofort Projekterlös, aber bei jedem Release Ärger.",
        "Du ziehst drei Karten Lizenzgebühr plus zwei Karten Projekterlös, also fünf. Danach zahlt der Vertrag jedes Quartal Wartung "
        "und bringt am Ende seine Sterne. Weil hier ein Gremium entscheidet, ist dieser Kunde allerdings erst ein Quartal nach dem Aufdecken zu haben.",
    ]))

    rv = [("🚀", "Service Release", "Ausstehende Karten aufrichten · Doppeltes nur 1★"),
          ("🔧", "Migration", "Je 🔧: 1 Karte zahlen oder 1 🎫 nehmen"),
          ("🧬", "Datenmodell-Upgrade", "🧬 im Release: jedes 🔧 doppelt, alle mit Verträgen +1 🎫"),
          ("💰", "Einnahmen & Eskalation", "Wartung kassieren · ab 4 🎫: nächstes Quartal −1 Aktion"),
          ("🔄", "Retro", "Bereitmachen · Hand auf 7 · Markt auffüllen · wenigste ★ beginnt")]
    rows = "".join(f'<div class="rv s{i} h{i}"><span>{ic}</span><b>{n}</b><em>{t}</em></div>' for i, (ic, n, t) in enumerate(rv, 1))
    S.append(("Review", f'<div class="col left gap">{rows}</div>', [
        "Im Review passiert zuerst das Service Release. Alle quer liegenden Features werden aufgerichtet und sind ab jetzt Teil von BIS. "
        "Doppeltes lohnt sich nicht: Ein Fachmodul für eine Sparte, die es schon gibt, zählt am Ende nur einen Stern. "
        "Ebenso ein Feature, dessen Technik BIS schon zweimal hat.",
        "Dann kommt die Migration. Für jedes deiner Customizings zahlst du eine Karte oder nimmst ein Ticket.",
        "War eine Datenmodelländerung im Release, wird es teuer: Jedes Customizing kostet doppelt, "
        "und alle, die Verträge haben, nehmen ein Ticket.",
        "Danach zahlt jeder Vertrag seine Wartung. Wer vier oder mehr Tickets hat, eskaliert und hat im nächsten Quartal eine Aktion weniger.",
        "In der Retro macht ihr alle Mitarbeiter bereit, werft auf sieben Handkarten ab und füllt den Markt auf. "
        "Wer die wenigsten Sterne auf dem Tisch hat, beginnt das nächste Quartal.",
    ]))

    qc = "".join(card(c, 1.45, f"h{1 if i < 2 else 2}") for i, c in enumerate(QUARTER_CARDS))
    S.append(("Die vier Quartale", f'<div class="row gap">{qc}</div>', [
        "Jedes Quartal hat eine Sonderregel. Im ersten gibt es Budget: Alle ziehen zwei Karten. "
        "Im zweiten ist Messezeit: ein Vertrag mehr im Markt.",
        "Im dritten Quartal ist Sommerurlaub: Ein Mitarbeiter fällt aus. Das vierte ist die Jahresendrallye: "
        "mehr Projekterlös und mehr Verträge. Aber jedes neue Customizing bringt ein Ticket, und migriert wird nur noch mit Tickets.",
    ]))

    sc = [("Verträge (★)", "+", 1), ("Features & Module im Repository (★; doppelte 1★)", "+", 1), ("★-Marker", "+", 1),
          ("Auszeichnungen: Sieg 3★, Gleichstand 1★", "+", 2), ("Je 3 Handkarten", "+1", 2),
          ("Rollenbonus (Beratung)", "+", 2), ("Jedes 🎫", "−1", 3)]
    trs = "".join(f'<tr class="s{s}"><td>{a}</td><td>{b}</td></tr>' for a, b, s in sc)
    S.append(("Jahresabschluss", f"""
<div class="row gap"><table class="score">{trs}</table>
<div class="col center s3"><div class="pill gold">🏆 Mitarbeiter des Jahres</div><div class="note">Alle anderen: ☕ eine Tasse</div></div></div>""", [
        "Nach dem vierten Quartal ist Jahresabschluss. Du zählst die Sterne deiner Verträge und deines Repos, dazu deine Sternmarker.",
        "Jede gewonnene Auszeichnung bringt drei Sterne. Und für je drei Karten, die dir am Ende auf der Hand bleiben, "
        "gibt es einen Stern, als Ausgleich für unbezahlte Überstunden.",
        "Jedes Ticket kostet einen Stern. Wer die meisten Sterne hat, ist Mitarbeiter des Jahres. Alle anderen bekommen eine Tasse.",
    ]))

    rc = "".join(card(c, 1.08, f"h{i // 2 + 1}") for i, c in enumerate(ROLE_CARDS))
    S.append(("Die Rollen", f'<div class="row tight">{rc}</div>', [
        "Jetzt noch die Rollen. Jede Abteilung hat ihre eigene Stärke. Die Standardentwicklung entwickelt günstiger "
        "und sammelt Sterne. Die Projektentwicklung darf fehlende Sparten hinprogrammieren, für zwei Customizings, "
        "und kommt bei Datenmodell-Upgrades billiger weg.",
        "Der Vertrieb verkauft Fachmodule, die es noch gar nicht gibt, und bekommt beim Verkauf eine Karte extra. "
        "Die Beratung punktet mit sauberen Standardverträgen.",
        "Die Projektleitung macht Mitarbeiter wieder bereit und ignoriert Customizings bei der Migration. "
        "Und der Support kassiert mehr Wartung und schließt Tickets.",
    ]))

    # ---- expansion "Change Request"
    xc = {n: find(X_CUST, n) for n in ("Eiche &amp; Partner", "Kreuz &amp; Quer", "Kommunaler IT-Dienstleister", "Posemuckel")}
    xe = [find(X_EA, n) for n in ("Herbststurm", "Weihnachtsfeier", "Praktikant löscht", "Release-Held", "Schlanke Organisation")]
    xo = [find(X_OM, n) for n in ("Ticket-Disziplin", "Dicker Fisch", "Jahr der Cloud", "Zertifizierungsjahr")]
    S.append(("Erweiterung: Change Request", f"""
<div class="xstage">
  <div class="row gap o1"><img class="vcover mid" src="cover/cover_E{XP.EXP}_de.png" alt="">
    <div class="col left gap"><div class="use">Nur mit dem Grundspiel</div><div class="use">Keine neuen Regeln: alles steht auf den Karten</div>
      <div class="use">2–5 Personen · zu fünft bis etwa 60 Minuten</div></div></div>
  <div class="row tight o2">{''.join(card(c, 1.25) for c in X_ROLES)}</div>
  <div class="row tight o3">{''.join(card(c, 1.25) for c in xc.values())}</div>
  <div class="row tight o4">{''.join(card(c, 1.08) for c in xe)}</div>
  <div class="row tight o5">{''.join(card(c, 1.2) for c in xo)}</div>
</div>""", [
        "Und jetzt die Erweiterung Change Request. Sie bringt neue Kolleginnen und neue Kunden, aber keine neuen Regeln: "
        "Was eine Karte tut, steht auf der Karte. Mit Change Request könnt ihr auch zu fünft spielen.",
        "Vier neue Rollen: QS und Test, technische Projektleitung, Verwaltung und Produktmanagement. "
        "Mit der Erweiterung bekommen alle zwei Rollen und behalten eine, egal wie viele mitspielen.",
        "Zehn neue Kunden. Darunter Ingenieurbüros, die gar keine Sparte brauchen und deshalb früh verkaufbar sind, "
        "und IT-Dienstleister, die bei jedem Service Release ein Ticket bringen.",
        "Dazu neue Ereignisse und Auszeichnungen, vom Herbststurm bis zur Weihnachtsfeier. "
        "Ihr mischt sie einfach in die Stapel des Grundspiels.",
        "Wer mag, nimmt noch zwei Zusatzpakete dazu: geheime Zielvereinbarungen, die bei Spielende Sterne bringen, "
        "und Jahresmottos, die eine ganze Partie verändern.",
    ]))

    S.append(("", f"""
<div class="title"><div class="covers"><img class="vcover sm" src="cover/cover_v{B.VERSION}_de.png" alt="">
  <img class="vcover sm" src="cover/cover_E{XP.EXP}_de.png" alt=""></div>
<div class="ttext"><h1>Raus damit!</h1><p>Mischt die Karten, verteilt die Rollen — und los.</p>
<p class="small">Alle Details: Spielregeln v{B.VERSION} und Change Request E{XP.EXP}</p></div></div>""",
              ["Das war's. Mischt die Karten, verteilt die Rollen, und dann: Raus damit!"]))
    return S


CSS = P.CSS.replace("@page { size: A4; margin: 0; }", "") + XP.EXTRA_CSS + """
html, body { margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #eef2f8; }
.frame { width: 1920px; height: 1080px; display: flex; flex-direction: column; font-size: 34px; }
header { height: 100px; background: #1f3864; color: #fff; display: flex; align-items: center; padding: 0 60px; gap: 40px; }
header .logo { font-weight: 800; font-size: 30px; color: #f2d98c; }
header h1 { font-size: 46px; margin: 0; flex: 1; }
header .num { font-size: 24px; opacity: .7; }
main { flex: 1; display: flex; align-items: center; justify-content: center; padding: 20px 60px; }
.cap { height: 150px; background: rgba(20, 28, 45, .93); color: #fff; font-size: 33px; line-height: 1.3;
       display: flex; align-items: center; justify-content: center; text-align: center; padding: 0 120px; }
.cw { position: relative; display: inline-block; flex: none; }
.cw .card { border: none; box-shadow: 0 1mm 3mm rgba(0,0,0,.25); border-radius: 3mm; }
.row { display: flex; align-items: center; justify-content: center; }
.row.gap { gap: 50px; } .row.tight { gap: 16px; }
.col { display: flex; flex-direction: column; } .col.center { align-items: center; } .col.left { align-items: flex-start; }
.col.gap { gap: 28px; }
.big { gap: 28px; font-size: 44px; }
.pill { background: #fff; border: 3px solid #1f3864; border-radius: 60px; padding: 14px 34px; font-weight: 700; }
.pill.blue { background: #1f3864; color: #fff; } .pill.gold { background: #f2d98c; border-color: #b08a1e; }
.pill.red { background: #f8d7d7; border-color: #a33b3b; } .pill.wide { font-size: 40px; }
.arrow { color: #6b7a99; font-weight: 700; font-size: 40px; } .arrow.down { font-size: 60px; }
.q { width: 110px; height: 110px; border-radius: 20px; background: #2c3e50; color: #fff; display: flex;
     align-items: center; justify-content: center; font-weight: 800; }
.title { display: flex; align-items: center; gap: 90px; }
.ttext h1 { font-size: 140px; margin: 0; color: #1f3864; } .ttext p { font-size: 48px; margin: 10px 0; }
.ttext p.small { font-size: 30px; color: #555; } .ttext.center { text-align: center; }
.fan { position: relative; width: 640px; height: 620px; }
.fan .cw { position: absolute; top: 40px; } .fan .r1 { left: 0; transform: rotate(-10deg); }
.fan .r2 { left: 90px; top: 10px; z-index: 2; } .fan .r3 { left: 180px; transform: rotate(10deg); z-index: 3; }
.ov { position: absolute; left: 1.3mm; width: 60.4mm; border: 1.1mm solid #e8760a; border-radius: 2.5mm;
      background: rgba(232,118,10,.08); }
.note { font-size: 36px; color: #333; max-width: 900px; line-height: 1.35; }
.use, .opt, .check { background: #fff; border-radius: 18px; padding: 22px 30px; font-size: 38px; box-shadow: 0 4px 12px rgba(0,0,0,.08);
       border: 4px solid transparent; }
.use span { font-size: 44px; margin-right: 18px; color: #1f3864; }
.opt { font-size: 34px; max-width: 980px; } .opt.gold { background: #fbf1d3; }
.check { font-size: 36px; padding: 14px 26px; } .check span { font-size: 40px; margin-right: 10px; }
.ok { color: #2c8a5a; } .no { color: #a33b3b; }
.icrow { display: flex; align-items: center; gap: 30px; }
.icrow .lab, .zl { font-weight: 800; color: #1f3864; }
.icrow .lab { width: 230px; text-align: right; font-size: 36px; }
.itile { width: 210px; height: 170px; background: #fff; border-radius: 20px; display: flex; flex-direction: column;
      align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(0,0,0,.08); }
.itile div { font-size: 80px; line-height: 1; } .itile span { font-size: 26px; margin-top: 10px; }
.vcover { border-radius: 24px; box-shadow: 0 10px 30px rgba(0,0,0,.3); display: block; }
.vcover.big { width: 720px; height: 720px; } .vcover.mid { width: 620px; height: 620px; } .vcover.sm { width: 400px; height: 400px; }
.covers { display: flex; gap: 30px; }
.itile .chip { font-size: 70px; }
.rchip { font-size: 40px; }
.tightcol { gap: 14px !important; }
.tightcol .check { font-size: 30px; padding: 10px 22px; } .tightcol .opt { font-size: 30px; padding: 14px 24px; }
.check .chip, .opt .chip { font-size: 34px; }
.setup { display: grid; grid-template-columns: auto auto auto; grid-template-rows: auto auto; gap: 18px 40px;
         grid-template-areas: "core market market" "role hand awards"; }
.setup .zone:nth-child(1) { grid-area: market; } .setup .zone:nth-child(2) { grid-area: core; }
.setup .zone:nth-child(3) { grid-area: role; } .setup .zone:nth-child(4) { grid-area: hand; }
.setup .zone:nth-child(5) { grid-area: awards; }
.zl { font-size: 26px; margin-bottom: 6px; }
.hand + .hand { margin-left: -120px; }
.awards .cw + .cw { margin-left: -100px; }
.area { background: #fff; border-radius: 20px; padding: 30px; box-shadow: 0 4px 12px rgba(0,0,0,.08); }
.arow { display: flex; align-items: center; gap: 16px; margin: 18px 0; }
.arow .lab { width: 220px; font-weight: 800; color: #1f3864; font-size: 32px; }
.arow .c { border: 3px solid #888; border-radius: 12px; padding: 18px 22px; font-size: 26px; background: #fff; min-width: 170px; text-align: center; }
.arow .role { border-color: #2f6fb5; color: #2f6fb5; font-weight: 700; } .arow .feat { background: #f3f5f8; }
.arow .side { transform: rotate(-8deg); background: #eaf4ec; } .arow .cust { background: #eef6f1; border-color: #3a8f6b; }
.arow .ghost { border-style: dashed; color: #888; }
.repo { background: #fff; border-radius: 16px; padding: 16px 20px; display: flex; flex-direction: column; align-items: center;
        gap: 6px; font-size: 26px; min-width: 150px; box-shadow: 0 4px 12px rgba(0,0,0,.08); }
.chip { font-size: 40px; }
.phase { width: 420px; height: 330px; background: #fff; border-radius: 24px; display: flex; flex-direction: column;
         align-items: center; justify-content: center; text-align: center; padding: 20px; border: 5px solid transparent;
         box-shadow: 0 4px 12px rgba(0,0,0,.08); }
.phase div { font-size: 90px; } .phase b { font-size: 48px; color: #1f3864; } .phase span { font-size: 28px; color: #444; margin-top: 10px; }
.exh { transform: rotate(90deg); margin: 0 60px; }
.tiles { display: grid; grid-template-columns: repeat(4, 390px); gap: 30px; justify-content: center; }
.tile { height: 300px; background: #fff; border-radius: 22px; display: flex; flex-direction: column; align-items: center;
        justify-content: center; text-align: center; padding: 18px; border: 5px solid transparent; box-shadow: 0 4px 12px rgba(0,0,0,.08); }
.tile div { font-size: 80px; } .tile b { font-size: 40px; color: #1f3864; } .tile span { font-size: 27px; color: #444; margin-top: 8px; }
.rv { display: flex; align-items: center; gap: 26px; background: #fff; border-radius: 18px; padding: 16px 30px; width: 1500px;
      border: 4px solid transparent; box-shadow: 0 4px 12px rgba(0,0,0,.08); }
.rv span { font-size: 56px; } .rv b { width: 460px; font-size: 38px; color: #1f3864; } .rv em { font-style: normal; font-size: 32px; color: #333; }
table.score { border-collapse: collapse; font-size: 38px; background: #fff; box-shadow: 0 4px 12px rgba(0,0,0,.08); }
table.score td { padding: 16px 34px; border-bottom: 2px solid #dde3ee; } table.score td:last-child { font-weight: 800; text-align: right; }
.hl { border-color: #e8760a !important; box-shadow: 0 0 0 6px rgba(232,118,10,.25), 0 6px 18px rgba(0,0,0,.15) !important; }
.cw.hl { border-radius: 4mm; outline: 1.2mm solid #e8760a; outline-offset: 1mm; }
.dim { opacity: .35; }
"""


def frame_html(title, body, caption, step, n_steps, idx, n_scenes, max_cls=8):
    rules = []
    for n in range(1, max_cls + 1):
        if n > step:
            rules.append(f".s{n} {{ visibility: hidden; }}")
        if n != step:
            rules.append(f".o{n} {{ display: none; }}")
    # highlight: add class via CSS (outline/border) to .h<step>; dim other highlightables if any exist
    hl = (f".h{step} {{ border-color: #e8760a !important; box-shadow: 0 0 0 6px rgba(232,118,10,.25), 0 6px 18px rgba(0,0,0,.15) !important; }}"
          f".cw.h{step} {{ outline: 1.2mm solid #e8760a; outline-offset: 1mm; border-radius: 3mm; }}")
    if f"h{step}" in body:
        dims = ",".join(f".h{n}" for n in range(1, max_cls + 1) if n != step)
        hl += f"{dims} {{ opacity: .45; }}"
    head = (f'<header><span class="logo">Raus damit!</span><h1>{title}</h1><span class="num">{idx}/{n_scenes}</span></header>'
            if title else '<header><span class="logo"></span><h1></h1></header>')
    doc = (f"<!doctype html><html lang='de'><head><meta charset='utf-8'><base href='{HERE.as_uri()}/'>"
           f"<style>{CSS}{''.join(rules)}{hl}</style></head>"
           f"<body><div class='frame'>{head}<main>{body}</main><div class='cap'>{caption}</div></div></body></html>")
    return IC.apply(doc)


def tts(items):
    """items: list of (wav_path, ssml_fragment). Azure TTS; unchanged lines are reused from the cache
    (cache key = voice + rate + SSML), so a rebuild only sends changed sentences."""
    import hashlib
    import shutil
    for wav, frag in items:
        key = hashlib.sha1(f"{VOICE}|{RATE}|{frag}".encode()).hexdigest()[:16]
        cached = WORK / f"az_{key}.wav"
        if not cached.exists():
            synth(frag, cached)
        shutil.copyfile(cached, wav)


def wav_len(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    WORK.mkdir(exist_ok=True)
    S = scenes()
    steps = []  # (scene idx, step no, n_steps, title, body, text)
    for si, (title, body, lines) in enumerate(S):
        for k, text in enumerate(lines, 1):
            steps.append((si, k, len(lines), title, body, text))

    # 1) frames
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="msedge")
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        for n, (si, k, nk, title, body, text) in enumerate(steps):
            # loaded from a file (not set_content) so the file:// card art, icons and covers may load
            fh = WORK / "frame.html"
            fh.write_text(frame_html(title, body, text, k, nk, si, len(S) - 1), encoding="utf-8")
            pg.goto(fh.as_uri(), wait_until="load")
            pg.screenshot(path=str(WORK / f"f{n:03d}.png"))
        br.close()
    print(f"{len(steps)} frames")
    if "--frames" in __import__("sys").argv:
        return

    # 2) narration
    tts([(WORK / f"a{n:03d}.wav", say(st[5])) for n, st in enumerate(steps)])

    # 3) segments: still frame + narration + pause; fade in/out at scene borders
    seglist, srt, t = [], [], 0.0
    for n, (si, k, nk, *_rest) in enumerate(steps):
        text = steps[n][5]
        lead = 0.5 if k == 1 else 0.2
        tail = 0.9 if k == nk else 0.5
        alen = wav_len(WORK / f"a{n:03d}.wav")
        dur = lead + alen + tail
        vf = ["format=yuv420p"]
        if k == 1:
            vf.insert(0, "fade=t=in:st=0:d=0.35")
        if k == nk:
            vf.insert(0, f"fade=t=out:st={dur - 0.35:.3f}:d=0.35")
        seg = WORK / f"s{n:03d}.mp4"
        subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", str(WORK / f"f{n:03d}.png"),
                        "-i", str(WORK / f"a{n:03d}.wav"),
                        "-filter_complex", f"[1:a]adelay={int(lead * 1000)},apad,aformat=sample_rates=44100:channel_layouts=stereo[a]",
                        "-map", "0:v", "-map", "[a]", "-vf", ",".join(vf), "-t", f"{dur:.3f}",
                        "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage", "-crf", "20", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "128k", str(seg)], check=True)
        seglist.append(seg)
        srt.append(f"{n + 1}\n{srt_time(t + lead)} --> {srt_time(t + lead + alen)}\n{text}\n")
        t += dur

    lst = WORK / "segments.txt"
    lst.write_text("".join(f"file '{s.as_posix()}'\n" for s in seglist), encoding="utf-8")
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", "-movflags", "+faststart", str(OUT)], check=True)
    OUT.with_suffix(".srt").write_text("\n".join(srt), encoding="utf-8")
    (VIDEO / f"{OUT.stem}_skript.md").write_text(
        f"# Raus damit! — Sprechertext Regelvideo v{B.VERSION}\n\n" + "\n".join(
            (f"\n## {S[si][0] or ('Titel' if si == 0 else 'Abspann')}\n\n" if k == 1 else "") + f"- {text}"
            for si, k, nk, title, body, text in steps) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: {t / 60:.1f} min, {len(steps)} steps")


if __name__ == "__main__":
    main()
