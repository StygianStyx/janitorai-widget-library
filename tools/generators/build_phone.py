#!/usr/bin/env python3
"""Persephone's Phone: a standalone Locked Phone widget (Hades & Persephone theme). No photo frame attached.
The Aura photo frame is its own widget (widgets/02-aura-photo-frame). Janitor-safe inline CSS only. CC0."""
from pathlib import Path
from html import escape
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tracks import TRACKS as TRACKDATA

NAVY = "#120f18"
NAVY2 = "#1a1622"
INK = "#0b0a0f"
CREAM = "#f3ead8"
CREAM2 = "#e6d7a8"
GOLD = "#d4af37"
RED = "#8b1e3f"
RED2 = "#b8324f"
MUTED = "#9a93a6"
TEXT = "#f7f1e6"
SOFT = "#c9ccd6"
SERIF = "'Playfair Display',Georgia,serif"
SANS = "-apple-system,'Segoe UI',Nunito,sans-serif"
SCRIPT = "Georgia,Times,serif"
SUM = "display:block;list-style:none;cursor:pointer;"
APPS = "user-content-uw-phone-apps"
PHOTO = "user-content-uw-photo"
TRACKS = "user-content-uw-tracks"
MSGS = "user-content-uw-msgs"
ALBUMS = "user-content-uw-albums"
BLINK = "animation:custom-light-off 1s steps(2,end) infinite;"
FLICK = "animation:custom-flicker 2s infinite;"
SHINY = "animation:plus-shiny-username 3s linear infinite;"

# ---- v5 geometry (stacked grid + grid-area:1/1, no position/z-index) ----
# All values are phone-container cqw unless noted. The stage-level layers repeat the phone's own box
# (width:92% of the stage, container-type:inline-size), so 1cqw inside a layer == 1cqw inside the phone.
SCREEN_H = 194        # glass height
SCR_TOP = 2.35        # side btn none at top: metal .85 + black 1.5
SCR_L = 3.25          # side btn .9 + metal .85 + black 1.5
SCR_W = 93.5          # 100 - 2*3.25
STATUS_H = 12
HOMEBAR_H = 8
STAGE_OVER = 4.3478   # (stage width - phone width)/2, in phone cqw = 4% of stage / 0.92
STAGE_W = 108.6957    # stage width in phone cqw
# Negative pull for each photo body: distance from the opened body to the stage top (measured, then fixed).
THUMB_H = 37.5
PHOTO_PULL = {'01': 75.556, '02': 75.556, '03': 75.556, '04': 75.556, '05': 75.556, '06': 75.556, '07': 75.556, '08': 75.556, '09': 75.556}
# v8: the thumbnail grid uses FIXED cqw tracks (never 1fr/auto), so an opened photo's wide body can no longer
# resize the columns and shove the opened thumbnail out past the bezel. PHOTO_DX is the exact distance from each
# thumbnail cell's left edge back to the stage's left edge: STAGE_OVER + SCR_L + 3 (screen padding) + col * pitch.
THUMB_W = 28.1        # (87.5 inner width - 2 * 1.6 gap) / 3
THUMB_GAP = 1.6
_dx0 = STAGE_OVER + SCR_L + 3
PHOTO_DX = {f"{n:02d}": round(_dx0 + ((n - 1) % 3) * (THUMB_W + THUMB_GAP), 3) for n in range(1, 10)}
ROW_PITCH = 20        # v8: 4 rows of 3 icons (12 apps)
PHOTO_BODY_H = round(SCR_TOP + SCREEN_H, 3)   # opened photo viewer = one glass, nothing below it
APP_PULL = {}

ROOT = Path(__file__).resolve().parents[2]
_MAP = {"g01": "05", "g02": "06", "g03": "07", "g04": "01", "g05": "02", "g06": "09", "g07": "10", "g08": "03", "g09": "04", "cover_after": "08"}
_FILES = {"01":"example-01-avatar-hades.png","02":"example-02-avatar-persephone.png","03":"example-03-banner-underworld.png","04":"example-04-banner-spring.png","05":"example-05-portrait-1.png","06":"example-06-portrait-2.png","07":"example-07-portrait-3.png","08":"example-08-phone-wallpaper.png","09":"example-09-album-1.png","10":"example-10-album-2.png","11":"example-11-helper-open.png","12":"example-12-helper-blink.png"}
LOCAL = {k: "../../assets/" + _FILES[n] for k, n in _MAP.items()}
JANITOR = {k: "{{EXAMPLE_%s_URL}}" % n for k, n in _MAP.items()}

TRACKLIST = [(t["title"], t["composer"], t["dur"], t["url"]) for t in TRACKDATA]

PRINTS_META = [
    ("01", "g01", "Vault", "Example 5 &#183; pomegranate &amp; Plouton&#39;s gold"),
    ("02", "g02", "Vault", "Example 6 &#183; asphodel &amp; narcissus by moonlight"),
    ("03", "g03", "Vault", "Example 7 &#183; the lantern and the key"),
    ("04", "g04", "Spring", "Example 1 &#183; the bident sigil"),
    ("05", "g05", "Spring", "Example 2 &#183; pomegranate &amp; narcissus crest"),
    ("06", "g06", "Spring", "Example 9 &#183; lyre &amp; pomegranate"),
    ("07", "g07", "Relics", "Example 10 &#183; album art"),
    ("08", "g08", "Relics", "Example 3 &#183; underworld banner"),
    ("09", "g09", "Relics", "Example 4 &#183; spring banner"),
]


def t(sz=None, w=None, c=None, extra=""):
    s = ""
    if sz is not None:
        s += f"font-size:{sz}cqw;"
    if w is not None:
        s += f"font-weight:{w};"
    if c is not None:
        s += f"color:{c};"
    return s + extra


def img(src, alt, extra=""):
    return (
        f'<img src="{src}" alt="{alt}" style="display:block;width:100%;max-width:100%;'
        f'height:auto;margin:0;border:0;{extra}">'
    )


class Builder:
    def __init__(self, sources):
        self.src = sources

    def src_of(self, key):
        return self.src[key]


    def photo_thumb(self, key, nid, alt, open_photo=None):
        """Thumb in the Photos grid. Open: the photo fills the phone glass (full screen inside the phone).
        Tap the open photo again to close. Nothing is cast anywhere: the Aura frame is a separate widget.
        No absolute panels: the Photos app is a stage-level layer, so an opened photo body is pulled up with a
        negative margin to the top of the stage and paints the viewer over the glass with fixed cqw offsets.
        All cqw here are phone-container cqw (the layer copies the phone box).
        """
        cap = alt
        for meta in PRINTS_META:
            if meta[0] == nid:
                cap = meta[3]
                break
        src = self.src_of(key)
        opened = " open" if open_photo == nid else ""
        fit = (
            f'<img src="{src}" alt="{cap}" style="display:block;width:auto;height:auto;max-width:100%;'
            f'max-height:100%;margin:0;border:0;">'
        )
        viewer = (
            f'<div style="height:{SCREEN_H}cqw;box-sizing:border-box;margin-left:{SCR_L + STAGE_OVER}cqw;width:{SCR_W}cqw;'
            f'border-radius:10.4cqw;overflow:hidden;background:#000;display:flex;align-items:center;'
            f'justify-content:center;pointer-events:auto;">{fit}</div>'
        )
        pull = PHOTO_PULL[nid]
        return (
            f'<details name="{PHOTO}" id="user-content-uw-photo-{nid}"{opened} style="margin:0;padding:0;border:0;width:{THUMB_W}cqw;min-width:0;">'
            f'<summary style="{SUM}height:{THUMB_H}cqw;box-sizing:border-box;border-radius:1.6cqw;overflow:hidden;border:1px solid {GOLD}55;background:#000;">'
            f'{img(src, cap)}</summary>'
            f'<details name="{PHOTO}" style="margin:0;padding:0;border:0;">'
            f'<summary style="{SUM}">'
            f'<div style="margin-top:-{pull}cqw;margin-left:-{PHOTO_DX[nid]}cqw;width:{STAGE_W}cqw;padding-top:{SCR_TOP}cqw;margin-bottom:-{PHOTO_BODY_H}cqw;box-sizing:border-box;opacity:.999;pointer-events:none;">{viewer}</div>'
            f'</summary></details></details>'
        )

    def status_bar(self):
        # iOS-like: time | Dynamic Island | signal, wifi, battery 8% (red)
        sig = "".join(
            f'<i style="display:block;width:.85cqw;height:{h}%;border-radius:.3cqw;background:{CREAM};"></i>'
            for h in (35, 55, 75, 100)
        )
        wifi = (
            f'<span style="display:flex;flex-direction:column;align-items:center;gap:.28cqw;width:4.6cqw;">'
            f'<i style="display:block;width:4.6cqw;height:2.1cqw;box-sizing:border-box;border:.5cqw solid {CREAM};border-bottom:0;border-radius:4cqw 4cqw 0 0;"></i>'
            f'<i style="display:block;width:2.9cqw;height:1.3cqw;box-sizing:border-box;border:.5cqw solid {CREAM};border-bottom:0;border-radius:3cqw 3cqw 0 0;margin-top:-.8cqw;"></i>'
            f'<i style="display:block;width:1cqw;height:1cqw;border-radius:50%;background:{CREAM};margin-top:.1cqw;"></i></span>'
        )
        island = (
            f'<div style="display:flex;align-items:center;justify-content:space-between;width:26cqw;height:7.4cqw;'
            f'padding:0 2.2cqw;box-sizing:border-box;border-radius:4cqw;background:#000;'
            f'box-shadow:inset 0 0 0 .2cqw #1c1c24,0 0 0 .15cqw #0006;">'
            f'<i style="display:block;width:3.4cqw;height:1.5cqw;border-radius:1cqw;background:#0b0b12;box-shadow:inset 0 0 .5cqw #222;"></i>'
            f'<i style="display:block;width:3.2cqw;height:3.2cqw;border-radius:50%;background:radial-gradient(circle at 35% 35%,#3a4a78,#0a0d18 55%,#000);'
            f'box-shadow:0 0 0 .4cqw #11131c,0 0 1cqw #1b2a55;"></i></div>'
        )
        batt = (
            f'<span style="display:flex;align-items:center;gap:.35cqw;">'
            f'<span style="display:block;width:6.6cqw;height:3.2cqw;padding:.38cqw;box-sizing:border-box;border:.3cqw solid {CREAM}99;border-radius:1cqw;">'
            f'<i style="display:block;width:8%;min-width:.8cqw;height:100%;border-radius:.4cqw;background:{RED2};{FLICK}"></i></span>'
            f'<i style="display:block;width:.5cqw;height:1.4cqw;border-radius:0 .4cqw .4cqw 0;background:{CREAM}99;"></i></span>'
        )
        return (
            f'<div style="display:flex;align-items:center;justify-content:space-between;padding:2.8cqw 6.4cqw 1.8cqw;{t(3.7, 700, CREAM)}">'
            f'<div style="flex:1 1 0;">9<span style="{BLINK}animation-duration:2s;">:</span>41</div>'
            f'{island}'
            f'<div style="flex:1 1 0;display:flex;align-items:center;justify-content:flex-end;gap:1.5cqw;">'
            f'<span style="display:flex;align-items:flex-end;gap:.4cqw;height:3cqw;">{sig}</span>{wifi}{batt}'
            f'<b style="{t(2.6, 700, RED2)}">8%</b></div></div>'
        )


    def home_widgets(self):
        def note(app, when, body, c=GOLD):
            return (
                f'<div style="margin:0 0 1.5cqw;padding:1.7cqw 3cqw;border-radius:3.4cqw;'
                f'background:#0b0a0fcc;border:1px solid {GOLD}33;box-shadow:0 .6cqw 1.6cqw #0006;">'
                f'<b style="{t(2.4, 700, MUTED)}letter-spacing:.12em;text-transform:uppercase;">'
                f'<span style="color:{c};">{app}</span> &#183; {when}</b>'
                f'<div style="margin-top:.4cqw;{t(2.9, 400, CREAM)}">{body}</div></div>'
            )
        R, TOP, GAP = ROW_PITCH, 2, 1
        ring = (
            f'<span style="display:inline-block;width:8cqw;height:8cqw;line-height:7cqw;box-sizing:border-box;'
            f'border:.8cqw solid {GOLD};border-radius:50%;text-align:center;font-family:{SERIF};font-style:italic;'
            f'{t(3.6, 700, CREAM)}box-shadow:0 0 1.6cqw {GOLD}66,inset 0 0 1cqw {GOLD}44;">P</span>'
        )
        return (
            f'<div style="grid-area:1/1;pointer-events:none;overflow:hidden;box-sizing:border-box;'
            f'padding:{TOP + 4 * R + GAP}cqw 4cqw 2cqw;">'
            f'<div style="padding:2cqw 3cqw;margin:0 0 1.8cqw;border-radius:4.4cqw;background:#ffffff10;'
            f'border:1px solid {GOLD}40;text-align:center;box-shadow:0 1cqw 3cqw #0007;">'
            f'<div style="display:flex;align-items:center;justify-content:center;gap:2cqw;">{ring}'
            f'<div style="{t(2.5, 700, GOLD)}letter-spacing:.16em;text-transform:uppercase;">'
            f'Dread Queen &#183; Spring &#183; Underworld</div></div>'
            f'<div style="margin:.2cqw 0;{t(11, 300, CREAM)}line-height:1;letter-spacing:-.04em;">9:41</div>'
            f'<div style="font-family:{SERIF};font-style:italic;{t(3.6, 400, CREAM2)}">'
            f'Queen below, spring above.</div></div>'
            + note("Messages", "now", "Hades: Your basalt seat is dusted. Come when ready.", RED2)
            + note("Calendar", "tonight", "Spring equinox: Despoina ascends at dawn.")
            + note("Notes", "draft", "Six seeds counted. The household is in order.", "#5fb08a")
            + "</div>"
        )


    def wallpaper(self):
        dust = ",".join(
            f"radial-gradient(circle at {x}% {y}%,#d4af37{a} 0,#d4af37{a} {r}cqw,transparent {r + .5}cqw)"
            for x, y, r, a in [
                (12, 8, .5, "66"), (30, 14, .35, "55"), (52, 6, .6, "44"), (74, 12, .4, "66"), (90, 20, .55, "44"),
                (8, 30, .4, "44"), (24, 44, .6, "33"), (46, 36, .35, "55"), (66, 40, .5, "44"), (86, 48, .35, "55"),
                (16, 62, .55, "33"), (38, 70, .35, "55"), (60, 66, .6, "33"), (80, 74, .4, "55"), (94, 86, .55, "44"),
            ]
        )
        wash = (
            f"radial-gradient(circle at 18% 6%,{RED}44,transparent 46%),"
            f"radial-gradient(circle at 92% 92%,#2e6f5244,transparent 50%),"
            f"linear-gradient(180deg,#0b0a0fd0,#0b0a0fb8 55%,#0b0a0fe0)"
        )
        return (
            f'<div style="grid-area:1/1;pointer-events:none;overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr);">'
            f'<img src="{self.src_of("cover_after")}" alt="" style="grid-area:1/1;display:block;width:117%;max-width:none;height:auto;margin:0 0 0 -8.5%;border:0;">'
            f'<div style="grid-area:1/1;background:{dust},{wash};"></div></div>'
        )


    def app_layer(self, i, label, glyph, grad, inner, badge="", open_app=False, scroll=True, bg=None):
        """Stage-level app layer (outside the clipped glass so an opened photo can cover the whole screen).
        Summary = icon placed by margins; open body pulled up to the glass top with a negative margin.
        opacity:.999 makes the body a stacking context so it paints over the other icons."""
        R, TOP = ROW_PITCH, 2
        r, col = divmod(i, 3)
        bdg = ""
        if badge:
            bdg = (
                f'<b style="display:inline-block;vertical-align:top;margin-left:-2.6cqw;padding:.55cqw 1.2cqw;'
                f'border-radius:3cqw;background:{RED2};box-shadow:0 0 0 .3cqw {INK},0 .4cqw 1cqw #0008;{t(2.3, 800, "#fff")}line-height:1;">{badge}</b>'
            )
        icon = (
            f'<span style="display:inline-block;width:13.5cqw;height:13.5cqw;line-height:13.5cqw;border-radius:3.1cqw;'
            f'background:linear-gradient(180deg,{grad});'
            f'box-shadow:inset 0 .2cqw .3cqw #ffffff77,inset 0 -.5cqw .8cqw #0003,0 0 0 .15cqw #0006,0 .8cqw 1.8cqw #000a;{t(7)}">{glyph}</span>'
        )
        opened = " open" if open_app else ""
        fill = bg if bg is not None else INK
        icon_top = SCR_TOP + STATUS_H + TOP + r * R + 2
        icon_left = SCR_L + col * SCR_W / 3
        pull = APP_PULL.get(label)
        if pull is None:
            pull = round(icon_top + (R - 2), 3)
        if label == "Photos":
            # Body spans the stage width so an opened photo can paint over the whole glass.
            body_box = (
                f'<div style="margin-top:-{pull}cqw;margin-left:-{STAGE_OVER}cqw;width:{STAGE_W}cqw;'
                f'opacity:.999;pointer-events:none;">'
                f'<div style="margin-left:{STAGE_OVER + SCR_L}cqw;margin-top:{SCR_TOP}cqw;width:{SCR_W}cqw;height:{SCREEN_H}cqw;'
                f'box-sizing:border-box;border-radius:10.4cqw;padding:{STATUS_H}cqw 3cqw {HOMEBAR_H}cqw;'
                f'pointer-events:auto;background:{fill};">'
                f'<div style="margin:-{STATUS_H}cqw -3cqw 0;pointer-events:none;">{self.status_bar()}</div>{inner}</div></div>'
            )
        else:
            body_box = (
                f'<div style="margin-top:-{pull}cqw;margin-left:{SCR_L}cqw;width:{SCR_W}cqw;height:{SCREEN_H}cqw;'
                f'box-sizing:border-box;overflow:hidden;border-radius:10.4cqw;padding:{STATUS_H}cqw 3cqw {HOMEBAR_H}cqw;'
                f'opacity:.999;pointer-events:auto;background:{fill};">'
                f'<div style="margin:-{STATUS_H}cqw -3cqw 0;pointer-events:none;">{self.status_bar()}</div>{inner}</div>'
            )
        return (
            f'<div style="grid-area:1/1;pointer-events:none;">'
            f'<div style="container-type:inline-size;width:92%;margin:0 auto;">'
            f'<details name="{APPS}"{opened}>'
            f'<summary style="{SUM}width:{SCR_W / 3:.3f}cqw;height:{R - 2}cqw;'
            f'margin:{icon_top:.3f}cqw 0 0 {icon_left:.3f}cqw;'
            f'text-align:center;pointer-events:auto;">'
            f'{icon}{bdg}'
            f'<b style="display:block;margin-top:1.2cqw;{t(2.6, 600, CREAM)}text-shadow:0 .2cqw .6cqw #000c;">{label}</b></summary>'
            f'{body_box}</details></div></div>'
        )

    def head(self, title, right=""):
        r = f'<b style="{t(2.6, 700, GOLD)}">{right}</b>' if right else ""
        return (
            f'<div style="display:flex;align-items:flex-end;justify-content:space-between;padding:0 1cqw 2.4cqw;">'
            f'<b style="font-family:{SERIF};{t(5.6, 700, CREAM)}">{title}</b>{r}</div>'
        )

    def photos(self, open_album=None, open_photo=None):
        def grid(*cells):
            return (f'<div style="display:grid;grid-template-columns:{THUMB_W}cqw {THUMB_W}cqw {THUMB_W}cqw;gap:{THUMB_GAP}cqw;'
                    f'justify-content:start;align-items:start;">{"".join(cells)}</div>')
        tip = (f'<p style="margin:2cqw 0 0;{t(2.6, 400, MUTED)}font-style:italic;">'
               f'Tap a photo to open it full screen in the phone. Tap it again to close.</p>')
        a = grid(self.photo_thumb("g01", "01", "Example 5", open_photo), self.photo_thumb("g02", "02", "Example 6", open_photo), self.photo_thumb("g03", "03", "Example 7", open_photo)) + tip
        b = grid(self.photo_thumb("g04", "04", "Example 1", open_photo), self.photo_thumb("g05", "05", "Example 2", open_photo), self.photo_thumb("g06", "06", "Example 9", open_photo)) + tip
        c = grid(self.photo_thumb("g07", "07", "Example 10", open_photo), self.photo_thumb("g08", "08", "Example 3", open_photo), self.photo_thumb("g09", "09", "Example 4", open_photo)) + tip
        tabs = self._tabs(ALBUMS, [("Vault", a), ("Spring", b), ("Relics", c)], open_label=open_album)
        return self.head("Photos", "9") + tabs


    def _tabs(self, group, items, open_label=None):
        n = len(items)
        w = 100 / n
        out = ['<div style="display:grid;grid-template-columns:minmax(0,1fr);">']
        for i, (lab, inner) in enumerate(items):
            opened = " open" if (lab == open_label if open_label else i == 0) else ""
            out.append(
                f'<div style="grid-area:1/1;pointer-events:none;"><details name="{group}"{opened}>'
                f'<summary style="{SUM}width:{w:g}%;margin-left:{i * w:g}%;height:10.6cqw;line-height:10.6cqw;box-sizing:border-box;text-align:center;'
                f'pointer-events:auto;border-bottom:2px solid {GOLD}44;{t(3.1, 700, CREAM)}">{lab}</summary>'
                f'<div style="pointer-events:auto;padding-top:2cqw;">'
                f'<i style="display:block;width:{w:g}%;height:.7cqw;margin:-2cqw 0 2.4cqw {i * w:g}%;'
                f'background:{RED};"></i>{inner}</div></details></div>'
            )
        out.append("</div>")
        return "".join(out)

    def messages(self):
        def bub(text, me=False):
            bg = RED if me else "#22202b"
            align = "flex-end" if me else "flex-start"
            return (f'<span style="align-self:{align};max-width:82%;padding:1.6cqw 2.8cqw;border-radius:3.6cqw;'
                    f'background:{bg};{t(3.05, 400, CREAM)}">{text}</span>')
        def stamp(s):
            return f'<b style="align-self:center;{t(2.3, 700, MUTED)}letter-spacing:.1em;text-transform:uppercase;">{s}</b>'
        def thread(rows):
            return f'<div style="display:flex;flex-direction:column;gap:1.3cqw;">{rows}</div>'
        one = thread(stamp("Hades &#183; 9:12 PM") + bub("Your basalt seat is dusted. The Great Hall is lit.") + bub("On my way. Ask first, as always.", True) + bub("Always. I take nothing that is not freely yielded."))
        two = thread(stamp("Dionysus (Zagreus) &#183; yesterday") + bub("Rebirth rites at the vine terrace tonight. Bring the mysteries.") + bub("Save me a cup of pomegranate wine.", True))
        three = thread(stamp("Melino&euml; &#183; Monday") + bub("The wandering dead are quiet. The crossroads hold.") + bub("Thank you, little twilight. Keep the lantern lit.", True) + bub("Yet madness may also be mercy when the body's debt is too cruel. I stayed with the dying tonight.") + bub("The saffron veil is finished. The Moirai send word.") + stamp("Read"))
        four = thread(stamp("Hecate &#183; Sunday") + bub("Torches are lit at the crossroads.") + bub("Light the long road home.", True))
        five = thread(stamp("Styx &#183; Sunday") + bub("Do you still remember the Meadow of Enna? You swore the narcissus was following you.") + bub("It was. Gaia&#39;s flowers have no manners. I still laugh about it.", True) + bub("You were so serious. I swore an oath on the river that I would never tell anyone. I only told the whole house."))
        return self.head("Messages", "5") + self._tabs(MSGS, [("Hades", one), ("Styx", five), ("Melino&euml;", three), ("Dionysus", two), ("Hecate", four)])


    def notes(self):
        def card(title, body, c=GOLD):
            return (f'<div style="padding:3cqw;border-radius:3.4cqw;background:#16131c;border:1px solid {c}44;margin:0 0 2.4cqw;">'
                    f'<div style="{t(2.4, 700, c)}letter-spacing:.16em;text-transform:uppercase;margin-bottom:1cqw;">{title}</div>{body}</div>')
        return (self.head("Notes", "3")
            + card("Pomegranate ledger", f'<p style="margin:0;font-family:{SERIF};font-style:italic;{t(3.3, 400, CREAM)}">Six seeds, six months. A handwritten-feeling note: swap in a letter, a list, or a secret your character keeps.</p>')
            + card("The household", f'<p style="margin:0;{t(3.05, 400, CREAM)}">Thanatos at the gate, Hypnos on the stair, Nyx at the veil, Cerberus at the threshold: blood remembers blood. Notes scroll inside the locked screen, so long text never stretches the phone.</p>', "#5fb08a")
            + card("Vault checklist", f'<p style="margin:0;{t(3.0, 400, SOFT)}">Gold &#183; silver &#183; garnet &#183; obsidian.</p>', RED2))


    def music(self, open_track=None):
        """Spotify Premium mobile (v9). Fixed header + a scroll list of 18 rows + a fixed credit footer, all inside a
        box whose height is locked to the glass (194cqw), so the phone can never grow. Each row is its own
        exclusive details (name=TRACKS): tapping a row expands the real <audio> player directly under it inside the
        scroll area. The only scroller is the list (overflow-y:auto)."""
        sp_bg, sp_card, sp_green, sp_hi, sp_muted, sp_white = "#121212", "#181818", "#1DB954", "#1ED760", "#b3b3b3", "#ffffff"
        total = 0
        for _title, _artist, dur, _url in TRACKLIST:
            if ":" not in dur:
                continue
            m, sec = dur.split(":")
            total += int(m) * 60 + int(sec)
        mins = total // 60
        HEAD, FOOT = 13, 11
        ROW_H = 8.2
        LIST_H = SCREEN_H - STATUS_H - HOMEBAR_H - HEAD - FOOT   # scroll region height (cqw)

        def tile(sz, glyph_sz):
            return (
                f'<div style="flex:0 0 {sz}cqw;width:{sz}cqw;height:{sz}cqw;border-radius:1.2cqw;'
                f'background:linear-gradient(135deg,{sp_green},#0a3d1e 58%,#121212);'
                f'box-shadow:0 .6cqw 2cqw #000a;text-align:center;">'
                f'<span style="display:block;padding-top:{sz * 0.22:.2f}cqw;font-size:{glyph_sz}cqw;line-height:1;color:{sp_white};">&#10084;</span></div>'
            )

        def now_playing(title, artist, dur, url):
            return (
                f'<div style="margin:0 0 1.6cqw;padding:2cqw;border-radius:2cqw;background:{sp_card};'
                f'border:.2cqw solid {sp_green}66;box-shadow:0 0 0 .3cqw #0006;pointer-events:auto;">'
                f'<div style="display:flex;align-items:center;gap:2cqw;">{tile(13, 6.4)}'
                f'<div style="min-width:0;flex:1 1 0;">'
                f'<b style="display:block;font-size:2.2cqw;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:{sp_hi};">Now playing</b>'
                f'<div style="margin-top:.5cqw;font-size:3cqw;font-weight:700;line-height:1.15;color:{sp_white};">{escape(title)}</div>'
                f'<div style="margin-top:.3cqw;font-size:2.2cqw;line-height:1.15;color:{sp_muted};">{escape(artist)}{(' &#183; ' + escape(dur)) if ':' in dur else ''}</div></div></div>'
                f'<audio controls preload="none" src="{url}" style="display:block;width:100%;margin-top:10px;pointer-events:auto;"></audio>'
                f'</div>'
            )

        banner = (
            f'<div style="display:flex;align-items:center;gap:2.4cqw;height:19cqw;box-sizing:border-box;padding:1.5cqw 0;">'
            f'{tile(16, 8)}'
            f'<div style="min-width:0;"><div style="font-size:3cqw;font-weight:700;line-height:1.2;color:{sp_white};">Underworld Mix</div>'
            f'<div style="margin-top:.6cqw;font-size:2.2cqw;line-height:1.3;color:{sp_muted};">Tap a song to play.</div></div></div>'
        )
        rows = []
        for i, (title, artist, dur, url) in enumerate(TRACKLIST, 1):
            picked = open_track in (i, title)
            opened = " open" if picked else ""
            title_c = sp_hi if picked else sp_white
            idx = (
                f'<span style="display:block;text-align:center;font-size:2.5cqw;font-weight:700;color:{sp_green};">&#9835;</span>'
                if picked else
                f'<span style="display:block;text-align:center;font-size:2.5cqw;color:{sp_muted};">{i}</span>'
            )
            rows.append(
                f'<details name="{TRACKS}"{opened}>'
                f'<summary aria-label="{escape(title)}" style="list-style:none;cursor:pointer;display:grid;'
                f'grid-template-columns:5cqw minmax(0,1fr) 7.5cqw;align-items:center;column-gap:1.4cqw;'
                f'height:{ROW_H}cqw;box-sizing:border-box;overflow:hidden;border-bottom:1px solid #ffffff10;pointer-events:auto;">'
                f'{idx}'
                f'<span style="display:block;min-width:0;">'
                f'<b style="display:block;font-size:2.55cqw;font-weight:700;line-height:1.2;color:{title_c};overflow:hidden;white-space:nowrap;text-overflow:ellipsis;">{escape(title)}</b>'
                f'<span style="display:block;font-size:2cqw;font-weight:400;line-height:1.2;color:{sp_muted};overflow:hidden;white-space:nowrap;text-overflow:ellipsis;">{escape(artist)}</span></span>'
                f'<b style="display:block;font-size:2.1cqw;font-weight:400;color:{sp_muted};text-align:right;">{dur}</b></summary>'
                f'<div style="padding:1.4cqw 0 0;">{now_playing(title, artist, dur, url)}</div>'
                f'</details>'
            )
        head = (
            f'<div style="height:{HEAD}cqw;box-sizing:border-box;overflow:hidden;">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;padding:0 0 1cqw;">'
            f'<b style="font-size:4.2cqw;font-weight:700;color:{sp_white};">Underworld Mix</b>'
            f'<span style="padding:.45cqw 1.6cqw;border-radius:2cqw;border:.28cqw solid {sp_green};'
            f'font-size:1.8cqw;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{sp_hi};">Premium</span></div>'
            f'<div style="font-size:2.2cqw;color:{sp_muted};">Hades &amp; Persephone &#183; {len(TRACKLIST)} songs, {mins}+ min</div></div>'
        )
        foot = (
            f'<div style="height:{FOOT}cqw;box-sizing:border-box;overflow:hidden;padding-top:1.6cqw;font-size:1.9cqw;line-height:1.3;color:{sp_muted};">'
            f'Public-domain, CC0 and CC BY recordings. Credits in the repo README (Clair de Lune: Laurens Goedhart, CC BY; Prelude Op. 28 No. 4: Ivan Ilić, CC BY 3.0). Swap in your own audio. '
            f'</div>'
        )
        scroll = (
            f'<div style="height:{LIST_H}cqw;box-sizing:border-box;overflow-y:auto;overflow-x:hidden;'
            f'scrollbar-width:thin;scrollbar-color:#535353 transparent;pointer-events:auto;">'
            f'{banner}{"".join(rows)}<div style="height:6cqw;"></div></div>'
        )
        return (
            f'<div style="margin:-{STATUS_H}cqw -3cqw -{HOMEBAR_H}cqw;padding:{STATUS_H}cqw 3cqw {HOMEBAR_H}cqw;'
            f'height:{SCREEN_H}cqw;box-sizing:border-box;overflow:hidden;'
            f'background:linear-gradient(180deg,{sp_green} 0,#0d5c2e 11cqw,{sp_bg} 22cqw,{sp_bg} 100%);color:{sp_white};">'
            f'{head}{scroll}{foot}</div>'
        )

    def calendar(self):
        def ev(day, mon, title, sub, accent=GOLD):
            return (f'<div style="display:flex;gap:2.4cqw;padding:2.2cqw 0;border-bottom:1px solid {CREAM}14;">'
                    f'<div style="width:14cqw;text-align:center;"><b style="display:block;{t(5.2, 700, accent)}line-height:1;">{day}</b>'
                    f'<span style="{t(2.3, 700, MUTED)}letter-spacing:.12em;text-transform:uppercase;">{mon}</span></div>'
                    f'<div><b style="display:block;{t(3.2, 700, CREAM)}">{title}</b><span style="{t(2.7, 400, SOFT)}">{sub}</span></div></div>')
        return (self.head("Calendar", "Mar") + ev("20", "Mar", "Spring equinox", "The meadow wakes. Despoina ascends.", RED2)
            + ev("21", "Mar", "Festival of Mysteries", "Example event. Dionysus hosts the rebirth rites.") + ev("01", "Apr", "Vault audit", "Example event. Plouton counts the gems and gold.") + ev("13", "Dec", "Ambrosia in bed with Hades", "Example event. Do not disturb. Thanatos guards the door.", RED2) + ev("14", "Dec", "Cerberus walk", "Example event. Hades insists on carrying the leash.")
            + ev("22", "Sep", "Autumn equinox", "The descent. Recognition. Cerberus bows.", "#5fb08a"))


    def never_settle(self):
        def row(who, text, when):
            return (f'<div style="padding:2cqw 0;border-bottom:1px solid {CREAM}14;"><div style="display:flex;justify-content:space-between;">'
                    f'<b style="{t(3.0, 700, CREAM)}">{who}</b><span style="{t(2.3, 400, MUTED)}">{when}</span></div>'
                    f'<div style="{t(2.9, 400, SOFT)}margin-top:.4cqw;">{text}</div></div>')
        return (self.head("Oracle", "Feed")
            + f'<div style="padding:2cqw 2.4cqw;margin:0 0 2cqw;border-radius:3cqw;background:{GOLD}18;border:1px solid {GOLD}55;{t(2.7, 700, GOLD)}">Pinned: the Oracle feed. An example social or group-chat feed.</div>'
            + row("Hermes", "Word from above: the meadow is waking early this year.", "2h") + row("Nyx", "Dusk is gentle tonight. Rest, house of Aïdes.", "1h") + row("Persephone", "Two seats, two offices. The house stands.", "now"))


    def bank(self):
        def line(lab, amt, sub="", good=False):
            c = "#7dcea0" if good else CREAM
            return (f'<div style="display:flex;justify-content:space-between;padding:2.2cqw 0;border-bottom:1px solid {CREAM}14;">'
                    f'<div><b style="display:block;{t(3.1, 600, CREAM)}">{lab}</b>' + (f'<span style="{t(2.5, 400, MUTED)}">{sub}</span>' if sub else "")
                    + f'</div><b style="{t(3.2, 700, c)}">{amt}</b></div>')
        return (self.head("Treasury", "Vault")
            + f'<div style="padding:3cqw;margin:0 0 2.4cqw;border-radius:3.4cqw;background:#16131c;border:1px solid {GOLD}55;text-align:center;">'
            f'<div style="{t(2.4, 700, GOLD)}letter-spacing:.16em;text-transform:uppercase;">Balance</div>'
            f'<div style="font-family:{SERIF};{t(9, 500, CREAM)}line-height:1.1;margin:.6cqw 0;">&#9670; 1,000</div>'
            f'<div style="{t(2.6, 400, MUTED)}">Pluto&#39;s vaults. An example banking or inventory app.</div></div>'
            + line("Gold ingots", "+250", "Tribute from the deep veins", True) + line("Silver of the river", "-80", "Spent on the Festival of Mysteries") + line("Garnet seeds", "x6", "Kept in the crystal bowl"))


    def sober(self):
        return (self.head("Seasons", "Spring")
            + f'<div style="padding:4cqw 3cqw;margin:0 0 2.4cqw;border-radius:50% / 8%;text-align:center;background:radial-gradient(circle at 50% 30%, #2e6f5255, {INK});border:1px solid {GOLD}55;">'
            f'<div style="{t(2.4, 700, GOLD)}letter-spacing:.2em;text-transform:uppercase;">Counter example</div>'
            f'<div style="font-family:{SERIF};{t(14, 500, CREAM)}line-height:1;margin:.8cqw 0;">6</div>'
            f'<div style="{t(3.2, 400, CREAM2)}">months above &#183; six below</div></div>'
            + f'<p style="{t(2.8, 400, SOFT)}margin:0;">Use this app for a streak, countdown, or mood tracker.</p>')


    def settings(self):
        def row(lab, right, sub=""):
            return (f'<div style="padding:2.2cqw 0;border-bottom:1px solid {CREAM}14;"><div style="display:flex;justify-content:space-between;gap:2cqw;">'
                    f'<b style="{t(3.15, 600, CREAM)}">{lab}</b><span style="{t(3.0, 400, GOLD)}">{right}</span></div>'
                    + (f'<div style="{t(2.5, 400, MUTED)}">{sub}</div>' if sub else "") + "</div>")
        return (self.head("Settings", "About") + row("Name", "Persephone (Despoina)", "Dread Queen. Sovereign equal of Hades.")
            + row("Home", "The Underworld", "An oikos of mineral fire, gemstone veins and asphodel.")
            + row("Household", "Hades, Dionysus, Melinoë", "Cerberus keeps the threshold.") + row("Wallpaper", "Example 8", "Swap in your own 9:16 image.")
            + row("Theme", "Obsidian &amp; Gold", "Hades &amp; Persephone palette."))


    # ------------------------------------------------------------------ v8 profile apps
    def _card(self, title, body, accent=GOLD, border=None, mb=2.2):
        bd = border if border is not None else f"{GOLD}33"
        return (
            f'<div style="padding:2.6cqw 3cqw;border-radius:3.4cqw;background:#1a2438;border:1px solid {bd};margin:0 0 {mb}cqw;">'
            f'<div style="{t(2.3, 700, accent)}letter-spacing:.16em;text-transform:uppercase;margin-bottom:.9cqw;">{title}</div>'
            f'{body}</div>'
        )

    def _p(self, text, c=CREAM, sz=2.85, mb=1.1, extra=""):
        return f'<p style="margin:0 0 {mb}cqw;{t(sz, 400, c)}{extra}">{text}</p>'

    def _kv(self, label, value, last=False):
        bd = "" if last else f"border-bottom:1px solid {CREAM}14;"
        return (
            f'<div style="display:grid;grid-template-columns:16cqw minmax(0,1fr);gap:2.4cqw;padding:1.3cqw 0;{bd}{t(2.8, 400, CREAM)}">'
            f'<b style="{t(2.35, 700, GOLD)}letter-spacing:.05em;text-transform:uppercase;">{label}</b>'
            f'<span>{value}</span></div>'
        )

    def _pills(self, words, c=CREAM2, bg=None):
        # v8: plain comma-separated run (no per-word pill boxes) keeps the HTML small.
        return f'<p style="margin:0;{t(2.7, 600, c)}line-height:1.5;">' + " &#183; ".join(words) + "</p>"

    def profile_app(self):
        about = (self._card("Contact", self._kv("Name", "Persephone") + self._kv("Age", "Adult (21+)") + self._kv("Role", "Dread Queen, sovereign equal of Hades.") + self._kv("Lives", "The Underworld, an oikos of gemstone and asphodel.", last=True))
            + self._card("The premise", self._p("Queen-right is older than the king: a basalt seat already waits beside his obsidian-and-gold throne. Two or three sentences set up the scene; keep spoilers in the private definition.", mb=0), RED2, f"{RED}55", mb=0))
        look = self._card("Appearance", self._kv("Build", "Tall, regal") + self._kv("Hair", "Dark waves, asphodel and gold") + self._kv("Eyes", "Garnet red") + self._kv("Wearing", "Obsidian gown, gold thread", last=True), mb=0)
        voice = self._card("Voice", self._p("Calm, low and sovereign. Warm as spring when she chooses.", mb=1.4) + f'<div style="font-family:{SERIF};font-style:italic;{t(3.0, 400, CREAM2)}line-height:1.45;">&#8220;No sun commands here, yet nothing withers without purpose.&#8221;<br>&#8220;Spring is mine to give. The dark is mine to keep.&#8221;</div>', mb=0)
        likes = self._card("Likes", self._pills(["pomegranates", "spring rain", "old gold", "quiet halls"]), GOLD, f"{GOLD}33", mb=1.6) + self._card("Dislikes", self._pills(["being decided for", "locked doors", "withered altars"], c=SOFT), RED2, f"{RED}44", mb=0)
        return self.head("Profile", "Contact") + self._tabs("user-content-uw-profile", [("About", about), ("Look", look), ("Voice", voice), ("Likes", likes)])


    def openers(self):
        titles = [("The Meadow at Dawn", "equinox &#183; above"), ("The Descent", "dusk &#183; the chariot"), ("Recognition", "night &#183; Asphodel"),
                  ("The Basalt Seat", "evening &#183; the throne room"), ("River Styx at Dusk", "dusk &#183; Charon&#39;s ferry"), ("Melino&euml;&#39;s Crossroads", "twilight &#183; below"),
                  ("The Ascent", "dawn &#183; the stair"), ("The Vault of Plouton", "night &#183; gold and gems"), ("Festival of Mysteries", "evening &#183; the vine terrace")]
        rows = [(str(i), ti, wh, "One-line teaser for this greeting.") for i, (ti, wh) in enumerate(titles, 1)]
        rows.append(("10", "Your Own Scene", "Open-ended", "The player chooses when, where and who they are."))
        out = []
        for n, title, when, tease in rows:
            c = GOLD if n == "10" else RED2
            out.append(f'<div style="display:flex;gap:2.2cqw;padding:1.5cqw 0;border-bottom:1px solid {CREAM}14;">'
                f'<b style="flex:0 0 6.4cqw;height:6.4cqw;line-height:6.4cqw;box-sizing:border-box;border-radius:50%;text-align:center;border:1px solid {c}99;background:{c}22;{t(2.7, 700, c)}">{n}</b>'
                f'<div style="flex:1 1 0;min-width:0;"><div style="display:flex;justify-content:space-between;gap:1.5cqw;">'
                f'<b style="font-family:{SERIF};{t(3.2, 700, CREAM)}">{title}</b><span style="{t(2.2, 400, MUTED)}text-align:right;">{when}</span></div>'
                f'<div style="{t(2.55, 400, SOFT)}line-height:1.3;">{tease}</div></div></div>')
        return self.head("Openers", "10") + "".join(out)


    def bot_info(self):
        tags = self._card("Tags", self._pills(["Underworld", "Chthonic myth", "Sovereign couple", "Oikos"], c=GOLD), GOLD, f"{GOLD}33", mb=1.8) + self._card("Content notes", self._p("List content warnings here. Example: mythic themes, grief, mature romance.", c=SOFT, mb=0), RED2, f"{RED}55", mb=0)
        play = self._card("Your persona", self._p("Your persona is the only source of truth for you. Play any gender, any life.", mb=0)) + self._card("No godmoding", self._p("The bot never writes your words, thoughts or actions. Every reply ends on your turn.", mb=0), RED2, f"{RED}44", mb=0)
        lore = self._card("Lorebook", self._p("List keyword-triggered lorebook entries here. Example: Dionysus, Melino&euml;, Cerberus, Hecate, Nyx.", c=SOFT, mb=0), mb=0)
        return self.head("Bot Info", "Card") + self._tabs("user-content-uw-botinfo", [("Tags", tags), ("Play", play), ("Lore", lore)])


    def home_bar(self, open_home=True):
        opened = " open" if open_home else ""
        top = SCR_TOP + SCREEN_H - HOMEBAR_H
        return (
            f'<div style="grid-area:1/1;pointer-events:none;">'
            f'<div style="container-type:inline-size;width:92%;margin:0 auto;">'
            f'<details name="{APPS}"{opened} style="margin:0;">'
            f'<summary style="{SUM}margin:{top:.3f}cqw 0 0 {SCR_L}cqw;width:{SCR_W}cqw;padding:2.4cqw 0 2.8cqw;'
            f'height:{HOMEBAR_H}cqw;box-sizing:border-box;opacity:.999;pointer-events:auto;">'
            f'<i style="display:block;width:34%;height:1.2cqw;margin:0 auto;border-radius:1cqw;background:{CREAM};opacity:.9;box-shadow:0 0 1.2cqw #0008;"></i>'
            f'</summary></details></div></div>'
        )


    def phone(self, open_app=None, open_photo=None, open_album=None, open_track=None):
        """Phone shell + glass. Home screen only (wallpaper, status bar, widgets).
        App layers, icon summaries and the home bar are stage-level layers in stage()."""
        body = (
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr);">'
            f'{self.wallpaper()}'
            f'<div style="grid-area:1/1;pointer-events:none;">{self.status_bar()}</div>'
            f'<div style="grid-area:1/1;pointer-events:none;box-sizing:border-box;padding-top:{STATUS_H}cqw;'
            f'display:grid;grid-template-columns:minmax(0,1fr);">{self.home_widgets()}</div>'
            f'</div>'
        )
        screen = (
            f'<div id="user-content-uw-screen" style="width:100%;height:{SCREEN_H}cqw;overflow:hidden;border-radius:10.4cqw;'
            f'background:linear-gradient(180deg,{NAVY2},{INK});box-shadow:0 0 0 .25cqw #000,inset 0 0 2cqw #000;">'
            f'{body}</div>'
        )
        METAL = (
            "linear-gradient(135deg,#6f7580 0%,#e8ebf0 9%,#8c929c 20%,#c9ced6 34%,#60656f 50%,#b5bac3 66%,#eef0f4 82%,#6f7580 100%)"
        )
        frame = (
            f'<div style="padding:.85cqw;border-radius:13.6cqw;background:{METAL};'
            f'box-shadow:inset 0 0 .35cqw .1cqw #ffffffcc,inset 0 0 0 .2cqw #3b4048,0 0 0 1px #000,'
            f'0 1.4cqw 3cqw #000c,0 6cqw 11cqw #000,0 0 9cqw {RED}22;'
            f'font-family:{SANS};font-size:3.5cqw;line-height:1.35;color:{TEXT};text-align:left;">'
            f'<div style="padding:1.5cqw;border-radius:12.8cqw;background:#000;'
            f'box-shadow:inset 0 0 0 .3cqw #14161c,inset 0 0 1.4cqw #000;">'
            f'{screen}</div></div>'
        )
        def btn(mt, h, left=True):
            rad = ".6cqw 0 0 .6cqw" if left else "0 .6cqw .6cqw 0"
            ang = "90deg" if left else "270deg"
            return (
                f'<i style="display:block;width:100%;height:{h}cqw;margin-top:{mt}cqw;border-radius:{rad};'
                f'background:linear-gradient({ang},#4a4f58,#d6dae1 45%,#7b818c);box-shadow:0 0 .4cqw #000;"></i>'
            )
        left = btn(24, 4.6) + btn(5, 9.5) + btn(3, 9.5)
        right = btn(36, 15, False)
        return (
            f'<div id="user-content-uw-phone" style="container-type:inline-size;width:92%;margin:0 auto;">'
            f'<div style="display:grid;grid-template-columns:.9cqw minmax(0,1fr) .9cqw;align-items:start;">'
            f'<div>{left}</div>{frame}<div>{right}</div></div></div>'
        )

    def app_layers(self, open_app=None, open_photo=None, open_album=None, open_track=None):
        apps = [
            ("Photos", "&#127748;", f"{CREAM},{GOLD}", self.photos(open_album, open_photo), ""),
            ("Messages", "&#128172;", f"{RED2},{RED}", self.messages(), "1"),
            ("Notes", "&#128221;", f"#fff6cf,{CREAM2}", self.notes(), ""),
            ("Music", "&#127925;", "#1ED760,#1DB954", self.music(open_track=open_track), ""),
            ("Calendar", "&#128197;", "#ffffff,#d8dde6", self.calendar(), "1"),
            ("Oracle", "&#10024;", f"{GOLD},#6a4a20", self.never_settle(), ""),
            ("Treasury", "&#128142;", "#7dcea0,#1e4d3a", self.bank(), ""),
            ("Seasons", "&#127800;", "#f2b8c6,#8b1e3f", self.sober(), ""),
            ("Settings", "&#9881;", "#c9ccd6,#4a4f5c", self.settings(), ""),
            ("Profile", "&#128100;", "#c9ccd6,#2e2a38", self.profile_app(), ""),
            ("Openers", "&#128214;", "#5fb08a,#2e6f52", self.openers(), "10"),
            ("Bot Info", "&#128203;", "#cdbdf0,#4a3a78", self.bot_info(), ""),
        ]
        return "".join(self.app_layer(i, lab, g, grad, inner, bd, open_app=(open_app == lab)) for i, (lab, g, grad, inner, bd) in enumerate(apps))


    def stage(self, open_app=None, open_photo=None, open_album=None, open_track=None):
        return (
            f'<div id="user-content-uw-stage" style="display:grid;grid-template-columns:minmax(0,1fr);container-type:inline-size;width:100%;margin:0 auto;">'
            f'<div style="grid-area:1/1;">'
            f'{self.phone(open_app=open_app, open_photo=open_photo, open_album=open_album, open_track=open_track)}'
            f'</div>'
            f'{self.app_layers(open_app=open_app, open_photo=open_photo, open_album=open_album, open_track=open_track)}'
            f'{self.home_bar(open_home=(open_app is None))}'
            f'</div>'
        )

    def card_inner(self, open_app=None, open_photo=None, open_album=None, open_track=None):
        title = (f'<div style="text-align:center;margin:0 0 12px;padding:0 8px;">'
            f'<div style="font-family:{SERIF};font-size:0.62rem;letter-spacing:0.28em;color:{GOLD};text-transform:uppercase;">The Dread Queen &#183; Spring &#183; Underworld</div>'
            f'<div style="font-family:{SERIF};font-size:1.7rem;color:{CREAM};line-height:1.2;margin:4px 0;">Persephone&#39;s Phone</div>'
            f'<div style="font-family:{SANS};font-style:italic;color:{SOFT};font-size:0.92rem;">no sun commands here, yet nothing withers without purpose.</div></div>')
        return f'<div style="padding:0 8px 28px;font-family:{SANS};text-align:left;">' + title + self.stage(open_app=open_app, open_photo=open_photo, open_album=open_album, open_track=open_track) + '</div>'


    def theme_song(self, open_song=False):
        return ""


    def hook(self):
        return '<p style="text-align:center;margin:16px 12px;">Persephone&#39;s Phone: a standalone, locked-size phone widget. Swap in your own character and text.</p>'


    def wrapper(self, inner):
        return f'<div style="background:#0b0a0f;color:{CREAM};">{inner}</div>'


def build(mode="preview", open_app=None, open_photo=None, open_album=None, open_song=False, open_track=None):
    src = LOCAL if mode == "preview" else JANITOR
    b = Builder(src)
    return b.wrapper(b.hook() + b.theme_song(open_song) + b.card_inner(open_app=open_app, open_photo=open_photo, open_album=open_album, open_track=open_track))


PREVIEW_CHROME = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Persephone's Phone preview</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&amp;family=Nunito:wght@400;600;700&amp;display=swap" rel="stylesheet">
<style>
  body { margin:0; background:#070b12; }
  .stage { max-width:640px; margin:0 auto; padding:28px 12px 80px; }
  .note { color:#a89884; font: 0.8rem/1.4 Nunito,sans-serif; text-align:center; margin:0 0 18px; }
  summary::-webkit-details-marker{display:none}
  summary{list-style:none;}
</style>
</head>
<body>
<div class="stage">
<p class="note">Local preview of Persephone's Phone widget. The card HTML itself has no style or script tags.</p>
__CARD__
</div>
</body>
</html>
"""


def main():
    lib = ROOT
    out = lib / "widgets" / "01-locked-phone"
    out.mkdir(parents=True, exist_ok=True)
    (out / "phone.html").write_text(build("janitor"), encoding="utf-8")
    prev = lib / "docs" / "previews"
    prev.mkdir(parents=True, exist_ok=True)
    kf = ("<style>@keyframes custom-flicker{0%{opacity:1}80%{opacity:.8}to{opacity:1}}"
          "@keyframes custom-light-off{to{opacity:.15}}summary::-webkit-details-marker{display:none}</style>")
    chrome = PREVIEW_CHROME.replace("</head>", kf + "</head>").replace("max-width:640px;", "max-width:520px;")
    def w(name, **kw):
        (prev / name).write_text(chrome.replace("__CARD__", build("preview", **kw)), encoding="utf-8")
    w("phone_home.html")
    w("phone_photos.html", open_app="Photos", open_photo="01")
    w("phone_music.html", open_app="Music", open_track=1)
    w("phone_messages.html", open_app="Messages")
    w("phone_profile.html", open_app="Profile")
    print("wrote", out / "phone.html", (out / "phone.html").stat().st_size)

if __name__ == "__main__":
    main()
