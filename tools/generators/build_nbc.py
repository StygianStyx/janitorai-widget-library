#!/usr/bin/env python3
"""Nightmare Before Christmas style card widgets (gothic-holiday look: candy-cane bars, peppermint discs, bulb lights,
wrapped presents). Janitor card-safe inline CSS only. Example images are the library's approved Janitor URLs and
example audio is public-domain / CC classical (tools/generators/tracks.py). CC0."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_widgets import SUM, stage, layer, base
# Live approved Nightmare Before Christmas fan-art (Sally / Jack helper sprites, open + blink), all HTTP 200 image/webp
NBC_BASE = "https://ella.janitorai.com/media-approved/"
SALLY, JACK, SALLY_BLINK, JACK_BLINK = (NBC_BASE + h + ".webp" for h in ("t9dJQPZa1Z50e1n53NRqM", "lLvOTD1XIBsy37oOTyO_R", "PCbYO1WLWEGz_TIBUe7Xm", "q6oxaP5L7HEKiBhZRsQIP"))
from build_v2_widgets import tiles
from tracks import url as turl, tr
ROOT = Path(__file__).resolve().parents[2]
F = "Georgia,'Times New Roman',serif"
OR, PU, GR, RD, YL, CY, BK, PA = "#ff8a1f", "#9b5de5", "#2dff8a", "#ff3347", "#ffd54a", "#6fe3ff", "#0b0716", "#f6ead6"
PAPERS = [
    'linear-gradient(90deg,transparent 42%,#ffd54a 42%,#ffd54a 58%,transparent 58%),radial-gradient(circle,#fff 0 2px,transparent 2.6px) 0 0/14px 14px,#d4102a',
    'linear-gradient(90deg,transparent 42%,#ff3347 42%,#ff3347 58%,transparent 58%),repeating-linear-gradient(0deg,#ffffff3d 0 6px,transparent 6px 14px),#1b9e4b',
    'linear-gradient(90deg,transparent 42%,#9b5de5 42%,#9b5de5 58%,transparent 58%),radial-gradient(circle,#1a0a24 0 2.8px,transparent 3.3px) 0 0/16px 16px,#ff7a00',
    'linear-gradient(90deg,transparent 42%,#ff8a1f 42%,#ff8a1f 58%,transparent 58%),repeating-linear-gradient(45deg,#ffd54a59 0 3px,transparent 3px 12px),#6a2fb5',
    'linear-gradient(90deg,transparent 42%,#2dd36f 42%,#2dd36f 58%,transparent 58%),repeating-linear-gradient(135deg,#e0102a 0 5px,#ffffff 5px 12px)',
    'linear-gradient(90deg,transparent 42%,#6fe3ff 42%,#6fe3ff 58%,transparent 58%),radial-gradient(circle,#fff 0 2px,transparent 2.6px) 0 0/14px 14px,#3a1060',
]
GLOWS = [RD, GR, OR, PU, YL, CY]
def aud(n):
    return (f'<!-- AUDIO: public-domain / CC example ({tr(n)["title"]}, {tr(n)["composer"]}). Swap src for your own mp3 -->'
            f'<audio controls preload="none" src="{turl(n)}" style="display:block;width:100%;margin-top:2cqw;pointer-events:auto;"></audio>')
def spin(sz, dur=5, rev=False, unit="px"):
    return (f'<span style="display:inline-block;width:{sz}{unit};height:{sz}{unit};border-radius:50%;vertical-align:middle;background:radial-gradient(circle,#fff 0 9%,transparent 10%),repeating-linear-gradient(45deg,#e0102a 0 4px,#ffffff 4px 8px);'
            f'box-shadow:0 0 0 2px #fff,0 0 10px #ff3347;animation:loading {dur}s linear infinite;{"animation-direction:reverse;" if rev else ""}"></span>')
def bulb(c, t): return f'<span style="display:inline-block;width:16px;height:13px;margin:0 3px;vertical-align:middle;border-radius:50% 50% 5px 5px/70% 70% 7px 7px;background:radial-gradient(circle at 30% 28%,#ffffffcc 0 2px,transparent 3px),{c};box-shadow:0 0 7px {c};animation:dot {t}s ease-in-out infinite;"></span>'
def bulbs(n=9): return "".join(bulb([RD, GR, YL, OR, CY, PU][i % 6], 1.6 + (i % 5) * .35) for i in range(n))
def cane(label, color=OR):
    bar = '<span style="display:block;flex:1 1 0;min-width:12px;height:9px;border-radius:5px;background:repeating-linear-gradient(135deg,#e0102a 0 7px,#ffffff 7px 14px);box-shadow:0 0 8px #ff334799;"></span>'
    return (f'<div style="display:flex;align-items:center;gap:8px;margin:18px 0 12px;">{bar}<span style="display:block;padding:5px 14px;border:2px solid {color};border-radius:999px;background:#000;color:#fff;font-family:{F};font-weight:700;font-size:.8rem;letter-spacing:.16em;text-transform:uppercase;text-shadow:0 0 6px {color};box-shadow:0 0 12px {color}88;">{label}</span>{bar}</div>')
def eq(n=16):
    hs = [20, 13, 6, 15, 8, 17, 10, 19, 12, 5, 14, 7, 16, 9, 18, 11]
    return "".join(f'<span style="display:inline-block;width:1.2cqw;height:{h * .25:.2f}cqw;margin:0 .4cqw;border-radius:.4cqw;vertical-align:bottom;background:{[RD, GR, YL, OR, CY][i % 5]};box-shadow:0 0 1.4cqw {[RD, GR, YL, OR, CY][i % 5]};animation:dot {0.7 + i * 0.11:.2f}s ease-in-out infinite;"></span>' for i, h in enumerate(hs[:n]))
def page(title, sub, inner, tip=""):
    t = f'<p style="text-align:center;margin:10px 14px 0;font-size:.72rem;color:#b9a9c4;font-style:italic;">{tip}</p>' if tip else ""
    return (f'<div style="background:{BK};color:{PA};font-family:{F};padding:14px 8px 22px;border-radius:14px;">'
            f'<div style="text-align:center;margin:0 0 8px;">{spin(22)}{bulb(RD, 2.0)}&#127875;{bulb(GR, 2.3)}{spin(28, 6, True)}{bulb(YL, 2.6)}&#127876;{bulb(OR, 2.9)}{spin(22)}</div>'
            f'<div style="text-align:center;font-size:.62rem;letter-spacing:.3em;color:{OR};text-transform:uppercase;">{sub}</div>'
            f'<div style="text-align:center;font-size:1.6rem;color:#fff;text-shadow:0 0 8px {PU},0 0 18px {OR}88;margin:2px 0 6px;">{title}</div>{inner}{t}</div>')
def vinyl(sz, label_src=None, spinning=False):
    lab = f'<img src="{label_src}" alt="" style="display:block;width:100%;height:100%;">' if label_src else ""
    an = "animation:loading 4s linear infinite;" if spinning else ""
    return (f'<span style="display:block;width:{sz}cqw;height:{sz}cqw;margin:0 auto;border-radius:50%;background:radial-gradient(circle,transparent 0 30%,#111 31%,#222 45%,#0a0a0a 46%,#1d1d1d 60%,#050505 61%,#191919 75%,#000 100%);box-shadow:0 0 0 .4cqw #fff3,0 1cqw 3cqw #000;display:flex;align-items:center;justify-content:center;{an}">'
            f'<span style="display:block;width:{sz * .36:.2f}cqw;height:{sz * .36:.2f}cqw;border-radius:50%;overflow:hidden;background:radial-gradient(circle,#fff 0 9%,transparent 10%),repeating-linear-gradient(45deg,#e0102a 0 1cqw,#ffffff 1cqw 2cqw);">{lab}</span></span>')
SONGS = [2, 4, 8, 3, 11, 9]

def jukebox():
    items = []
    for i, n in enumerate(SONGS):
        k = tr(n); g = GLOWS[i]
        fc = (f'<div style="height:100%;box-sizing:border-box;padding:1.6cqw;border-radius:2cqw;background:#120a1e;border:.4cqw solid {g};box-shadow:inset 0 0 3cqw {g}44;text-align:center;">'
              f'{vinyl(16)}<b style="display:block;margin-top:1.4cqw;font-size:2.6cqw;color:#fff;">{k["short"]}</b><span style="font-size:2.1cqw;color:{g};letter-spacing:.08em;text-transform:uppercase;">{k["composer"]}</span></div>')
        body = (f'<div style="padding:4cqw;border-radius:3cqw;background:linear-gradient(180deg,#2a1438,#0b0716);border:.5cqw solid {OR};box-shadow:0 0 5cqw {OR}55;text-align:center;">'
                f'<div style="font-size:2.4cqw;letter-spacing:.3em;color:{YL};">ON THE TURNTABLE &#183; SLOT {i + 1}</div>'
                f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 12cqw;align-items:center;margin:3cqw 0;"><div>{vinyl(40, [SALLY, JACK][i % 2], True)}</div>'
                f'<span style="display:block;width:2cqw;height:26cqw;margin:0 auto;border-radius:1cqw;background:linear-gradient(180deg,#ddd,#888);box-shadow:0 0 2cqw #000;"></span></div>'
                f'<div style="font-size:4.6cqw;color:#fff;font-style:italic;text-shadow:0 0 2cqw {g};">{k["title"]}</div><div style="font-size:2.6cqw;color:#b9a9c4;">{k["composer"]} &#183; {k["perf"]}</div>'
                f'<div style="margin-top:2cqw;">{eq()}</div>{aud(n)}</div>')
        items.append((fc, body))
    cab = (f'<div style="max-width:520px;margin:0 auto;padding:16px 12px 14px;border-radius:140px 140px 18px 18px;background:linear-gradient(180deg,#3a1060,#120a1e 40%,#000);border:3px solid {OR};box-shadow:0 0 0 4px #000,0 0 0 6px {PU},0 0 30px {OR}55;">'
           f'<div style="text-align:center;">{bulbs(11)}</div><div style="text-align:center;font-size:1.1rem;color:#fff;letter-spacing:.2em;text-shadow:0 0 8px {GR};margin:6px 0;">PUMPKIN PATCH JUKEBOX</div>'
           f'<div style="text-align:center;margin-bottom:10px;">{bulbs(11)}</div>{tiles("nbc-juke", items, 3, 30)}<div style="text-align:center;margin-top:6px;">{bulbs(11)}</div></div>')
    return page("Animated Jukebox", "Halloween Town &#183; Christmas Town", cab, "Records stay in their slots. Tap one to drop it on the turntable below and press play.")

def record_player():
    items = []
    for i, n in enumerate(SONGS[:4]):
        k = tr(n); paper = PAPERS[i]; g = GLOWS[i]
        fc = (f'<div style="height:100%;box-sizing:border-box;padding:1cqw;text-align:center;"><span style="display:block;height:60%;border:.4cqw solid #fff;border-radius:1.4cqw;background:{paper};box-shadow:0 0 0 .4cqw {g},0 0 3cqw {g};"></span>'
              f'<b style="display:block;margin-top:1.4cqw;font-size:2.5cqw;color:#fff;">{k["short"]}</b><span style="font-size:2cqw;color:{g};">{k["composer"]}</span></div>')
        body = (f'<div style="padding:4cqw;border-radius:3cqw;background:#1a0f08;background:repeating-linear-gradient(90deg,#3b2414 0 1cqw,#2d1b0f 1cqw 2cqw);border:.6cqw solid #6b4c36;box-shadow:inset 0 0 4cqw #000,0 2cqw 5cqw #000;">'
                f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 20cqw;gap:3cqw;align-items:center;"><div style="padding:2cqw;border-radius:50%;background:#000;">{vinyl(48, [JACK, SALLY][i % 2], True)}</div>'
                f'<div style="text-align:center;"><span style="display:block;width:6cqw;height:6cqw;margin:0 auto;border-radius:50%;background:radial-gradient(circle,#eee,#777);"></span><span style="display:block;width:1.6cqw;height:22cqw;margin:0 auto;background:linear-gradient(180deg,#ccc,#666);"></span>'
                f'<span style="display:block;margin-top:2cqw;font-size:2.2cqw;color:{YL};letter-spacing:.2em;">33&#8531; RPM</span></div></div>'
                f'<div style="text-align:center;margin-top:3cqw;font-size:4.4cqw;color:#fff;font-style:italic;">{k["title"]}</div><div style="text-align:center;font-size:2.5cqw;color:#d8c6a8;">{k["perf"]}</div>{aud(n)}</div>')
        items.append((fc, body))
    return page("Gothic Record Player", "Unwrap a record &#183; it spins", f'<div style="max-width:520px;margin:0 auto;">{cane("Choose a record")}{tiles("nbc-rp", items, 4, 26)}</div>')

def example_players():
    # A: candy-cane bar players
    a = "".join(f'<details name="nbc-bar" style="margin:6px 0;"><summary style="{SUM}"><div style="display:flex;align-items:center;gap:10px;padding:8px 12px;border-radius:999px;background:#000;border:2px solid {GLOWS[i]};box-shadow:0 0 10px {GLOWS[i]}66;">'
                f'{spin(26, 5 + i)}<span style="flex:1;min-width:0;"><b style="color:#fff;">{tr(n)["short"]}</b> <span style="font-size:.72rem;color:#b9a9c4;">{tr(n)["composer"]}</span></span><span style="color:{GLOWS[i]};">&#9654;</span></div></summary>'
                f'<div style="pointer-events:auto;padding:6px 12px;container-type:inline-size;">{aud(n)}</div></details>' for i, n in enumerate(SONGS[:3]))
    # B: gift-tag minis
    b = "".join(f'<details name="nbc-tag" style="flex:1 1 30%;min-width:140px;margin:5px;"><summary style="{SUM}"><div style="padding:8px;background:#fff7e6;color:#2a1030;border:2px solid #2a1030;border-radius:4px 16px 4px 16px;text-align:center;box-shadow:0 4px 8px #000a;">'
                f'<div style="font-size:1rem;">&#127925;</div><b style="font-size:.8rem;">{tr(n)["short"]}</b><div style="font-size:.6rem;letter-spacing:.08em;color:#a8102a;text-transform:uppercase;">To: you &#183; From: {tr(n)["composer"]}</div></div></summary>'
                f'<div style="pointer-events:auto;margin-top:6px;padding:8px;border-radius:10px;background:#150d24;border:1px solid {OR};container-type:inline-size;">{aud(n)}</div></details>' for n in SONGS[3:6])
    # C: peppermint now-playing card
    c = (f'<div style="container-type:inline-size;max-width:440px;margin:0 auto;"><div style="display:grid;grid-template-columns:28cqw minmax(0,1fr);gap:4cqw;align-items:center;padding:4cqw;border-radius:4cqw;background:linear-gradient(160deg,#150d24,#000);border:2px solid {GR};box-shadow:0 0 18px {GR}88;">'
         f'<div>{spin(28, 4, False, "cqw")}</div><div><div style="font-size:2.4cqw;letter-spacing:.3em;color:{YL};">NOW PLAYING</div><div style="font-size:5cqw;color:#fff;font-style:italic;">{tr(10)["short"]}</div>'
         f'<div style="font-size:2.6cqw;color:#b9a9c4;">{tr(10)["composer"]} &#183; {tr(10)["perf"]}</div><div style="margin-top:2cqw;">{eq(12)}</div></div></div><div style="pointer-events:auto;">{aud(10)}</div></div>')
    inner = (f'<div style="max-width:520px;margin:0 auto;">{cane("Candy-cane bars", RD)}{a}{cane("Gift-tag minis", GR)}<div style="display:flex;flex-wrap:wrap;margin:0 -5px;">{b}</div>{cane("Peppermint now playing", YL)}{c}</div>')
    return page("Example Players", "Three compact styles &#183; no plain dropdowns", inner)

def presents():
    GH = "https://github.com/StygianStyx/janitorai-widget-library/tree/main/"
    P = [("Profile Template", "a whole profile page", SALLY, "profiles/nightmare-before-christmas", "Unwrap the Profile"),
         ("Card Widgets", "jukebox, record player, doors", JACK, "cards/nightmare-before-christmas", "Unwrap the Widgets"),
         ("Helper Bubble", "a blinking corner friend", SALLY_BLINK, "widgets/11-helper-bubble-card", "Unwrap the Helper")]
    items = []
    for i, (t, s, img, path, btn) in enumerate(P):
        g = GLOWS[i]
        fc = (f'<div style="height:100%;box-sizing:border-box;padding:1cqw 2cqw;text-align:center;"><div style="font-size:6cqw;line-height:1;">&#127872;</div>'
              f'<span style="display:block;height:24cqw;border:.5cqw solid #fff;border-radius:1.4cqw;background:{PAPERS[i]};box-shadow:0 0 0 .5cqw {g},0 0 4cqw {g};"></span>'
              f'<b style="display:block;margin-top:1.6cqw;font-size:3cqw;color:#fff;">{t}</b><span style="font-size:2.3cqw;color:#b9a9c4;">{s}</span></div>')
        body = (f'<div style="padding:4cqw;border-radius:3cqw;background:{PAPERS[i]};box-shadow:0 0 0 .5cqw #fff,0 0 5cqw {g};"><div style="padding:4cqw;border-radius:2cqw;background:{BK};border:.4cqw solid #fff;text-align:center;">'
                f'<img src="{img}" alt="Nightmare Before Christmas fan art" style="display:block;width:auto;max-width:60%;height:auto;max-height:60cqw;margin:0 auto 3cqw;border-radius:2cqw;">'
                f'<div style="font-size:5cqw;color:#fff;">{t}</div><p style="margin:2cqw 0;font-size:3.2cqw;color:{PA};">Free to copy and make your own. No credit needed.</p>'
                f'<a href="{GH}{path}" target="_blank" rel="noopener noreferrer" style="display:block;margin:3cqw auto 0;padding:3cqw;border-radius:999px;background:linear-gradient(90deg,{RD},{OR});color:#fff;font-weight:700;text-decoration:none;border:.4cqw solid #fff;pointer-events:auto;">{btn} &#8594;</a></div></div>')
        items.append((fc, body))
    return page("Present Buttons", "Tap a present to unwrap it", f'<div style="max-width:520px;margin:0 auto;">{tiles("nbc-gift", items, 3, 46)}</div>')

def carol_ribbons():
    R = [("&#127877;", "Sandy Claws", "Carol &#183; Verse I", "Hang the stockings, light the lanterns, and let the snow fall on the pumpkin patch. Every ghoul in town shall have a gift, and every gift shall have a scare.", 11, RD),
         ("&#9924;", "The Coffin Sleigh", "Carol &#183; Verse II", "Follow the little red light: it burns without a flame, and it knows the way over the rooftops and home before the dawn.", 8, GR),
         ("&#127876;", "The Stitches", "Carol &#183; Verse III", "Every stitch holds a wish, and every seam holds the snow.", 4, PU)]
    items = [(f'<div style="height:100%;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:2cqw;background:repeating-linear-gradient(135deg,{c} 0 2cqw,{c}bb 2cqw 4cqw);border:.4cqw solid #fff;box-shadow:0 0 3cqw {c};text-align:center;">'
              f'<span style="font-size:7cqw;">{e}</span><b style="font-size:3cqw;color:#fff;text-shadow:0 0 1cqw #000;">{t}</b><span style="font-size:2.2cqw;color:#fff;">{s}</span></div>',
              f'<div style="padding:4cqw;border-radius:3cqw;background:#120a1e;border:.4cqw solid {c};box-shadow:0 0 4cqw {c}66;"><p style="margin:0;font-size:3.6cqw;font-style:italic;color:#fff;">&#8220;{q}&#8221;</p>'
              f'<div style="margin-top:2cqw;font-size:2.6cqw;color:{YL};">&#8212; The Halloween Town Carol</div>{aud(n)}</div>') for e, t, s, q, n, c in R]
    return page("Carol Ribbons", "Tap a ribbon &#183; a verse and a song", f'<div style="max-width:520px;margin:0 auto;">{cane("Carol Ribbons", RD)}{tiles("nbc-carol", items, 3, 24)}</div>')

def advent_doors():
    D = [("1", "Town Records", "Sleighs that crashed, presents that bit, snow that stayed all winter. Put your bio or worldbuilding here.", OR),
         ("6", "Caroling Guidelines", "Fork and edit freely. Credit is nice but never required. No spam. Banter is welcome.", GR),
         ("13", "The Naughty List", "Harassment, spam, bad-faith arguing. Put your blocklist or rules here.", RD),
         ("24", "Christmas Eve", "Your newest bot, a holiday event, or a link to your latest release.", YL),
         ("25", "Christmas Morning", "A thank-you note to your followers. Pull up a stocking and stay.", CY),
         ("31", "Halloween Again", "What's coming next year. The Pumpkin King is already planning.", PU)]
    items = [(f'<div style="height:100%;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:2cqw 2cqw .6cqw .6cqw;background:linear-gradient(180deg,#2a1438,#120a1e);border:.5cqw solid {c};box-shadow:inset 0 0 0 1cqw #000,0 0 3cqw {c}88;">'
              f'<b style="font-size:9cqw;color:{c};text-shadow:0 0 2cqw {c};animation:custom-flicker {2 + i * .3:.1f}s infinite;">{n}</b><span style="font-size:2.4cqw;color:#fff;">{t}</span>'
              f'<span style="display:block;width:2cqw;height:2cqw;margin-top:1cqw;border-radius:50%;background:{YL};box-shadow:0 0 1cqw {YL};"></span></div>',
              f'<div style="padding:4cqw;border-radius:3cqw;background:#120a1e;border:.4cqw solid {c};"><div style="font-size:2.4cqw;letter-spacing:.3em;color:{c};">DOOR {n}</div><div style="font-size:4.6cqw;color:#fff;margin:1cqw 0;">{t}</div><p style="margin:0;font-size:3.3cqw;color:{PA};">{d}</p></div>')
             for i, (n, t, d, c) in enumerate(D)]
    return page("Advent Doors", "Tap a door to open it", f'<div style="max-width:520px;margin:0 auto;">{cane("Advent Doors", GR)}{tiles("nbc-advent", items, 3, 30)}</div>')

FILES = {"nbc-animated-jukebox.html": jukebox, "nbc-record-player.html": record_player, "nbc-example-players.html": example_players,
         "nbc-present-buttons.html": presents, "nbc-carol-ribbons.html": carol_ribbons, "nbc-advent-doors.html": advent_doors}
def main():
    out = ROOT / "cards" / "nightmare-before-christmas" / "card-widgets"; out.mkdir(parents=True, exist_ok=True)
    for f, fn in FILES.items():
        h = fn(); (out / f).write_text(h, encoding="utf-8"); print(f, len(h))
if __name__ == "__main__":
    main()
