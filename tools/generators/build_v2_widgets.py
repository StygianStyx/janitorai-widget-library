#!/usr/bin/env python3
"""v2 widgets 13 and 15-30: stretching modular phone + every rebuilt nightlife/board widget, Underworld Anthology theme.
Janitor card-safe: inline CSS only, display:grid + grid-area:1/1 layers, exclusive <details name>. CC0."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_widgets import OB, OB2, GOLD, CRIM, EM, SIL, IV, MUT, SERIF, SANS, SUM, U, stage, layer, base, wrap, img, cimg, t
from tracks import TRACKS, url as turl, tr
ROOT = Path(__file__).resolve().parents[2]
MONO = "'Courier New',Courier,monospace"
POM, SAF, IVY, RIV, ASPH = "#b3203f", "#e8a33d", "#5fb08a", "#9fc3d9", "#efe6f2"

def aud(n):
    return (f'<!-- AUDIO: public-domain / CC example ({tr(n)["title"]}, {tr(n)["composer"]}). Swap src for your own mp3 -->'
            f'<audio controls preload="none" src="{turl(n)}" style="display:block;width:100%;margin-top:2cqw;pointer-events:auto;"></audio>')
def tiles(group, items, cols, th, gap=2.0, open_first=False):
    W = (100 - gap * (cols - 1)) / cols; rows = math.ceil(len(items) / cols)
    py = rows * th + (rows - 1) * gap + gap * 1.5
    out = [base(f'<div style="height:{py:.3f}cqw;"></div>')]
    for i, (face, panel) in enumerate(items):
        c, r = i % cols, i // cols
        out.append(layer(group, round(c * (W + gap), 3), round(r * (th + gap), 3), round(W, 3), th, face, 0, round(py, 3), 100, panel, opened=open_first and i == 0))
    return stage("".join(out))
def pnl(body, c=GOLD, bg=OB2):
    return f'<div style="background:{bg};border:1px solid {c}88;border-radius:2.4cqw;padding:3.4cqw 4cqw;box-shadow:0 1.6cqw 4cqw #000;font-size:3.3cqw;line-height:1.5;color:{IV};">{body}</div>'
def lbl(s, c=GOLD): return f'<div style="font-family:{MONO};font-size:2.3cqw;letter-spacing:.3em;color:{c};text-transform:uppercase;">{s}</div>'
def hd(s, c=IV, sz=5): return f'<div style="font-family:{SERIF};font-size:{sz}cqw;color:{c};line-height:1.2;margin:1cqw 0;">{s}</div>'
def p(s, c=IV, it=False): return f'<p style="margin:1.4cqw 0;{"font-style:italic;" if it else ""}color:{c};">{s}</p>'
def face(inner, c=GOLD, bg=OB2, extra=""):
    return (f'<div style="height:100%;box-sizing:border-box;border-radius:2.2cqw;border:.4cqw solid {c}99;background:{bg};'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;overflow:hidden;{extra}">{inner}</div>')
def note(s): return f'<p style="text-align:center;margin:10px 14px 0;font-size:.72rem;color:{MUT};font-style:italic;">{s}</p>'
def em(e, sz=8): return f'<span style="display:block;font-size:{sz}cqw;line-height:1.1;">{e}</span>'

# ---------- 13 Modular phone (stretches with content) ----------
def modular_phone():
    G = "uw-mphone"
    def bubble(s, me=False):
        bg = "#7a1c35" if me else "#2a2433"
        return f'<span style="align-self:{"flex-end" if me else "flex-start"};max-width:80%;padding:1.6cqw 3cqw;border-radius:4cqw;background:{bg};">{s}</span>'
    def stamp(s): return f'<b style="align-self:center;font-size:2.5cqw;color:{MUT};text-transform:uppercase;letter-spacing:.1em;">{s}</b>'
    def thread(name, rows, opened=False):
        o = " open" if opened else ""
        return (f'<details name="uw-mph-threads"{o} style="margin:0 0 1.6cqw;"><summary style="{SUM}padding:2.4cqw 3cqw;border-radius:3cqw;background:#ffffff0d;font-weight:700;color:{GOLD};">{name}</summary>'
                f'<div style="pointer-events:auto;display:flex;flex-direction:column;gap:1.4cqw;padding:2cqw 1cqw;">{"".join(rows)}</div></details>')
    msgs = (thread("Styx &#183; oath-river", [stamp("Today 2:14 AM"), bubble("do you remember the Meadow of Enna? the narcissus by the water"), bubble("I was there. I'm a river, I'm always there.", ), bubble("everyone tells it like a theft. it wasn't. I walked to the edge and looked down first.", True), bubble("I know. I carried the oath. Nobody swears falsely on me twice."), bubble("swear it again for old times' sake", True), bubble("By my black water: you chose. &#128420;")], True)
            + thread("Hades", [stamp("9:12 PM"), bubble("Your basalt seat is dusted. The Great Hall is lit."), bubble("Ask first, as always.", True), bubble("Always. I take nothing that is not freely yielded.")])
            + thread("Melino&euml;", [stamp("Monday"), bubble("Troy again tonight. One soldier was too far gone for anything but mercy."), bubble("You told him the truth about Elysium?", True), bubble("I always tell the truth. Yet madness may also be mercy when the body's debt is too cruel.")])
            + thread("Dionysus", [stamp("yesterday"), bubble("rebirth rites at the vine terrace, bring the mysteries"), bubble("save me pomegranate wine", True)]))
    photos = "".join(f'<a href="{U(n)}" target="_blank" rel="noopener" style="display:block;pointer-events:auto;"><img src="{U(n)}" alt="{a}" style="display:block;width:100%;height:auto;border-radius:2cqw;"></a>'
                     for n, a in [(5, "The Queen"), (6, "The Descent"), (7, "Recognition"), (2, "Sovereignty"), (9, "Lyre and pomegranate"), (1, "The bident sigil")])
    photos = f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.6cqw;">{photos}</div><div style="margin-top:2cqw;font-size:2.6cqw;color:{MUT};text-align:center;">6 photos &#183; Asphodel Meadows &#183; tap to open full size</div>'
    notes = "".join(f'<div style="padding:2.6cqw 3cqw;border-radius:3cqw;background:#ffffff0a;margin-bottom:1.6cqw;"><b style="color:{GOLD};">{h}</b><div style="font-size:2.5cqw;color:{MUT};">{d}</div><div style="margin-top:1cqw;">{b}</div></div>'
                    for h, d, b in [("six seeds", "Equinox", "Six seeds was never a trap. It was a choice, and the choice was mine."),
                                    ("xenia (house law)", "pinned", "Enter with invitation. Leave with permission. Respect the house's boundaries."),
                                    ("for Cronus", "Isles of the Blessed", "Bring wheat-colored thread for his robes. Ask Rhadamanthus about the olive-wood seat.")])
    def song(n, opened=False):
        k = tr(n); o = " open" if opened else ""
        return (f'<details name="uw-mph-songs"{o}><summary style="{SUM}display:flex;align-items:center;gap:2.4cqw;padding:1.8cqw 1cqw;border-bottom:1px solid #ffffff12;">'
                f'<span style="flex:0 0 9cqw;height:9cqw;border-radius:1.4cqw;background:linear-gradient(135deg,{CRIM},{OB});display:flex;align-items:center;justify-content:center;">&#9835;</span>'
                f'<span style="flex:1 1 0;min-width:0;"><b style="display:block;">{k["short"]}</b><span style="font-size:2.5cqw;color:{MUT};">{k["composer"]} &#183; {k["dur"]}</span></span></summary>'
                f'<div style="pointer-events:auto;padding:1.4cqw 0 2cqw;">{aud(n)}</div></details>')
    music = (f'<div style="padding:3cqw;border-radius:3cqw;background:linear-gradient(160deg,#5c1a2e,{OB});margin-bottom:2cqw;"><div style="font-size:2.4cqw;color:{GOLD};letter-spacing:.2em;">PLAYLIST</div><b style="font-size:5cqw;">Songs for the Long Night</b><div style="font-size:2.6cqw;color:{MUT};">Persephone &#183; 5 songs</div></div>'
             + "".join(song(n, n == 2) for n in (2, 4, 8, 3, 11)))
    cal = "".join(f'<div style="display:flex;gap:2.4cqw;padding:2cqw 0;border-bottom:1px solid #ffffff10;"><b style="flex:0 0 11cqw;color:{c};">{d}</b><span style="flex:1;"><b>{h}</b><br><span style="font-size:2.6cqw;color:{MUT};">{s}</span></span></div>'
                  for d, h, s, c in [("MON", "Council of the Three Judges", "with Minos, Aeacus &amp; Rhadamanthus", GOLD), ("TUE", "Walk Cerberus", "all three heads get a treat. no favorites.", IVY),
                                     ("WED", "Toll audit with Plouton", "silver obols for the penniless righteous", SIL), ("THU", "Lantern night with Melino&euml;", "the forsaken wandering dead", SAF),
                                     ("FRI", "Ambrosia in bed with Hades", "do not disturb. tell Thanatos.", POM), ("SAT", "Equinox ascent", "Despoina returns to the meadow", ASPH)])
    maps = "".join(f'<div style="display:flex;align-items:center;gap:2.4cqw;padding:1.8cqw 0;"><span style="flex:0 0 4cqw;height:4cqw;border-radius:50%;background:{c};box-shadow:0 0 2cqw {c};"></span><span style="flex:1;"><b>{n}</b> &#183; <span style="color:{MUT};font-size:2.7cqw;">{d}</span></span></div>'
                   for n, d, c in [("Styx", "the oath-river, unbreakable", "#6b6f8a"), ("Acheron", "Charon's crossing, bring an obol", RIV), ("Cocytus", "the river of wailing", "#8a9bb0"),
                                   ("Phlegethon", "fire that cleanses, not punishes", "#d06a3a"), ("Lethe", "one sip and the ledger is cleared", ASPH), ("Isles of the Blessed", "Cronus keeps the harvest", GOLD)])
    garden = "".join(f'<div style="padding:1.6cqw 0;"><div style="display:flex;justify-content:space-between;"><span>{n}</span><span style="color:{MUT};">{v}%</span></div><div style="height:1.8cqw;margin-top:1cqw;border-radius:1cqw;background:#0008;"><div style="width:{v}%;height:1.8cqw;border-radius:1cqw;background:linear-gradient(90deg,{c},{IV},{c});background-size:300% 100%;animation:plus-shiny-username 3s linear infinite;"></div></div></div>'
                     for n, v, c in [("Asphodel in bloom", 88, ASPH), ("Pomegranate grove", 64, POM), ("Narcissus by the Styx", 41, SAF), ("Wheat on the Isles", 92, GOLD)])
    sett = "".join(f'<div style="display:flex;justify-content:space-between;padding:2.2cqw 0;border-bottom:1px solid #ffffff10;"><span>{k}</span><span style="color:{MUT};">{v} &#8250;</span></div>'
                   for k, v in [("Wallpaper", "Example 8"), ("Title", "Despoina, Dread Queen"), ("Co-ruler", "Hades (sovereign equal)"), ("Location sharing", "the whole Underworld"), ("Theme", "Obsidian &amp; Gold")])
    APPS = [("Messages", "&#128172;", f"{CRIM},#4a0f22", msgs, "4"), ("Photos", "&#127800;", f"{ASPH},#c9a7d6", photos, ""), ("Notes", "&#128221;", f"{GOLD},#8a6d1c", notes, ""),
            ("Music", "&#127925;", f"{IVY},#1f4d3a", music, ""), ("Calendar", "&#128197;", f"{IV},#bfb39a", cal, "1"), ("Maps", "&#128205;", f"{RIV},#3d5a70", maps, ""),
            ("Garden", "&#127807;", f"{EM},#123a2a", garden, ""), ("Settings", "&#9881;&#65039;", f"{SIL},#5b5e6a", sett, "")]
    ROWH, TOP = 24, 2
    py = TOP + 2 * ROWH + 2
    layers = [base(f'<div style="height:{py}cqw;"></div>')]
    for i, (name, ic, grad, body, badge) in enumerate(APPS):
        sx, sy = (i % 4) * 25, TOP + (i // 4) * ROWH
        b = (f'<b style="display:inline-block;vertical-align:top;margin-left:-3cqw;padding:.6cqw 1.2cqw;border-radius:3cqw;background:{POM};animation:custom-flicker 2s infinite;font-size:2.6cqw;color:#fff;line-height:1;">{badge}</b>' if badge else "")
        summ = (f'<div style="text-align:center;"><span style="display:inline-block;width:14cqw;height:14cqw;line-height:14cqw;border-radius:3.6cqw;background:linear-gradient(160deg,{grad});box-shadow:0 1cqw 3cqw #0009;font-size:7.5cqw;">{ic}</span>{b}'
                f'<b style="display:block;margin-top:1.2cqw;font-size:2.8cqw;font-weight:600;color:{IV};">{name}</b></div>')
        body2 = (f'<div style="margin:0 2cqw 2cqw;padding:4cqw 3cqw;background:#0e0b12;border:1px solid {GOLD}33;border-radius:5cqw;box-shadow:0 2cqw 6cqw #000;font-size:3.3cqw;line-height:1.4;">'
                 f'<div style="display:flex;justify-content:space-between;align-items:flex-end;padding:0 1cqw 2.4cqw;"><b style="font-size:6cqw;">{name}</b><span style="font-size:2.6cqw;color:{GOLD};">stretches to fit &#8595;</span></div>{body}</div>')
        layers.append(layer(G, sx, sy, 25, 22, summ, 0, py, 100, body2))
    grid = f'<div style="container-type:inline-size;width:100%;"><div style="display:grid;grid-template-columns:minmax(0,1fr);">{"".join(layers)}</div></div>'
    home = (f'<div style="display:flex;justify-content:space-between;padding:3.4cqw 6cqw 1cqw;font-size:3.6cqw;font-weight:700;"><span>11<span style="animation:custom-light-off 2s steps(2,end) infinite;">:</span>14</span><span style="font-size:3cqw;">&#9679;&#9679;&#9679; 5G 66%</span></div>'
            f'<div style="text-align:center;padding:2cqw 4cqw 3cqw;"><div style="font-family:{SERIF};font-size:15cqw;color:{IV};line-height:1;">11:14</div><div style="font-size:3cqw;color:{GOLD};letter-spacing:.2em;">ASPHODEL &#183; EQUINOX EVE</div></div>'
            f'<div style="margin:0 4cqw 2cqw;padding:2.4cqw 3cqw;border-radius:3.4cqw;background:#0009;font-size:3cqw;"><b style="color:{GOLD};">Styx &#183; now</b><br>do you remember the Meadow of Enna?</div>'
            f'<div style="margin:0 4cqw 3cqw;padding:2.4cqw 3cqw;border-radius:3.4cqw;background:#0009;font-size:3cqw;"><b style="color:{POM};">Calendar &#183; Fri</b><br>Ambrosia in bed with Hades</div>')
    homebar = (f'<details name="{G}"><summary style="{SUM}padding:3cqw 0 3.4cqw;min-height:44px;box-sizing:border-box;">'
               f'<i style="display:block;width:34%;height:1.4cqw;margin:0 auto;border-radius:1cqw;background:{IV};opacity:.85;"></i></summary></details>')
    phone = (f'<div style="container-type:inline-size;width:min(94%,400px);margin:0 auto 10px;"><div style="padding:2.4cqw;border-radius:13cqw;background:linear-gradient(150deg,#3a3040,{OB} 35%,#0a080c 70%,#4a3a28);'
             f'box-shadow:0 0 0 1px #000,0 0 0 .8cqw {GOLD}aa,0 0 0 1.2cqw #000,0 0 7cqw {CRIM}55,0 5cqw 10cqw #000;font-family:{SANS};color:{IV};text-align:left;">'
             f'<div style="border-radius:10.6cqw;overflow:hidden;background:url({U(8)}) center/cover,{OB};"><div style="background:linear-gradient(180deg,#0b0a0fcc,#0b0a0f88 40%,#0b0a0fee);">{home}{grid}{homebar}</div></div></div></div>')
    return wrap("Persephone's Phone &#183; Modular", "Stretches with what you open", phone,
                note("Unlike the fixed locked phone (01), this one grows taller when an app opens, so long chats and playlists never scroll. Tap the home bar to close."))

# ---------- 15 Ferry departures board ----------
def ferry_board():
    def flap(s, c=SAF):
        return "".join(f'<span style="display:inline-block;min-width:4.6cqw;margin:0 .3cqw;padding:.6cqw 0;background:#111;border:1px solid #333;border-radius:.6cqw;text-align:center;font-family:{MONO};color:{c};animation:custom-flicker {1.4 + (k % 5) * .3:.1f}s ease-in-out infinite;">{ch}</span>' for k, ch in enumerate(s))
    ROWS = [("00:06", "ASPHODEL MEADOWS", "ACHERON", "BOARDING", IVY, "The quiet fields. Asphodel nods in a wind that comes from nowhere. Most souls rest here, neither punished nor praised: the true middle of every ledger.", 4),
            ("00:12", "ELYSIUM", "STYX", "ON TIME", GOLD, "Golden light without a sun. Rhadamanthus checks the ledger at the gate. Heroes, and the quietly good, walk in without a fight.", 2),
            ("01:18", "ISLES OF THE BLESSED", "LETHE", "BY INVITATION", SAF, "Cronus, redeemed, keeps the eternal harvest here in wheat-colored robes, the golden sickle of the Golden Age across his knees.", 7),
            ("02:00", "HALL OF HADES", "STYX", "XENIA REQ.", POM, "The palace of the co-rulers. Enter with invitation, leave with permission, respect the house's boundaries. The Queen's seat is older than the King's.", 3),
            ("03:33", "THE CROSSROADS", "COCYTUS", "LANTERN LIT", "#c9a7ff", "Hecate's torches and Melino&euml;'s saffron veil. The forsaken wandering dead are guided here, not hunted.", 9),
            ("04:44", "PHLEGETHON BANKS", "PHLEGETHON", "DELAYED", "#d06a3a", "A river of fire that cleanses rather than punishes. The ferry waits while the current settles.", 6)]
    items = []
    for tm, dest, gate, st, c, txt, n in ROWS:
        fc = (f'<div style="height:100%;box-sizing:border-box;display:flex;align-items:center;gap:2cqw;padding:0 2.4cqw;background:#050407;border:1px solid #2a2433;border-radius:1.4cqw;font-family:{MONO};font-size:2.9cqw;">'
              f'<b style="flex:0 0 11cqw;color:{SAF};">{tm}</b><span style="flex:1 1 0;min-width:0;color:{IV};letter-spacing:.06em;white-space:nowrap;overflow:hidden;">{dest}</span>'
              f'<span style="flex:0 0 18cqw;color:{MUT};font-size:2.4cqw;">{gate}</span><b style="flex:0 0 19cqw;text-align:right;color:{c};font-size:2.4cqw;animation:custom-flicker 2s infinite;">{st}</b></div>')
        body = pnl(lbl(f"Boarding pass &#183; gate {gate} &#183; ferryman Charon", c) + hd(dest.title(), IV, 5.4) + p(txt) + p("Fare: one obol under the tongue. No obol? Plouton answers for the penniless righteous.", MUT, True) + aud(n), c)
        items.append((fc, body))
    head = (f'<div style="max-width:520px;margin:0 auto 10px;padding:12px;border-radius:12px;background:#000;border:2px solid #222;box-shadow:inset 0 0 0 1px {SAF}55,0 0 20px {SAF}22;text-align:center;font-size:1rem;">'
            f'<div style="container-type:inline-size;"><div style="font-size:4.4cqw;">{flap("DEPARTURES")}</div><div style="margin-top:1.4cqw;font-size:2.6cqw;color:{MUT};font-family:{MONO};letter-spacing:.3em;">STYX &amp; ACHERON FERRY &#183; ALL CROSSINGS NIGHTLY</div></div></div>')
    return wrap("Ferry Departures", "Charon's board &#183; tap a crossing", head + f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{tiles("uw-ferry", items, 1, 9, 1.4)}</div>',
                note("Tip: make each row one of your openers (9 scenarios + 1 open-ended)."))

# ---------- 16 Xenia wristband ----------
def wristband():
    band = (f'<div style="display:flex;align-items:stretch;height:100%;border-radius:3cqw;overflow:hidden;box-shadow:0 1.4cqw 3cqw #000;">'
            f'<span style="flex:0 0 7cqw;background:repeating-linear-gradient(90deg,#222 0 .6cqw,{GOLD} .6cqw 1cqw);"></span>'
            f'<span style="flex:1 1 0;display:flex;flex-direction:column;justify-content:center;padding:0 3cqw;background:linear-gradient(90deg,{CRIM},#5c1a2e,{CRIM},{GOLD}66,{CRIM});background-size:300% 100%;animation:plus-shiny-username 6s linear infinite;">'
            f'<b style="font-family:{SERIF};font-size:4.4cqw;color:{IV};letter-spacing:.12em;">GUEST OF THE HOUSE</b><span style="font-family:{MONO};font-size:2.3cqw;color:{GOLD};letter-spacing:.3em;">XENIA &#183; GUEST-RIGHT &#183; ALL HALLS</span></span>'
            f'<span style="flex:0 0 20cqw;display:flex;align-items:center;justify-content:center;background:{OB};font-size:2.4cqw;color:{GOLD};font-family:{MONO};">TAP &#9660;</span></div>')
    tiers = [("&#127800;", "ASPHODEL", "General admission", "Wander the meadows, drink from the clear springs, sit with the quiet dead. Nobody here is being punished.", ASPH),
             ("&#127775;", "ELYSIUM", "Honored guest", "Golden light, the feasting halls, a cup poured by Dionysus himself. Earned by the life you lived, not by the price you paid.", GOLD),
             ("&#128081;", "THRONE ROOM", "By the Queen's invitation", "Two seats: obsidian and gold. Despoina's is the older one. You speak when the co-rulers ask, and you leave when they permit.", POM)]
    inner = tiles("uw-xenia-tier", [(face(em(e, 8) + f'<b style="font-size:3.2cqw;color:{c};letter-spacing:.12em;">{n}</b><span style="font-size:2.4cqw;color:{MUT};">{s}</span>', c), pnl(lbl(n, c) + p(d), c)) for e, n, s, d, c in tiers], 3, 26)
    rules = "".join(f'<div style="display:flex;gap:2cqw;margin:1.4cqw 0;"><b style="flex:0 0 6cqw;color:{GOLD};font-family:{MONO};">{i:02d}</b><span>{r}</span></div>' for i, r in enumerate(
        ["Enter with invitation.", "Leave with permission.", "Respect the house's boundaries.", "Take nothing that is not freely given (the King's own rule).", "Pet Cerberus with consent. All three heads.", "The host feeds the guest first. Always."], 1))
    body = pnl(lbl("The law of xenia &#183; sacred hospitality") + rules + p("Darkness here is interior, like a hearth: the womb of light, neither moral nor evil.", MUT, True) + inner)
    return wrap("Xenia Wristband", "Guest-right pass &#183; tap the band", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{tiles("uw-xenia", [(band, body)], 1, 20)}</div>')

# ---------- 17 Moirai pull-card deck ----------
def pull_cards():
    back = lambda c: face(f'<span style="display:block;width:60%;height:70%;border:.4cqw solid {GOLD}88;border-radius:2cqw;background:radial-gradient(circle,{GOLD}55 0 10%,transparent 11%),repeating-linear-gradient(45deg,#1a1420 0 1.6cqw,#241a2c 1.6cqw 3.2cqw);display:flex;align-items:center;justify-content:center;font-size:7cqw;animation:custom-flicker 3s infinite;">&#10022;</span>', c, OB)
    CARDS = [("I", "The Pomegranate", "Six seeds, freely eaten. A choice that rewrites every story told about it.", POM),
             ("II", "The Bident", "Hades's two prongs: rule and restraint. Power that asks first.", SIL),
             ("III", "The Saffron Veil", "Melino&euml;. Half moonlit marble, half shadow. What frightens you is only the truth arriving.", SAF),
             ("IV", "The Ivy Crown", "Zagreus reborn as Dionysus. What is torn apart can be made whole again.", IVY),
             ("V", "The Golden Sickle", "Cronus redeemed on the Isles of the Blessed. Even a devourer can become a guardian.", GOLD),
             ("VI", "The Silver Obol", "Plouton, the Rich One, pays the toll for the righteous poor. You will be provided for.", RIV)]
    items = []
    for num, name, txt, c in CARDS:
        bodyc = (f'<div style="display:grid;grid-template-columns:30cqw minmax(0,1fr);gap:4cqw;align-items:center;">'
                 f'<div style="height:44cqw;border-radius:2.4cqw;border:.5cqw solid {c};background:linear-gradient(180deg,{OB2},#000);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 0 4cqw {c}55;">'
                 f'<b style="font-family:{SERIF};font-size:6cqw;color:{c};">{num}</b><span style="font-size:3cqw;padding:0 2cqw;">{name}</span></div>'
                 f'<div>{lbl("The Moirai draw for you", c)}{hd(name, IV, 5.4)}{p(txt)}{p("Clotho spins &#183; Lachesis measures &#183; Atropos cuts", MUT, True)}</div></div>')
        items.append((back(c), pnl(bodyc, c)))
    return wrap("The Moirai's Deck", "Pull a card &#183; the Fates draw", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{tiles("uw-moirai", items, 3, 40)}</div>')

# ---------- 18 Obol scratch ticket ----------
def scratch():
    PR = [("&#128176;", "A FOUNTAIN OF OBOLS", "Plouton opens the subterranean vaults. Pure silver cascades for the penniless righteous."),
          ("&#9973;", "FREE CROSSING", "Charon waives your fare. He will not say why. He will not smile."),
          ("&#127863;", "A SEAT AT THE FEAST", "A place at the co-rulers' table. Mind the pomegranate."),
          ("&#128021;", "TRIPLE BELLY RUB", "Cerberus rolls over. All three heads. This has never happened."),
          ("&#127806;", "HARVEST SHARE", "Cronus sends a sheaf from the Isles of the Blessed. It never wilts."),
          ("&#128167;", "LETHE ATE IT", "You won something. You just can't remember what. Try again.")]
    items = [(f'<div style="height:100%;box-sizing:border-box;border-radius:2cqw;background:linear-gradient(135deg,#8d8f99,#e3e5ea 30%,#9a9ca6 55%,#d5d7dd 80%,#7d7f88);background-size:300% 100%;animation:plus-shiny-username 5s linear infinite;'
              f'display:flex;align-items:center;justify-content:center;font-family:{MONO};font-size:3cqw;font-weight:700;color:#3a3c44;letter-spacing:.2em;border:.4cqw dashed #44464e;">SCRATCH</div>',
              pnl(f'<div style="text-align:center;">{em(e, 12)}{lbl("You revealed")}{hd(n, GOLD, 5)}{p(d)}</div>')) for e, n, d in PR]
    ticket = (f'<div style="max-width:520px;margin:0 auto;padding:1.2cqw;border-radius:14px;background:linear-gradient(135deg,{GOLD},#6b5313);box-shadow:0 8px 20px #000;">'
              f'<div style="border-radius:11px;background:{OB};padding:12px 10px;border:2px dashed {GOLD}88;">'
              f'<div style="text-align:center;font-family:{SERIF};color:{GOLD};font-size:1.2rem;letter-spacing:.12em;">PLOUTON&#39;S TOLL TICKET</div>'
              f'<div style="text-align:center;font-size:.72rem;color:{MUT};margin:2px 0 10px;">Where the five rivers converge &#183; match three obols &#183; one ticket per soul</div>'
              f'{tiles("uw-obol", items, 3, 20)}</div></div>')
    return wrap("Silver Obol Ticket", "Scratch to reveal", f'<div style="padding:0 8px;">{ticket}</div>')

# ---------- 19 Five-Rivers stamp board ----------
def stamp_board():
    ST = [("STYX", "&#128420;", "Swore an oath and kept it.", "#8a8fb0"), ("ACHERON", "&#9973;", "Paid Charon (or had Plouton pay).", RIV), ("COCYTUS", "&#128167;", "Let someone grieve without fixing it.", "#8a9bb0"),
          ("PHLEGETHON", "&#10024;", "Burned off an old regret.", "#d06a3a"), ("LETHE", "&#127769;", "Forgave something for real.", ASPH), ("ASPHODEL", "&#127800;", "Sat with the quiet dead.", "#c9a7ff"),
          ("ELYSIUM", "&#127775;", "Earned the gold light.", GOLD), ("CERBERUS", "&#128021;", "All three heads approved.", IVY), ("XENIA", "&#127863;", "Honored guest-right both ways.", POM), ("THRONE", "&#128081;", "Invited to speak by the Queen.", SAF)]
    items = [(f'<div style="height:100%;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:50%;border:.5cqw dashed {c};color:{c};background:radial-gradient(circle,{c}22,transparent 70%);">{em(e, 6)}<b style="font-size:1.9cqw;letter-spacing:.08em;">{n}</b></div>',
              pnl(lbl(f"Stamp &#183; {n}", c) + p(d) + p("Honor system: if it happened in your chat, claim it.", MUT, True), c)) for n, e, d, c in ST]
    board = (f'<div style="max-width:520px;margin:0 auto;padding:12px;border-radius:10px;background:#1c1610;background:repeating-linear-gradient(0deg,#1f1812 0 3px,#231b14 3px 6px);border:6px solid #3b2a20;box-shadow:inset 0 0 20px #000,0 8px 18px #000;">'
             f'<div style="text-align:center;font-family:{SERIF};color:{GOLD};letter-spacing:.2em;margin-bottom:8px;">PASSPORT OF THE FIVE RIVERS</div>{tiles("uw-stamp", items, 5, 19, 1.5)}</div>')
    return wrap("Five-Rivers Stamp Board", "Collect them all &#183; nobody has ten", f'<div style="padding:0 8px;">{board}</div>')

# ---------- 20 Chthonic mood ring ----------
def mood_ring():
    MOODS = [("OBSIDIAN", "Hades is brooding over the ledgers. Bring tea, not questions.", "#2a2433"), ("POMEGRANATE", "The Dread Queen is in a mood to rule. Kneel optional, respect mandatory.", POM),
             ("SAFFRON", "Melino&euml; walks tonight. Someone's conscience is about to rattle.", SAF), ("IVY", "Dionysus started the rites early. Somebody hide the wine.", IVY),
             ("GOLD", "Plouton is generous. Ask for what you need.", GOLD), ("RIVER SILVER", "An oath was sworn on Styx. It will be kept.", RIV)]
    ring = (f'<div style="height:100%;display:flex;align-items:center;justify-content:center;gap:5cqw;">'
            f'<span style="display:block;width:30cqw;height:30cqw;border-radius:50%;border:2cqw solid #c9c2a8;box-shadow:0 0 0 .6cqw #000,0 0 6cqw {POM}88;overflow:hidden;background:#000;">'
            f'<span style="display:block;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffff55 0 8%,transparent 30%),linear-gradient(135deg,{POM},{SAF},{IVY},{RIV},#2a2433,{GOLD});animation:loading 7s linear infinite;"></span></span>'
            f'<span style="text-align:left;"><b style="display:block;font-family:{SERIF};font-size:5cqw;color:{IV};">The Mood Ring</b><span style="font-size:2.8cqw;color:{MUT};">it never picks one color<br>tap a stone below</span></span></div>')
    stones = [(f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;"><span style="display:block;width:9cqw;height:9cqw;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff8 0 12%,{c} 40%,#000 100%);box-shadow:0 0 3cqw {c};animation:custom-flicker {2 + i * .3:.1f}s infinite;"></span><b style="font-size:2cqw;color:{IV};margin-top:1cqw;letter-spacing:.06em;">{n}</b></div>',
               pnl(lbl(f"{n} means", c) + p(d), c)) for i, (n, d, c) in enumerate(MOODS)]
    return wrap("Chthonic Mood Ring", "Resonance of the household", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;"><div style="container-type:inline-size;height:auto;"><div style="height:40cqw;">{ring}</div></div>{tiles("uw-ring", stones, 6, 17, 1.2)}</div>')

# ---------- 21 Treasury vault lock ----------
def vault_lock():
    def dial(code, c=GOLD):
        return "".join(f'<span style="display:inline-block;width:6cqw;height:8cqw;line-height:8cqw;margin:0 .4cqw;background:#000;border:.3cqw solid {c};border-radius:1cqw;font-family:{MONO};color:{c};font-size:4cqw;">{d}</span>' for d in code)
    CODES = [("0006", True), ("0012", False), ("1314", False), ("0003", False)]
    items = []
    for code, ok in CODES:
        fc = face(f'<div>{dial(code, GOLD if ok else SIL)}</div><span style="font-size:2.2cqw;color:{MUT};margin-top:1cqw;">TRY THIS CODE</span>', GOLD, OB)
        if ok:
            body = pnl(lbl("CLICK. The vault of Plouton opens", GOLD) + hd("The code was the six seeds.", GOLD, 5) +
                       "".join(f'<div style="display:flex;gap:2cqw;margin:1.2cqw 0;"><span style="flex:0 0 7cqw;font-size:5cqw;">{e}</span><span><b>{n}</b><br><span style="color:{MUT};font-size:2.9cqw;">{d}</span></span></div>' for e, n, d in [
                           ("&#128142;", "Garnets of the east vault", "she liked the red ones, so all of them are hers"), ("&#128176;", "Silver obols", "for every penniless righteous soul, no questions"),
                           ("&#127806;", "Golden Age wheat", "a sheaf from Cronus, it never wilts"), ("&#128273;", "The Key of Hades", "the King keeps one. The Queen keeps the other.")]), GOLD)
        else:
            body = pnl(lbl("Wrong code", POM) + p("The bolts don't move. Somewhere below, one of Cerberus's heads growls. The other two are asleep.") + p("Hint: count what she chose to eat.", MUT, True), POM)
        items.append((fc, body))
    door = (f'<div style="max-width:520px;margin:0 auto 10px;padding:16px;border-radius:50% 50% 14px 14px/26% 26% 14px 14px;background:radial-gradient(circle at 50% 40%,#3a3328,#15120e 70%);border:4px solid {GOLD};box-shadow:0 0 0 4px #000,0 0 30px {GOLD}44;text-align:center;">'
            f'<div style="font-size:2.4rem;animation:stopgenerate 2.4s ease-in-out infinite;">&#128274;</div><div style="font-family:{SERIF};color:{GOLD};letter-spacing:.2em;">TREASURY OF PLOUTON</div><div style="font-size:.74rem;color:{MUT};">four codes &#183; one opens it</div></div>')
    return wrap("Treasury Vault Lock", "The Rich One's vault", f'<div style="padding:0 8px;">{door}<div style="max-width:520px;margin:0 auto;">{tiles("uw-vault", items, 2, 22)}</div></div>')

# ---------- 22 Radio ticker ----------
def ticker():
    NEWS = ["RADIO ASPHODEL 88.1 &#183; ALL NIGHT BENEATH THE EARTH", "Charon reports record crossings, still refuses tips", "Cerberus: left head good, middle head very good, right head under review",
            "Equinox ascent confirmed: Despoina returns to the meadow at dawn", "Melino&euml; seen guiding the unburied dead out of Boeotia", "Plouton's fountain runs silver again for the righteous poor",
            "Dionysus denies starting the vine-terrace rites early", "Hall of Hades: xenia rules unchanged since forever"]
    tick = "  &#10022;  ".join(NEWS)
    bar = (f'<div style="max-width:560px;margin:0 auto;display:flex;align-items:stretch;border:1px solid {POM}88;border-radius:8px;overflow:hidden;background:#000;box-shadow:0 0 12px {POM}33;">'
           f'<div style="flex:0 0 auto;background:{POM};color:{IV};font-family:{MONO};font-weight:bold;font-size:.62rem;letter-spacing:2px;padding:7px 10px;">'
           f'<span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:{IV};margin-right:6px;animation:custom-light-off 1.4s ease-in-out infinite;"></span>ON AIR</div>'
           f'<div style="flex:1 1 auto;min-width:0;overflow:hidden;white-space:nowrap;padding:7px 0;">'
           f'<div style="display:inline-block;white-space:nowrap;font-family:{MONO};font-size:.7rem;letter-spacing:1px;color:{IV};animation:shine 90s linear -45s infinite reverse;">{tick}</div></div></div>')
    return wrap("Radio Ticker", "News from beneath the earth", f'<div style="padding:0 8px;">{bar}</div>', None) + ""

# ---------- 23 Cerberus pet ----------
def cerberus():
    R = [("PET", "&#128021;", "All three heads lean in. The middle one sighs like a furnace. Good boy.", IVY), ("TREAT", "&#127839;", "Honey cake, the old way. Three cakes. You learned that lesson fast.", GOLD),
         ("BELLY RUB", "&#128150;", "He rolls over across the gate of the Underworld. Nobody gets in or out for an hour.", POM), ("SAY SIT", "&#128077;", "Two heads sit. The left head looks at Persephone for permission first.", SIL)]
    items = [(face(em(e, 8) + f'<b style="font-size:3cqw;color:{c};letter-spacing:.14em;">{n}</b>', c), pnl(lbl(n, c) + p(d), c)) for n, e, d, c in R]
    pup = (f'<div style="text-align:center;margin:0 0 10px;"><div style="font-size:2.6rem;letter-spacing:6px;"><span style="display:inline-block;animation:jump 1.6s ease-in-out infinite;">&#128054;</span><span style="display:inline-block;animation:jump 1.6s ease-in-out .3s infinite;">&#128054;</span><span style="display:inline-block;animation:jump 1.6s ease-in-out .6s infinite;">&#128054;</span></div>'
           f'<div style="font-size:.78rem;color:{MUT};font-style:italic;">Guardian of the gate. Loyal to the household. Weak to belly rubs.</div></div>')
    return wrap("Cerberus", "Say hi to the good boy", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{pup}{tiles("uw-cerb", items, 2, 22)}</div>')

# ---------- 24 Asphodel notice board ----------
def notice_board():
    FL = [("LOST: ONE OBOL", "under a tongue, probably", "If found, return to Charon. He knows it's missing. He always knows.", "#e6d7a8"),
          ("CHOIR TRYOUTS", "Orpheus is judging", "Bring your saddest song. He will cry either way.", ASPH),
          ("HARVEST SWAP", "Isles of the Blessed", "Cronus trades wheat for stories. The older the story, the bigger the sheaf.", GOLD),
          ("LANTERN WALK", "with Melino&euml;", "Help guide the forsaken wandering dead home. Saffron veils provided.", SAF),
          ("RIVER SAFETY", "a reminder", "Do not drink from Lethe unless you mean it. Do not swear on Styx unless you mean it more.", RIV),
          ("VINE TERRACE", "rites tonight", "Dionysus says &quot;casual.&quot; Dionysus has never once meant casual.", IVY)]
    items = [(f'<div style="height:100%;box-sizing:border-box;padding:2cqw;background:{c};color:#1a1420;border-radius:.6cqw;box-shadow:0 1.4cqw 2cqw #000a;text-align:center;">'
              f'<span style="display:block;width:4cqw;height:4cqw;margin:0 auto 1cqw;border-radius:50%;background:{POM};box-shadow:0 .4cqw .6cqw #000;"></span>'
              f'<b style="display:block;font-family:{SERIF};font-size:3.2cqw;">{h}</b><span style="font-size:2.4cqw;font-style:italic;">{s}</span>'
              f'<span style="display:block;margin-top:1.6cqw;font-family:{MONO};font-size:1.9cqw;letter-spacing:.1em;border-top:.3cqw dashed #1a142088;padding-top:1cqw;">TEAR ONE OFF &#9660;</span></div>',
              pnl(lbl(h, c) + p(d), c)) for h, s, d, c in FL]
    board = (f'<div style="max-width:520px;margin:0 auto;padding:10px 8px;border-radius:8px;background:repeating-linear-gradient(45deg,#6b4c36 0 3px,#5b3f2c 3px 7px);border:8px solid #2a1c14;box-shadow:inset 0 0 20px #000,0 8px 18px #000;">{tiles("uw-notice", items, 3, 30)}</div>')
    return wrap("Asphodel Notice Board", "Tear one off &#183; somebody wrote on the back", f'<div style="padding:0 8px;">{board}</div>')

# ---------- 25 Crossroads corkboard + rumor mill ----------
def crossroads():
    PAIRS = [("ZEUS", "HADES", "THE OLD SMEAR", "Zeus spread the disguise tale out of jealousy. Melino&euml; is the true daughter of Hades and Persephone's loving union.", "#9fb4ff", SIL),
             ("DEMETER", "PERSEPHONE", "SIX MONTHS", "A mother's grief, a daughter's sovereignty. Both are real. The equinox is a treaty, not a sentence.", IVY, POM),
             ("ZAGREUS", "DIONYSUS", "SAME SOUL", "Torn apart, reborn. The red string here loops back on itself.", "#c9a7ff", IVY)]
    cork = [(face(f'<b style="font-size:3cqw;color:{a_c};">{a}</b><span style="display:block;width:70%;height:.5cqw;margin:1.4cqw 0;background:#d12a3a;box-shadow:0 0 1.6cqw #d12a3a;"></span><b style="font-size:3cqw;color:{b_c};">{b}</b>', "#d12a3a", "#2a1c14"),
             pnl(lbl(tt, "#ff6b7a") + p(d), "#d12a3a")) for a, b, tt, d, a_c, b_c in PAIRS]
    RUM = ["Somebody saw Hades write her name on the ledger margin. Again. In gold.", "Hecate moved the crossroads two steps left. Nobody noticed but the dogs.",
           "Charon smiled once. Witnesses disagree on the century.", "Thanatos has been taking Fridays off. Coincidence with the calendar? Unclear."]
    rum = [(face(f'<span style="font-size:6cqw;">&#128172;</span><span style="font-size:2.4cqw;color:{MUT};">RUMOR #{i + 1}</span>', "#c9a7ff"), pnl(p(r, IV, True), "#c9a7ff")) for i, r in enumerate(RUM)]
    return wrap("Hecate's Crossroads", "Red string &#183; whispers", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{lbl("Red string = what the myths got wrong", "#ff6b7a")}<div style="height:6px;"></div>{tiles("uw-cork", cork, 3, 24)}<div style="height:12px;"></div>{lbl("The rumor mill &#183; nothing confirmed, everything true", "#c9a7ff")}<div style="height:6px;"></div>{tiles("uw-rumor", rum, 4, 18)}</div>')

# ---------- 26 Ledger gauges ----------
def gauges():
    GA = [("ASPHODEL", "the quiet middle", 72, ASPH, "Most souls. Neither punished nor praised. Rest is not a consolation prize."),
          ("ELYSIUM", "the gold light", 18, GOLD, "Heroes and the quietly good. Rhadamanthus is picky but fair."),
          ("THE WANDERING", "unburied, forsaken", 31, SAF, "Melino&euml; finds them. She leads them, she does not hunt them."),
          ("LETHE QUEUE", "ready to forget", 46, RIV, "A clean slate, freely chosen. Nobody is pushed.")]
    def g(n, s, v, c):
        return (f'<div style="height:100%;box-sizing:border-box;padding:2.4cqw 3cqw;border-radius:2cqw;background:{OB2};border:1px solid {c}66;">'
                f'<div style="display:flex;justify-content:space-between;"><b style="font-size:3cqw;color:{c};letter-spacing:.1em;">{n}</b><b style="font-family:{MONO};font-size:3cqw;">{v}%</b></div>'
                f'<div style="font-size:2.4cqw;color:{MUT};">{s}</div><div style="height:2.4cqw;margin-top:1.6cqw;border-radius:2cqw;background:#000;">'
                f'<div style="width:{v}%;height:100%;border-radius:2cqw;background:linear-gradient(90deg,{c},{IV},{c});background-size:300% 100%;animation:plus-shiny-username 4s linear infinite;"></div></div></div>')
    items = [(g(n, s, v, c), pnl(lbl(n, c) + p(d), c)) for n, s, v, c, d in GA]
    return wrap("Ledger of Souls", "Gauges by meadow of the heart", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{tiles("uw-gauge", items, 2, 20)}</div>')

# ---------- 27 River crawl map ----------
def river_map():
    V = [("&#9973;", "ACHERON DOCK", "Charon's crossing", "Bring an obol. He takes exact change only.", RIV, 4), ("&#128420;", "STYX SHRINE", "oath-river", "Swear here and the gods themselves keep it.", "#8a8fb0", 1),
         ("&#128167;", "COCYTUS POOLS", "the wailing water", "Grief is allowed here. Nobody tells you to cheer up.", "#8a9bb0", 5), ("&#10024;", "PHLEGETHON BANKS", "cleansing fire", "It burns away what you no longer need.", "#d06a3a", 6),
         ("&#127769;", "LETHE SHORE", "forgetting", "One sip, one clean ledger. Choose carefully.", ASPH, 3), ("&#127806;", "ISLES OF THE BLESSED", "Cronus's harvest", "Wheat that never wilts, a lake of azure, an olive-wood seat.", GOLD, 7)]
    items = [(face(em(e, 7) + f'<b style="font-size:2.4cqw;color:{c};letter-spacing:.08em;">{n}</b><span style="font-size:2cqw;color:{MUT};">{s}</span>', c, "#07060a"),
              pnl(lbl(n, c) + hd(s.capitalize(), IV, 4.6) + p(d) + aud(k), c)) for e, n, s, d, c, k in V]
    line = "".join(f'<span style="display:inline-block;width:11px;height:11px;border-radius:50%;background:{OB};border:3px solid {c};vertical-align:middle;"></span><span style="display:inline-block;width:22px;height:3px;background:{c};vertical-align:middle;"></span>' for *_, c, _k in V)
    return wrap("The Five Rivers", "A crawl along the banks", f'<div style="max-width:520px;margin:0 auto;padding:0 8px;"><div style="text-align:center;margin-bottom:10px;">{line}</div>{tiles("uw-rivers", items, 3, 26)}</div>')

# ---------- 28 Symposium menu ----------
def menu():
    DR = [("Nectar of Olympus", "honey, rose, a little lightning", "tastes like a family argument", GOLD), ("The Six Seeds", "pomegranate, black cherry, star anise", "freely chosen, always", POM),
          ("Lethe Spritz", "elderflower, cucumber, forgetting", "you won't remember ordering it", RIV), ("Dionysus Reborn", "dark wine, ivy syrup, fig", "it tears you apart, gently", IVY),
          ("Saffron Veil", "saffron, pear, a whisper of smoke", "Melino&euml;'s, served at twilight", SAF), ("Ambrosia (Friday only)", "reserved for the co-rulers", "do not disturb", ASPH)]
    rows = "".join(f'<div style="padding:8px 4px;border-bottom:1px dashed #ffffff22;"><div style="display:flex;justify-content:space-between;gap:8px;"><b style="font-family:{SERIF};color:{c};">{n}</b><span style="color:{MUT};font-family:{MONO};font-size:.7rem;">1 obol</span></div>'
                   f'<div style="font-size:.8rem;color:{IV};">{i}</div><div style="font-size:.74rem;color:{MUT};font-style:italic;">{d}</div></div>' for n, i, d, c in DR)
    m = (f'<details style="max-width:440px;margin:0 auto;"><summary style="{SUM}"><div style="background:#141015;border:6px solid #3b2a20;border-radius:6px;box-shadow:inset 0 0 0 1px #6b4c36,0 8px 18px #000;padding:14px;text-align:center;">'
         f'<div style="font-family:{SERIF};font-size:1.3rem;color:{GOLD};">The Symposium</div><div style="font-size:.74rem;color:{MUT};">hosted by the House of Hades &#183; tap for the menu</div></div></summary>'
         f'<div style="pointer-events:auto;margin-top:8px;padding:10px 14px;background:#0e0b10;border:1px solid {GOLD}55;border-radius:8px;">{rows}'
         f'<p style="margin:10px 0 0;font-size:.74rem;color:{MUT};text-align:center;">The host serves the guest first. That is xenia.</p></div></details>')
    return wrap("Symposium Menu", "Ambrosia &amp; nectar", f'<div style="padding:0 8px;">{m}</div>')

# ---------- 29 Group chat ----------
def group_chat():
    M = [("Hecate", "torches lit at the crossroads", "#c9a7ff", "l"), ("Dionysus", "who's bringing wine. it's me. I'm bringing wine", IVY, "l"),
         ("Persephone", "Friday is taken. Do not ask what for.", POM, "r"), ("Hades", "Thanatos, cover Friday.", SIL, "l"), ("Melino&euml;", "I'll keep the wandering dead quiet that night &#127769;", SAF, "l"),
         ("Cerberus (via Hades)", "woof woof woof", GOLD, "l"), ("Persephone", "all three of them, good boy", POM, "r")]
    bub = "".join(f'<div style="text-align:{"left" if s == "l" else "right"};margin:6px 0;"><div style="display:inline-block;max-width:78%;text-align:left;background:{"#2a2433" if s == "l" else "#5c1a2e"};color:{IV};border:1px solid {c}55;border-radius:14px;padding:6px 10px;font-size:.8rem;line-height:1.35;">'
                  f'<span style="display:block;font-size:.56rem;letter-spacing:2px;color:{c};">{n.upper()}</span>{x}</div></div>' for n, x, c, s in M)
    box = (f'<div style="max-width:440px;margin:0 auto;padding:12px;border-radius:18px;background:{OB2};border:1px solid {GOLD}44;box-shadow:0 10px 24px #000;">'
           f'<div style="text-align:center;font-size:.74rem;color:{GOLD};letter-spacing:.2em;margin-bottom:8px;">THE HOUSEHOLD &#183; 6 MEMBERS</div>{bub}'
           f'<div style="margin-top:8px;font-size:.7rem;color:{MUT};">Hades is typing<span style="animation:dot 1.2s infinite;">...</span></div></div>')
    return wrap("Household Group Chat", "The Underworld family", f'<div style="padding:0 8px;">{box}</div>')

# ---------- 30 Ferry receipt ----------
def receipt():
    L = [("Crossing, Acheron", "1 obol"), ("Lantern surcharge (night)", "0"), ("Cerberus treat x3", "3 cakes"), ("Pomegranate, 6 seeds", "freely given"), ("Xenia (guest-right)", "included"), ("Plouton's subsidy", "-1 obol")]
    rows = "".join(f'<div style="display:flex;justify-content:space-between;padding:2px 0;"><span>{a}</span><span>{b}</span></div>' for a, b in L)
    r = (f'<details style="max-width:320px;margin:0 auto;"><summary style="{SUM}"><div style="background:#f3ead8;color:#1a1420;font-family:{MONO};padding:14px;text-align:center;border-radius:2px;box-shadow:0 8px 18px #000;">'
         f'<b style="font-size:1rem;letter-spacing:.2em;">CHARON FERRY CO.</b><br><span style="font-size:.7rem;">EST. BEFORE TIME &#183; TAP FOR RECEIPT</span></div></summary>'
         f'<div style="pointer-events:auto;background:#f3ead8;color:#1a1420;font-family:{MONO};font-size:.74rem;padding:10px 14px 16px;border-top:2px dashed #1a142066;box-shadow:0 8px 18px #000;">{rows}'
         f'<div style="border-top:1px dashed #1a1420;margin-top:6px;padding-top:6px;display:flex;justify-content:space-between;"><b>TOTAL</b><b>0 OBOLS</b></div>'
         f'<p style="text-align:center;margin:10px 0 0;">NO REFUNDS ON SOULS<br>THANK YOU FOR CROSSING</p>'
         f'<div style="height:26px;margin-top:8px;background:repeating-linear-gradient(90deg,#1a1420 0 2px,transparent 2px 4px,#1a1420 4px 5px,transparent 5px 8px);"></div></div></details>')
    return wrap("Ferry Receipt", "Proof of crossing", f'<div style="padding:0 8px;">{r}</div>')

FILES = {
    "13-modular-phone/modular-phone.html": modular_phone, "15-ferry-departures-board/ferry-board.html": ferry_board,
    "16-xenia-wristband/wristband.html": wristband, "17-moirai-pull-card/pull-cards.html": pull_cards,
    "18-obol-scratch-ticket/scratch-ticket.html": scratch, "19-underworld-stamp-board/stamp-board.html": stamp_board,
    "20-chthonic-mood-ring/mood-ring.html": mood_ring, "21-treasury-vault-lock/vault-lock.html": vault_lock,
    "22-radio-ticker/ticker.html": ticker, "23-cerberus-pet/cerberus.html": cerberus,
    "24-asphodel-notice-board/notice-board.html": notice_board, "25-crossroads-corkboard/crossroads.html": crossroads,
    "26-ledger-gauges/gauges.html": gauges, "27-five-rivers-map/rivers-map.html": river_map,
    "28-symposium-menu/menu.html": menu, "29-household-group-chat/group-chat.html": group_chat,
    "30-ferry-receipt/receipt.html": receipt,
}
def main():
    for rel, fn in FILES.items():
        p = ROOT / "widgets" / rel; p.parent.mkdir(parents=True, exist_ok=True)
        h = fn(); p.write_text(h, encoding="utf-8"); print(rel, len(h))
if __name__ == "__main__":
    main()
