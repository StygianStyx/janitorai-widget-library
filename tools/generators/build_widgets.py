#!/usr/bin/env python3
"""Builds widgets 02-12 and the showcase card. Hades & Persephone theme. Janitor-safe inline CSS only (CC0)."""
from pathlib import Path
import importlib.util, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tracks import TRACKS, url as track_url, tr
ROOT = Path(__file__).resolve().parents[2]
OB, OB2, GOLD, CRIM, EM, SIL, IV, MUT = "#0b0a0f", "#16131c", "#d4af37", "#8b1e3f", "#2e6f52", "#c9ccd6", "#f3ead8", "#9a93a6"
SERIF = "'Cinzel','Playfair Display',Georgia,serif"
SANS = "-apple-system,'Segoe UI',Nunito,sans-serif"
SUM = "display:block;list-style:none;cursor:pointer;"
def U(n): return "{{EXAMPLE_%02d_URL}}" % n
def audio(n=1):
    return (f'<!-- AUDIO: real public-domain / CC example (see README music credits). Replace src with your own Catbox / File Garden mp3 -->'
            f'<audio controls preload="none" src="{track_url(n)}" style="display:block;width:100%;margin-top:8px;pointer-events:auto;"></audio>')
def stage(inner, maxw=520):
    return (f'<div style="container-type:inline-size;width:100%;max-width:{maxw}px;margin:0 auto;">'
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr);">{inner}</div></div>')
def layer(name, sx, sy, sw, sh, summ, cx, cy, cw, body, opened=False):
    o = " open" if opened else ""
    return (f'<div style="grid-area:1/1;pointer-events:none;"><details name="{name}"{o}>'
            f'<summary style="{SUM}width:{sw}cqw;height:{sh}cqw;margin:{sy}cqw 0 0 {sx}cqw;box-sizing:border-box;pointer-events:auto;">{summ}</summary>'
            f'<div style="margin-top:{round(cy-(sy+sh),3)}cqw;margin-left:{cx}cqw;width:{cw}cqw;opacity:.999;pointer-events:auto;">{body}</div>'
            f'</details></div>')
def base(inner): return f'<div style="grid-area:1/1;pointer-events:none;">{inner}</div>'
def wrap(title, sub, inner, hook=None):
    h = f'<p style="text-align:center;margin:14px 12px;">{hook}</p>' if hook else ""
    return (f'<div style="background:{OB};color:{IV};font-family:{SANS};padding:0 0 22px;">{h}'
            f'<div style="text-align:center;padding:16px 10px 12px;"><div style="font-family:{SERIF};font-size:.62rem;letter-spacing:.3em;color:{GOLD};text-transform:uppercase;">{sub}</div>'
            f'<div style="font-family:{SERIF};font-size:1.55rem;color:{IV};margin-top:4px;">{title}</div>'
            f'<div style="width:120px;height:1px;margin:10px auto 0;background:linear-gradient(90deg,transparent,{GOLD},transparent);"></div></div>{inner}</div>')
def img(src, alt="", extra=""):
    return f'<img src="{src}" alt="{alt}" style="display:block;width:100%;max-width:100%;height:auto;margin:0;border:0;{extra}">'
def cimg(src, alt=""):
    return f'<img src="{src}" alt="{alt}" style="display:block;width:auto;height:auto;max-width:100%;max-height:100%;margin:0 auto;border:0;">'
def t(sz, w=400, c=IV): return f"font-size:{sz}cqw;font-weight:{w};color:{c};"

# ---------- 02 Aura frame ----------
def aura():
    G = "uw-aura"
    WELL_X, WELL_Y, WELL_W, WELL_H = 8, 8, 84, 112
    idle = (f'<div style="width:{WELL_W}cqw;height:{WELL_H}cqw;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;'
            f'background:radial-gradient(circle at 50% 30%,#2a2433,{OB2} 58%,{OB});text-align:center;">'
            f'<div style="font-family:{SERIF};{t(13,500,GOLD)}line-height:1;">9:41</div>'
            f'<div style="margin-top:2cqw;font-family:{SERIF};{t(3,400,"#e6d7a8")}letter-spacing:.2em;text-transform:uppercase;">The Unseen &#183; Spring</div>'
            f'<i style="display:block;width:16cqw;height:.25cqw;margin:3cqw auto;background:{GOLD};"></i>'
            f'<div style="{t(2.8,400,SIL)}">Tap a photo below<br>to show it on the frame</div></div>')
    frame = (f'<div style="padding:2cqw;border-radius:1.2cqw;background:linear-gradient(180deg,#2c2a31,#1a181e 30%,#111014);'
             f'box-shadow:0 .1cqw 0 #000,0 2cqw 5cqw #000a,inset 0 .1cqw .2cqw #ffffff22;">'
             f'<div style="padding:6cqw;background:linear-gradient(180deg,#f7f2e7,#efe7d6);box-shadow:inset 0 .3cqw .6cqw #0002;">{idle}</div>'
             f'<div style="height:3cqw;line-height:3cqw;text-align:center;{t(1.6,500,"#8d8794")}letter-spacing:.4em;">aura</div></div>'
             f'<div style="width:18cqw;height:.7cqw;margin:0 auto;background:linear-gradient(180deg,#4a4650,#232027);"></div>'
             f'<div style="width:11cqw;height:2cqw;margin:0 auto;border-radius:0 0 .5cqw .5cqw;background:linear-gradient(180deg,#3a3740,#141318);"></div>'
             f'<div style="width:70cqw;height:2.6cqw;margin:.2cqw auto 0;border-radius:50%;background:radial-gradient(ellipse,#0008,transparent 68%);"></div>')
    TY, TW, TH = 142, 22, 29.333
    out = [base(frame + f'<div style="height:{TH+4}cqw;"></div>')]
    for i, (n, cap) in enumerate([(5, "I &#183; The Queen"), (6, "II &#183; The Descent"), (7, "III &#183; Recognition"), (2, "IV &#183; Sovereignty")]):
        tx = i * 26
        summ = (f'<div style="height:{TH}cqw;border-radius:1.4cqw;overflow:hidden;border:.3cqw solid {GOLD}88;background:#000;display:flex;align-items:center;justify-content:center;">{cimg(U(n), cap)}</div>')
        body = (f'<div style="height:{WELL_H}cqw;background:#000;overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr);">'
                f'<div style="grid-area:1/1;display:flex;align-items:center;justify-content:center;overflow:hidden;">{cimg(U(n), cap)}</div>'
                f'<div style="grid-area:1/1;align-self:end;padding:1.6cqw;background:linear-gradient(180deg,transparent,#000a);text-align:center;{t(2.4,500,IV)}letter-spacing:.08em;pointer-events:none;">Example {n} &#183; {cap}</div></div>')
        out.append(layer(G, tx, TY, TW, TH, summ, WELL_X, WELL_Y, WELL_W, body))
    return wrap("Underworld &amp; Spring Digital Photo Frame", "Aura-style 3:4 frame &#183; tap a photo", stage("".join(out)))

# ---------- 03 Desktop computer ----------
def computer():
    G = "uw-pc"
    SH = 60
    def ico(glyph, lab, grad):
        return (f'<div style="text-align:center;"><span style="display:inline-block;width:8cqw;height:8cqw;line-height:8cqw;border-radius:1.8cqw;background:linear-gradient(180deg,{grad});'
                f'box-shadow:inset 0 .2cqw .3cqw #ffffff55,0 .5cqw 1cqw #000a;font-size:4.4cqw;">{glyph}</span>'
                f'<b style="display:block;margin-top:.6cqw;{t(1.9,600,IV)}text-shadow:0 .2cqw .5cqw #000;">{lab}</b></div>')
    def win(title, body, accent=GOLD):
        return (f'<div style="height:48cqw;box-sizing:border-box;border-radius:1.4cqw;overflow:hidden;background:{OB2}f2;border:.25cqw solid {accent}88;box-shadow:0 2cqw 4cqw #000c;">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;height:5cqw;padding:0 2cqw;background:linear-gradient(90deg,{OB},#221d29);border-bottom:.2cqw solid {accent}55;">'
                f'<b style="{t(2.2,700,accent)}letter-spacing:.08em;">{title}</b><span style="{t(2,400,MUT)}">tap icon to close &#8212; &#9675; &#9675; &#9679;</span></div>'
                f'<div style="height:43cqw;box-sizing:border-box;overflow-y:auto;padding:2cqw 2.4cqw;{t(2.3,400,IV)}line-height:1.45;">{body}</div></div>')
    def row(a, b): return f'<div style="display:flex;justify-content:space-between;padding:1.2cqw 0;border-bottom:1px solid #ffffff12;"><span>{a}</span><span style="color:{MUT};">{b}</span></div>'
    discord = "".join(f'<div style="display:flex;gap:1.6cqw;padding:1.2cqw 0;"><span style="flex:0 0 5cqw;height:5cqw;border-radius:50%;background:{c};"></span><div><b style="color:{c2};">{n}</b> <span style="{t(1.7,400,MUT)}">Today</span><div>{m}</div></div></div>'
                      for n, c, c2, m in [("Hades", GOLD, GOLD, "She ascends at dawn. I have counted every hour until the equinox."), ("Nyx", "#4a3a78", "#cdbdf0", "My lord asked me to dim the stars for her again. Third time this week."), ("Charon", EM, "#8fd6b4", "He ordered the ferry polished. For Persephone. Nobody else is allowed to ride."), ("Dionysus", CRIM, "#f2a3b5", "Father renamed the Great Hall after her. Again."), ("Hades", GOLD, GOLD, "Everything below is hers. Ask first. Wait for yes. Always.")])
    chan = f'<div style="{t(1.9,700,MUT)}letter-spacing:.12em;text-transform:uppercase;padding-bottom:.6cqw;border-bottom:1px solid #ffffff12;"># great-hall &#183; Underworld server</div>'
    obs = (f'<div style="height:18cqw;border-radius:1cqw;overflow:hidden;background:#000;display:flex;align-items:center;justify-content:center;">{cimg(U(3))}</div>'
           f'<div style="display:flex;gap:1.6cqw;margin-top:1.6cqw;"><b style="padding:.8cqw 2cqw;border-radius:1cqw;background:{CRIM};{t(2,700,IV)}animation:custom-flicker 2s infinite;">&#9679; LIVE</b><span style="{t(2,400,MUT)}">Scene: Persephone&#39;s Garden &#183; 01:24:09 &#183; 312 shades watching</span></div>')
    notepad = f'<div style="font-family:Consolas,monospace;white-space:pre-wrap;{t(2.2,400,"#e6d7a8")}">notes.txt\n\n- PERSEPHONE: spring rain at dawn, pomegranate at dusk\n- set her garnets in the east vault (she liked the red ones)\n- dust her basalt seat every night, never move it\n- ask first. wait for yes. always\n- FRIDAY: ambrosia in bed with Persephone (do not disturb, tell Thanatos)\n- write her name once more, anchor it\n- xenia: she is a guest in no house, this one is hers\n- Melino&euml;: yet madness may also be mercy</div>'
    board = (f'<div style="height:34cqw;border-radius:1cqw;background:#f3efe6;padding:2cqw;box-sizing:border-box;{t(2.6,700,"#3a2a18")}font-family:\'Comic Sans MS\',cursive;">'
             f'Hades&#39;s week &#8212;<br>Mon: count the gems. She picks the garnets.<br><span style="color:{EM};">Wed: ask first, wait for yes</span><br><span style="color:{CRIM};">Fri: Ambrosia in bed with Persephone</span><br>Sat: Cerberus walk, then Persephone again<br>&#9829; everything below is hers</div>')
    folders = "".join(f'<div style="display:inline-block;width:30%;margin:1%;text-align:center;vertical-align:top;"><div style="height:13cqw;border-radius:1cqw;overflow:hidden;background:#000;display:flex;align-items:center;justify-content:center;">{cimg(U(n))}</div><span style="{t(1.8,400,MUT)}">{ {5:"her_gold_vault",6:"her_asphodel_garden",7:"persephone_lantern_and_key"}[n] }.png</span></div>' for n in (5, 6, 7))
    spot = "".join(f'<details name="uw-pc-tracks"><summary style="{SUM}pointer-events:auto;">'
                   f'<div style="display:grid;grid-template-columns:4cqw minmax(0,1fr) 6cqw;gap:1.4cqw;align-items:center;height:5.6cqw;border-bottom:1px solid #ffffff10;"><span style="color:{MUT};">{i}</span><b style="{t(2.2,600,IV)}overflow:hidden;white-space:nowrap;text-overflow:ellipsis;">{n}</b><span style="color:{MUT};">{d}</span></div></summary>'
                   f'<div style="padding:1cqw 0 1.6cqw;pointer-events:auto;">{audio(i)}</div></details>'
                   for i, (n, d) in enumerate([(tr(k)["title"], tr(k)["dur"]) for k in (1, 2, 3, 4)], 1))
    spot = f'<div style="padding:0 0 1.2cqw;{t(2.1,700,GOLD)}letter-spacing:.12em;text-transform:uppercase;">&#9829; Songs for Persephone &#183; played 4,213 times</div>' + spot
    apps = [("&#128172;", "Discord", "#7c86f0,#3b438f", chan + discord), ("&#127909;", "OBS", "#4a4650,#1a181e", obs), ("&#128221;", "Notepad", "#fff6cf,#d9c98f", notepad),
            ("&#9999;", "Whiteboard", "#f3efe6,#bdb4a3", board), ("&#128193;", "Folders", "#f2c45a,#a8781e", folders), ("&#127925;", "Spotify", "#1ED760,#127a3a", spot)]
    desk = (f'<div style="padding:2.4cqw 2.4cqw 0;border-radius:2cqw 2cqw 0 0;background:linear-gradient(180deg,#1f1c24,#0f0e12);box-shadow:0 2cqw 5cqw #000c;">'
            f'<div style="height:{SH}cqw;overflow:hidden;border-radius:.8cqw;background:#000;display:grid;grid-template-columns:minmax(0,1fr);">'
            f'<div style="grid-area:1/1;overflow:hidden;">{img(U(3), "wallpaper")}</div>'
            f'<div style="grid-area:1/1;background:linear-gradient(180deg,#0b0a0f33,#0b0a0f99);"></div>'
            f'<div style="grid-area:1/1;align-self:end;height:6cqw;display:flex;align-items:center;justify-content:flex-end;gap:2cqw;padding:0 2.4cqw;background:#0b0a0fe6;border-top:.2cqw solid {GOLD}55;{t(2,600,SIL)}">&#128266; &#128246; 9:41 PM</div></div>'
            f'<div style="height:3cqw;"></div></div>'
            f'<div style="width:20cqw;height:6cqw;margin:0 auto;background:linear-gradient(180deg,#2a2730,#141318);"></div>'
            f'<div style="width:46cqw;height:2cqw;margin:0 auto;border-radius:1cqw 1cqw 0 0;background:linear-gradient(180deg,#3a3740,#141318);"></div>')
    out = [base(desk)]
    for i, (g, lab, grad, body) in enumerate(apps):
        c, r = divmod(i, 3)
        sx, sy = 4 + c * 13, 4 + r * 15
        out.append(layer(G, sx, sy, 12, 13, ico(g, lab, grad), 31, 4, 66, win(lab, body)))
    start = (f'<div style="width:12cqw;height:6cqw;line-height:6cqw;text-align:center;border-radius:.8cqw;background:linear-gradient(180deg,{GOLD},#7a5f16);{t(3,700,OB)}">&#10070;</div>')
    menu = (f'<div style="height:34cqw;box-sizing:border-box;padding:2cqw;border-radius:1.4cqw;background:{OB2}f4;border:.25cqw solid {GOLD}88;">'
            f'<div style="display:flex;gap:1.6cqw;align-items:center;"><div style="width:8cqw;height:8cqw;border-radius:50%;overflow:hidden;">{img(U(1))}</div><b style="{t(2.6,700,GOLD)}">Hades</b></div>'
            + "".join(f'<div style="padding:1.2cqw 0;border-bottom:1px solid #ffffff12;{t(2.3,400,IV)}">{x}</div>' for x in ["&#128269; Search", "&#9881; Settings", "&#9825; Message Persephone", "&#9211; Shut down"]) + '</div>')
    out.append(layer(G, 4.2, 2.4 + SH - 6, 12, 6, start, 4.2, 2.4 + SH - 6 - 35, 40, menu))
    return wrap("Hades&#39;s PC", "Underworld OS &#183; obsidian &amp; gold &#183; tap an icon", stage("".join(out), 560))

# ---------- 04 Jukebox ----------
RECORDS = [(tr(k)["short"], a) for k, a in zip(range(1, 7), (9, 10, 9, 10, 9, 10))]
def vinyl(size, label_src, spin=False):
    anim = "animation:loading 3.2s linear infinite;" if spin else ""
    return (f'<div style="width:{size}cqw;height:{size}cqw;margin:0 auto;border-radius:50%;{anim}'
            f'background:repeating-radial-gradient(circle,#121014 0 .5cqw,#1d1a21 .5cqw .8cqw);box-shadow:0 0 0 .3cqw #000,0 1cqw 2cqw #000c,inset 0 0 1.4cqw #d4af3722;'
            f'display:flex;align-items:center;justify-content:center;">'
            f'<div style="width:{size*.4:.2f}cqw;height:{size*.4:.2f}cqw;border-radius:50%;overflow:hidden;box-shadow:0 0 0 .3cqw {GOLD};">{img(label_src)}</div></div>')
def jukebox():
    G = "uw-juke"
    lights = "".join(f'<i style="display:inline-block;width:3.2cqw;height:3.2cqw;margin:0 .7cqw;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff6c8,{c} 60%);box-shadow:0 0 1.6cqw {c};animation:custom-light-off 1s steps(2,end) infinite;animation-delay:{(i%3)*.33:.2f}s;"></i>'
                     for i, c in enumerate([GOLD, CRIM, EM] * 4))
    side = "".join(f'<i style="display:block;width:2.4cqw;height:2.4cqw;margin:1.6cqw auto;border-radius:50%;background:{c};box-shadow:0 0 1.4cqw {c};animation:custom-light-off 1.2s steps(2,end) infinite;animation-delay:{(i%2)*.6:.1f}s;"></i>'
                   for i, c in enumerate([GOLD, CRIM] * 5))
    TT_Y = 120
    idle_tt = (f'<div style="height:52cqw;box-sizing:border-box;padding:3cqw;border-radius:2cqw;background:linear-gradient(180deg,#1c1820,#0e0c11);border:.3cqw solid {GOLD}66;text-align:center;">'
               f'{vinyl(30, U(1))}<div style="margin-top:2cqw;{t(2.6,600,MUT)}letter-spacing:.14em;text-transform:uppercase;">Tap a record to drop the needle</div></div>')
    cab = (f'<div style="box-sizing:border-box;padding:3cqw;border-radius:46cqw 46cqw 3cqw 3cqw;background:linear-gradient(180deg,#3b2a12,#1a1208 18%,{OB} 40%);border:.6cqw solid {GOLD};box-shadow:0 0 0 .6cqw #000,0 0 4cqw {GOLD}44,inset 0 0 3cqw #000;">'
           f'<div style="height:30cqw;box-sizing:border-box;overflow:hidden;padding-top:9cqw;text-align:center;"><div style="height:5cqw;">{lights}</div>'
           f'<div style="margin-top:3cqw;font-family:{SERIF};{t(5,700,GOLD)}letter-spacing:.12em;line-height:8cqw;text-shadow:0 0 2cqw {GOLD}88;">HADES &amp; PERSEPHONE</div></div>'
           f'<div style="display:grid;grid-template-columns:5cqw minmax(0,1fr) 5cqw;height:72cqw;overflow:hidden;"><div>{side}</div>'
           f'<div style="height:72cqw;box-sizing:border-box;border-radius:2cqw;background:linear-gradient(180deg,#120f16,#1d1922);border:.3cqw solid {GOLD}55;"></div><div>{side}</div></div>'
           f'<div style="height:4cqw;"></div>{idle_tt}'
           f'<div style="margin-top:3cqw;height:8cqw;border-radius:1.4cqw;background:repeating-linear-gradient(90deg,#1a1620 0 1.2cqw,#0b0a0f 1.2cqw 2cqw);border:.3cqw solid {GOLD}44;"></div></div>')
    out = [base(cab)]
    for i, (name, alb) in enumerate(RECORDS):
        c, r = i % 3, i // 3
        sx, sy = round(8.6 + 4.2 + c * 27.1, 2), 37.6 + r * 33
        summ = (f'<div style="text-align:center;">{vinyl(20, U(alb))}<b style="display:block;margin-top:1cqw;{t(2.1,700,IV)}white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{name}</b></div>')
        body = (f'<div style="min-height:52cqw;box-sizing:border-box;padding:3cqw;border-radius:2cqw;background:linear-gradient(180deg,#1c1820,#0e0c11);border:.3cqw solid {GOLD};text-align:center;pointer-events:auto;">'
                f'{vinyl(24, U(alb), spin=True)}<div style="margin-top:1.6cqw;font-family:{SERIF};{t(3.2,700,GOLD)}">Now playing &#183; {name}</div>'
                f'<div style="{t(2.2,400,MUT)}">{tr(i+1)["composer"]} &#183; tap the record again to lift the needle</div>{audio(i+1)}</div>')
        out.append(layer(G, sx, sy, 22, 26, summ, 3.6, 109.6, 92.8, body))
    return wrap("Hades &amp; Persephone&#39;s Jukebox", "Obsidian &amp; gold &#183; tap a record", stage("".join(out)))

# ---------- 05 Record player ----------
def record_player():
    tracks = [(tr(k)["short"], tr(k)["dur"], a) for k, a in zip((3, 4, 2), (9, 10, 9))]
    deck = (f'<div style="padding:4cqw;border-radius:3cqw;background:linear-gradient(135deg,#3a2614,#1c120a 50%,#2a1a0e);border:.4cqw solid {GOLD}88;box-shadow:0 2cqw 4cqw #000c;">'
            f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 14cqw;align-items:center;gap:3cqw;padding:4cqw;border-radius:2cqw;background:{OB};">'
            f'{vinyl(50, U(9))}<div style="text-align:center;"><div style="width:4cqw;height:30cqw;margin:0 auto;border-radius:2cqw;background:linear-gradient(90deg,#8d8794,{SIL},#6c6772);"></div>'
            f'<div style="margin-top:2cqw;{t(2,700,GOLD)}letter-spacing:.14em;">33&#8531;</div></div></div></div>')
    rows = "".join(f'<details name="uw-vinyl"><summary style="{SUM}pointer-events:auto;"><div style="display:flex;align-items:center;gap:3cqw;padding:2.4cqw 2cqw;border-bottom:1px solid {GOLD}33;">'
                   f'<b style="{t(3,700,GOLD)}">&#9654;</b><b style="flex:1;{t(3,600,IV)}">{n}</b><span style="{t(2.6,400,MUT)}">{d}</span></div></summary>'
                   f'<div style="display:flex;gap:3cqw;align-items:center;padding:2.4cqw 2cqw;background:{OB2};pointer-events:auto;"><div style="flex:0 0 18cqw;">{vinyl(18, U(a), spin=True)}</div>'
                   f'<div style="flex:1;min-width:0;pointer-events:auto;"><b style="{t(2.6,700,GOLD)}">Spinning &#183; {n}</b>{audio([3, 4, 2][i])}</div></div></details>'
                   for i, (n, d, a) in enumerate(tracks))
    inner = f'<div style="container-type:inline-size;width:100%;max-width:480px;margin:0 auto;">{deck}<div style="margin-top:3cqw;">{rows}</div></div>'
    return wrap("Persephone&#39;s Record Player", "Spring vinyl &#183; tap a track", inner)

# ---------- 06 Spotify-style player ----------
def spotify():
    tracks = [(tr(k)["title"], tr(k)["dur"]) for k in range(1, 7)]
    head = (f'<div style="display:flex;gap:4cqw;align-items:flex-end;padding:5cqw 4cqw 4cqw;background:linear-gradient(180deg,{CRIM}aa,{OB});">'
            f'<div style="flex:0 0 32cqw;box-shadow:0 2cqw 4cqw #000c;">{img(U(9), "album")}</div>'
            f'<div><b style="{t(2.4,700,GOLD)}letter-spacing:.14em;">PLAYLIST</b><div style="font-family:{SERIF};{t(6.4,700,IV)}line-height:1.05;margin:1cqw 0;">Songs of the Underworld</div>'
            f'<span style="{t(2.6,400,SIL)}">Hades &amp; Persephone &#183; {len(tracks)} songs</span></div></div>')
    rows = "".join(f'<details name="uw-spot"><summary style="{SUM}pointer-events:auto;"><div style="display:grid;grid-template-columns:6cqw 10cqw minmax(0,1fr) 9cqw;gap:2cqw;align-items:center;padding:1.6cqw 4cqw;">'
                   f'<span style="{t(2.8,400,MUT)}text-align:center;">{i}</span><div>{img(U(9 if i % 2 else 10))}</div>'
                   f'<div style="min-width:0;"><b style="display:block;{t(3,600,IV)}white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{n}</b><span style="{t(2.4,400,MUT)}">{tr(i)["composer"]} &#183; {tr(i)["perf"].split(" (")[0]}</span></div>'
                   f'<span style="{t(2.6,400,MUT)}text-align:right;">{d}</span></div></summary>'
                   f'<div style="margin:0 4cqw 2cqw;padding:3cqw;border-radius:2cqw;background:{OB2};border:.3cqw solid {GOLD}66;pointer-events:auto;">'
                   f'<b style="{t(2.2,700,GOLD)}letter-spacing:.14em;">NOW PLAYING</b><div style="{t(3.2,700,IV)}">{n}</div>{audio(i)}</div></details>'
                   for i, (n, d) in enumerate(tracks, 1))
    inner = (f'<div style="container-type:inline-size;width:100%;max-width:480px;margin:0 auto;border-radius:14px;overflow:hidden;background:{OB};border:1px solid {GOLD}44;">'
             f'{head}<div style="display:flex;gap:3cqw;align-items:center;padding:0 4cqw 2cqw;"><b style="width:12cqw;height:12cqw;line-height:12cqw;border-radius:50%;text-align:center;background:{GOLD};{t(5,700,OB)}">&#9654;</b>'
             f'<span style="{t(5,400,MUT)}">&#9825; &#8595; &#8943;</span></div>{rows}<div style="padding:2cqw 4cqw 3cqw;{t(2,400,MUT)}line-height:1.4;">Public-domain, CC0 and CC BY recordings. Credits are in the repo README (Clair de Lune: Laurens Goedhart, CC BY).</div></div>')
    return wrap("Hades &amp; Persephone Music Player", "Spotify-style &#183; obsidian &amp; gold", inner)

# ---------- 07 Song header ----------
def song_header():
    return (f'<div style="background:{OB};color:{IV};padding:14px 0;"><div style="text-align:center;margin:2px 12px;">'
            f'<details name="uw-theme" style="display:inline-block;max-width:440px;width:100%;margin:0 auto;text-align:center;">'
            f'<summary style="{SUM}padding:0;margin:0;outline:none;text-align:center;">'
            f'<span style="display:inline-block;vertical-align:middle;width:56px;height:56px;line-height:54px;border-radius:50%;'
            f'background:radial-gradient(circle at 32% 28%,#f6e2a2,#c9a14a 46%,#6e4e16 100%);border:2px solid {GOLD};box-shadow:0 0 0 3px {OB},0 0 0 5px {CRIM}99,0 0 16px {GOLD}66;'
            f'font-size:1.6rem;text-align:center;animation:custom-flicker 2s infinite;">&#127925;</span>'
            f'<span style="display:inline-block;vertical-align:middle;text-align:left;margin-left:12px;">'
            f'<span style="display:block;font-family:{SERIF};color:{IV};font-size:.98rem;letter-spacing:.06em;">Toccata and Fugue in D minor</span>'
            f'<span style="display:block;font-family:{SERIF};font-style:italic;color:{GOLD};font-size:.72rem;letter-spacing:.06em;">Bach &#183; tap to open</span></span></summary>'
            f'<div style="margin-top:12px;padding:14px;border-radius:12px;background:linear-gradient(180deg,{OB2},{OB});border:1px solid {GOLD};box-shadow:0 8px 22px #000,0 0 0 3px {OB},0 0 0 4px {CRIM}66;pointer-events:auto;">'
            f'<div style="width:72px;margin:0 auto;border-radius:8px;overflow:hidden;box-shadow:0 0 0 2px {GOLD};">{img(U(9))}</div>'
            f'<div style="font-family:{SERIF};font-style:italic;font-size:1.15rem;color:{IV};margin-top:8px;">Toccata and Fugue in D minor</div>'
            f'<div style="font-family:{SERIF};font-size:.66rem;letter-spacing:.2em;color:{GOLD};margin:3px 0 8px;">BACH &#183; ASHTAR MO&Iuml;RA (PUBLIC DOMAIN)</div>{audio(1)}</div></details></div></div>')

# ---------- 08 Gallery + cast ----------
def gallery():
    G = "uw-gal"
    TW, TH, VY = 31, 41.333, 46
    viewer_idle = (f'<div style="height:{VY - TH - 2}cqw;"></div><div style="height:126cqw;border-radius:2cqw;border:.3cqw dashed {GOLD}55;display:flex;align-items:center;justify-content:center;{t(3,400,MUT)}text-align:center;">Tap a portrait above<br>to view it here</div>')
    out = [base(f'<div style="height:{TH}cqw;"></div>{viewer_idle}')]
    for i, n in enumerate((5, 6, 7)):
        summ = f'<div style="height:{TH}cqw;border-radius:1.6cqw;overflow:hidden;border:.3cqw solid {GOLD}88;">{img(U(n))}</div>'
        body = (f'<div style="border-radius:2cqw;overflow:hidden;border:.4cqw solid {GOLD};box-shadow:0 0 4cqw {GOLD}33;">{img(U(n))}'
                f'<div style="padding:2.4cqw;background:{OB2};text-align:center;font-family:{SERIF};{t(3,400,IV)}">Example {n} &#183; {({5:"Pomegranate &amp; Plouton&#39;s gold",6:"Asphodel &amp; narcissus by moonlight",7:"The lantern and the key"})[n]}</div></div>')
        out.append(layer(G, i * 34.5, 0, TW, TH, summ, 0, VY - 2 + 2, 100, body))
    house = [
        ("Hades", "Aidoneus &#183; Plouton &#183; Polydegmon", U(1), None, GOLD, "Sovereign of the Unseen and its gold, silver and gems. Short law-sentences, never honeyed. His vow: he takes nothing that is not freely yielded."),
        ("Persephone", "Despoina &#183; Dread Queen", U(2), None, CRIM, "Ruler of the dead and of spring, sovereign equal of Hades. Her basalt seat already waits beside his obsidian-and-gold throne."),
        ("Dionysus", "Zagreus reborn &#183; rebirth and mysteries", None, "&#127815;", EM, "Orphic rebirth: the twice-born son of the house, keeper of the vine terrace and the rites of return."),
        ("Melino&euml;", "Twilight &#183; ghosts &#183; nightmares", None, "&#9790;", "#cdbdf0", "True daughter of Hades and Persephone&#39;s loving, consensual union. Half moonlit Paros marble and asphodel, half obsidian void, in a saffron veil from the Moirai&#39;s looms. Herald of terror and revealer of truth: she rattles the chains of conscience, leads the wandering dead and shields the forsaken. Yet madness may also be mercy when the body&#39;s debt is too cruel: she cradles the dying (cool silk on one side, void on the other) and eases agony into untarnished memory, then unearths and honors the unburied."),
        ("Cerberus", "Threshold &#183; blood remembers blood", None, "&#128021;", GOLD, "Bows to the Queen, then faces inward as much as outward. Guest-right is law: no one enters uninvited, no one leaves without permission."),
    ]
    def av(a, g, c):
        if a: return f'<div style="flex:0 0 64px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 2px {c};">{img(a)}</div>'
        return f'<div style="flex:0 0 64px;height:64px;line-height:64px;border-radius:50%;text-align:center;font-size:1.7rem;background:{OB};box-shadow:0 0 0 2px {c};">{g}</div>'
    cast = "".join(f'<details name="uw-cast" style="margin:0 0 10px;"><summary style="{SUM}pointer-events:auto;"><div style="display:flex;gap:14px;align-items:center;padding:10px;border-radius:12px;background:{OB2};border:1px solid {c}88;">'
                   f'{av(a, g, c)}<div><b style="font-family:{SERIF};font-size:1.05rem;color:{IV};">{nm}</b>'
                   f'<div style="font-size:.78rem;color:{c};letter-spacing:.1em;text-transform:uppercase;">{role}</div></div></div></summary>'
                   f'<div style="padding:12px 14px;margin-top:-6px;border-radius:0 0 12px 12px;background:#120f16;border:1px solid {c}44;font-size:.9rem;color:{SIL};line-height:1.5;pointer-events:auto;">{bio}</div></details>'
                   for nm, role, a, g, c, bio in house)
    return wrap("Persephone&#39;s Gallery", "3:4 portraits &#183; household cards", stage("".join(out)) + f'<div style="max-width:520px;margin:18px auto 0;padding:0 4px;">{cast}</div>')

# ---------- tabs helper (exclusive details in stacked layers) ----------
def tabs(group, items):
    n = len(items); w = 100 / n
    out = ['<div style="display:grid;grid-template-columns:minmax(0,1fr);">']
    for i, (lab, inner) in enumerate(items):
        o = " open" if i == 0 else ""
        out.append(f'<div style="grid-area:1/1;pointer-events:none;"><details name="{group}"{o}>'
                   f'<summary style="{SUM}width:{w:g}%;margin-left:{i*w:g}%;height:42px;line-height:42px;box-sizing:border-box;text-align:center;pointer-events:auto;border-bottom:2px solid {GOLD}44;font-family:{SERIF};font-size:.82rem;letter-spacing:.08em;color:{IV};">{lab}</summary>'
                   f'<div style="pointer-events:auto;padding-top:8px;"><i style="display:block;width:{w:g}%;height:3px;margin:-8px 0 12px {i*w:g}%;background:{CRIM};"></i>{inner}</div></details></div>')
    out.append("</div>")
    return "".join(out)
def card(title, body, c=GOLD):
    return (f'<div style="padding:12px 14px;margin:0 0 10px;border-radius:12px;background:{OB2};border:1px solid {c}44;">'
            f'<div style="font-size:.68rem;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:{c};margin-bottom:6px;">{title}</div>'
            f'<div style="font-size:.92rem;line-height:1.55;color:{IV};">{body}</div></div>')
def kv(k, v): return f'<div style="display:grid;grid-template-columns:90px minmax(0,1fr);gap:10px;padding:5px 0;border-bottom:1px solid #ffffff10;"><b style="color:{GOLD};font-size:.75rem;letter-spacing:.06em;text-transform:uppercase;">{k}</b><span>{v}</span></div>'
def acc(group, title, body):
    return (f'<details name="{group}" style="margin:0 0 8px;"><summary style="{SUM}padding:10px 14px;border-radius:10px;background:linear-gradient(90deg,{OB2},#1f1a26);border:1px solid {GOLD}55;font-family:{SERIF};color:{IV};pointer-events:auto;">&#10022; {title}</summary>'
            f'<div style="padding:10px 14px;font-size:.9rem;line-height:1.55;color:{SIL};pointer-events:auto;">{body}</div></details>')

# ---------- 09 Dossier ----------
def dossier():
    about = card("Profile", kv("Name", "Persephone (Despoina)") + kv("Age", "Adult (21+)") + kv("Role", "Dread Queen, sovereign equal of Hades") + kv("Realm", "The Underworld, an oikos of mineral fire")) + card("Premise", "Queen-right is older than the king: a basalt seat already waits beside his obsidian-and-gold throne. Keep twists in the private definition. (Example copy.)", CRIM)
    look = (f'<div style="display:grid;grid-template-columns:120px minmax(0,1fr);gap:12px;align-items:start;"><div style="border-radius:10px;overflow:hidden;border:1px solid {GOLD};">{img(U(5))}</div>'
            + card("Appearance", kv("Hair", "Dark, asphodel and gold") + kv("Eyes", "Garnet") + kv("Wearing", "Obsidian, poppy and asphodel etched")) + '</div>')
    voice = (card("Voice", f'<i style="font-family:{SERIF};color:#e6d7a8;">&#8220;I take nothing that is not freely yielded.&#8221; (Hades)<br>&#8220;No sun commands here, yet nothing withers without purpose.&#8221;</i>')
             + card("Likes", "pomegranates &#183; spring rain &#183; old gold &#183; asphodel") + card("Dislikes", "being decided for &#183; locked doors &#183; withered altars", CRIM))
    house = (card("Hades", "Aidoneus, Plouton, Polydegmon. Sovereign of the Unseen and its gold, silver and gems. Darkness is interior, like a hearth: the womb of light. Neither dark nor light is moral; both are necessary.")
             + card("Dionysus", "Zagreus reborn. Orphic rebirth and the mysteries.", EM)
             + card("Melino&euml;", "True daughter of Hades and Persephone&#39;s loving union: his death, darkness and decay with her life, growth and spring. Half moonlit Paros marble and asphodel, half obsidian void, in a saffron veil. Terror&#39;s herald and truth&#39;s revealer, leader of the wandering dead. Yet madness may also be mercy when the body&#39;s debt is too cruel: she cradles the dying and eases agony into untarnished memory.", "#cdbdf0")
             + card("Xenia below", "You do not enter without invitation. You do not leave without permission. You do not violate the household&#39;s boundaries.", CRIM)
             + card("Plouton, the Rich One", "Rains pure silver obols from subterranean vaults for the penniless righteous. Five rivers: Styx (the unbreakable oath), Acheron, Cocytus, Phlegethon, Lethe.")
             + card("Isles of the Blessed", "Cronus, the redeemed patriarch, keeps the isles in wheat-colored robes on a living olive-wood seat, golden sickle of the Golden Age in hand, beside Rhadamanthus.", EM))
    titles = ["The Meadow at Dawn", "The Descent", "Recognition", "The Basalt Seat", "River Styx at Dusk", "Melino&euml;&#39;s Crossroads", "The Ascent", "The Vault of Plouton", "Festival of Mysteries"]
    openers = "".join(f'<div style="display:flex;gap:10px;padding:8px 0;border-bottom:1px solid #ffffff10;"><b style="flex:0 0 28px;height:28px;line-height:28px;border-radius:50%;text-align:center;border:1px solid {GOLD};color:{GOLD};font-size:.8rem;">{i}</b><div><b style="font-family:{SERIF};color:{IV};">{"Your Own Scene" if i == 10 else titles[i-1]}</b><div style="font-size:.82rem;color:{MUT};">{"Open-ended: you pick the scene and your role." if i == 10 else "One-line teaser for this greeting."}</div></div></div>' for i in range(1, 11))
    info = acc("uw-info", "Tags", "Underworld &#183; Chthonic myth &#183; Sovereign couple") + acc("uw-info", "Content notes", "List warnings here. Example: mythic themes, grief, mature romance.") + acc("uw-info", "How to play", "Your persona is the source of truth. The bot never writes your actions.") + acc("uw-info", "Lorebook", "Example triggers: Dionysus, Melino&euml;, Cerberus, Hecate, Nyx, Charon.")
    inner = f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{tabs("uw-dossier", [("About", about), ("Look", look), ("Voice", voice), ("House", house), ("Openers", openers), ("Info", info)])}</div>'
    return wrap("Persephone&#39;s Dossier", "Tabs &#183; household &#183; openers &#183; bot info", inner)

# ---------- 10 Blocks ----------
def blocks():
    div1 = f'<div style="display:flex;align-items:center;gap:10px;margin:18px 0;"><i style="flex:1;height:1px;background:linear-gradient(90deg,transparent,{GOLD});"></i><b style="color:{GOLD};">&#10022; &#10070; &#10022;</b><i style="flex:1;height:1px;background:linear-gradient(90deg,{GOLD},transparent);"></i></div>'
    div2 = f'<div style="height:6px;margin:18px 0;border-radius:3px;background:linear-gradient(90deg,{EM},{GOLD},{CRIM},{GOLD},{EM});box-shadow:0 0 12px {GOLD}55;"></div>'
    div3 = f'<!-- ANIMATED GIF DIVIDER: EXAMPLE 15 --><div style="margin:18px 0;">{img(U(15), "animated divider", "border-radius:6px;")}</div>'
    quote = (f'<div style="margin:18px 0;padding:18px 20px;border-radius:4px;background:linear-gradient(180deg,{OB2},{OB});border:1px solid {GOLD};box-shadow:inset 0 0 0 4px {OB},inset 0 0 0 5px {GOLD}66;text-align:center;">'
             f'<div style="font-family:{SERIF};font-size:1.2rem;font-style:italic;color:{IV};line-height:1.4;">&#8220;I take nothing that is not freely yielded.&#8221;</div>'
             f'<div style="margin-top:8px;font-size:.72rem;letter-spacing:.24em;color:{GOLD};">&#8212; HADES &#183; AIDONEUS</div></div>')
    def bar(lab, v, c): return (f'<div style="margin:8px 0;"><div style="display:flex;justify-content:space-between;font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;"><b style="color:{IV};">{lab}</b><span style="color:{c};">{v}%</span></div>'
                                f'<div style="height:10px;margin-top:4px;border-radius:5px;background:#1f1a26;border:1px solid #ffffff14;"><div style="width:{v}%;height:100%;border-radius:5px;background:linear-gradient(90deg,{c}88,{c});box-shadow:0 0 8px {c}88;"></div></div></div>')
    stats = card("Stat bars", bar("Sovereignty", 92, GOLD) + bar("Restraint", 80, CRIM) + bar("Spring", 55, EM) + bar("Mystery", 80, SIL))
    ribbons = "".join(f'<span style="display:inline-block;margin:4px;padding:6px 14px;border-radius:2px;background:linear-gradient(180deg,{c},{c}aa);border:1px solid {GOLD}88;font-family:{SERIF};font-size:.78rem;letter-spacing:.1em;color:{IV};box-shadow:0 3px 8px #000a;">{x}</span>'
                      for x, c in [("&#10022; Obsidian Throne", CRIM), ("&#10022; Basalt Seat", EM), ("&#10022; Saffron Veil", "#4a3a78"), ("&#10022; Golden Sickle", "#6e4e16")])
    banner = f'<!-- ANIMATED GIF BANNER OPTION: swap EXAMPLE_03 (still) for EXAMPLE_13 (GIF) --><div style="margin:18px 0;border-radius:10px;overflow:hidden;border:1px solid {GOLD}88;">{img(U(13), "animated banner")}</div>'
    inner = f'<div style="max-width:520px;margin:0 auto;padding:0 10px;">{banner}{div1}{quote}{div2}{stats}{div3}<div style="text-align:center;margin:14px 0;">{ribbons}</div>{div1}</div>'
    return wrap("Hades &amp; Persephone Blocks", "Dividers &#183; quotes &#183; stats &#183; ribbons", inner)

# ---------- 11 Helper bubble (card-safe) ----------
def helper():
    sprite = (f'<div style="width:96px;height:96px;border-radius:50%;overflow:hidden;border:2px solid {GOLD};box-shadow:0 0 0 4px {OB},0 0 18px {GOLD}66;'
              f'display:grid;grid-template-columns:minmax(0,1fr);animation:custom-flicker 3s infinite;">'
              f'<!-- Option A (default): animated blink GIF EXAMPLE 14. Option B: delete the GIF img and keep the two stills; the blink still overlays on a timer. -->'
              f'<img src="{U(14)}" alt="helper" style="grid-area:1/1;display:block;width:100%;height:auto;margin:0;border:0;">'
              f'</div>')
    alt = (f'<div style="width:72px;height:72px;margin:10px auto 0;border-radius:50%;overflow:hidden;border:2px solid {EM};display:grid;grid-template-columns:minmax(0,1fr);">'
           f'<img src="{U(11)}" alt="open eyes" style="grid-area:1/1;display:block;width:100%;height:auto;margin:0;border:0;">'
           f'<img src="{U(12)}" alt="blink" style="grid-area:1/1;display:block;width:100%;height:auto;margin:0;border:0;animation:custom-light-off 4s steps(2,end) infinite;animation-direction:reverse;"></div>'
           f'<div style="text-align:center;font-size:.72rem;color:{MUT};margin-top:4px;">Option B &#183; two stills (Example 11 + 12)</div>')
    bubble = (f'<details name="uw-helper" style="max-width:520px;margin:0 auto;"><summary style="{SUM}pointer-events:auto;"><div style="display:flex;justify-content:flex-end;align-items:center;gap:12px;padding:6px 10px;">'
              f'<span style="padding:8px 14px;border-radius:16px 16px 4px 16px;background:{OB2};border:1px solid {GOLD}88;font-size:.85rem;color:{IV};">Psst&#8230; tap me!</span>{sprite}</div></summary>'
              f'<div style="margin:4px 10px 0;padding:14px 16px;border-radius:16px 4px 16px 16px;background:linear-gradient(180deg,{OB2},{OB});border:1px solid {GOLD};box-shadow:0 8px 20px #000c;font-size:.92rem;line-height:1.55;color:{IV};pointer-events:auto;">'
              f'<b style="font-family:{SERIF};color:{GOLD};">Hecate</b><br>I keep the crossroads torch. Example helper speech: point readers to the openers, the music, or the lorebook. '
              f'<a href="https://janitorai.com" target="_blank" rel="noopener noreferrer" style="color:{GOLD};pointer-events:auto;">Example link</a>{alt}</div></details>')
    return wrap("Hecate&#39;s Helper Bubble", "Card-safe &#183; tap the sprite", bubble)

# ---------- 12 Relic doors ----------
def relic_doors():
    G = "uw-doors"
    DW, DH = 30, 36
    gifts = [(1, "Gold of Plouton"), (2, "Silver of Styx"), (9, "Lyre of the Mysteries"), (10, "Saffron Veil"), (5, "Garnet Seed"), (7, "Key of the Vault")]
    idle = f'<div style="height:{2*DH+6}cqw;"></div><div style="height:66cqw;border-radius:2cqw;border:.3cqw dashed {GOLD}55;display:flex;align-items:center;justify-content:center;{t(3,400,MUT)}text-align:center;">Open a vault door</div>'
    out = [base(idle)]
    for i, (n, nm) in enumerate(gifts):
        c, r = i % 3, i // 3
        sx, sy = c * 35, r * (DH + 3)
        summ = (f'<div style="height:{DH}cqw;box-sizing:border-box;border-radius:14cqw 14cqw 1.4cqw 1.4cqw;background:linear-gradient(180deg,#2a2210,#120e06);border:.5cqw solid {GOLD};'
                f'box-shadow:inset 0 0 0 1cqw #0b0a0f,inset 0 0 0 1.3cqw {GOLD}66,0 1cqw 2cqw #000c;text-align:center;padding-top:9cqw;">'
                f'<b style="display:block;font-family:{SERIF};{t(8,700,GOLD)}text-shadow:0 0 2cqw {GOLD}88;">{["I","II","III","IV","V","VI"][i]}</b>'
                f'<i style="display:inline-block;width:3cqw;height:3cqw;margin-top:3cqw;border-radius:50%;background:{CRIM};box-shadow:0 0 1.4cqw {CRIM};animation:custom-flicker 2s infinite;"></i></div>')
        body = (f'<div style="height:66cqw;box-sizing:border-box;padding:3cqw;border-radius:2cqw;background:radial-gradient(circle at 50% 20%,#2a2433,{OB});border:.4cqw solid {GOLD};text-align:center;">'
                f'<div style="width:42cqw;margin:0 auto;border-radius:1.6cqw;overflow:hidden;border:.3cqw solid {GOLD}88;">{img(U(n))}</div>'
                f'<div style="margin-top:2cqw;font-family:{SERIF};{t(4,700,GOLD)}">{nm}</div><div style="{t(2.8,400,SIL)}">Example reveal text, a secret, a gift, or a bonus link.</div></div>')
        out.append(layer(G, sx, sy, DW, DH, summ, 0, 2*DH + 6, 100, body))
    return wrap("Vault of Plouton: Relic Doors", "Six doors &#183; one secret each", stage("".join(out)))

# ---------- Showcase card ----------
def showcase():
    spec = importlib.util.spec_from_file_location("bp", ROOT / "tools/generators/build_phone.py")
    bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
    phone = bp.Builder(bp.JANITOR).card_inner()
    hero = (f'<div style="max-width:560px;margin:0 auto 10px;border-radius:12px;overflow:hidden;border:1px solid {GOLD}88;box-shadow:0 0 24px {GOLD}33;">{img(U(13), "banner")}</div>'
            f'<div style="text-align:center;padding:8px 10px;"><div style="font-family:{SERIF};font-size:.62rem;letter-spacing:.3em;color:{GOLD};">QUEEN &#183; DESCENT &#183; RECOGNITION &#183; SOVEREIGNTY</div>'
            f'<div style="font-family:{SERIF};font-size:1.9rem;color:{IV};">Hades &amp; Persephone</div><div style="font-style:italic;color:{SIL};">No sun commands here, yet nothing withers without purpose.</div></div>')
    gdiv = f'<div style="max-width:520px;margin:18px auto;">{img(U(15), "divider")}</div>'
    juke = jukebox_inner_only()
    dos = f'<div style="max-width:520px;margin:0 auto;padding:0 8px;">{dossier_tabs_only()}</div>'
    body = (hero + strip_wrap(song_header()) + gdiv + phone + gdiv + aura() + gdiv + juke + gdiv + dos +
            f'<div style="text-align:center;margin:22px 0 0;font-family:{SERIF};font-size:.7rem;letter-spacing:.3em;color:{GOLD};">&#10022; FOOTER TEXT &#10022;</div>')
    return (f'<div style="background:{OB};color:{IV};font-family:{SANS};">'
            f'<p style="text-align:center;margin:16px 12px;">Your one-line listing hook goes here.</p>{body}<div style="height:20px;"></div></div>')
def strip_wrap(h): return h
def jukebox_inner_only():
    w = jukebox(); a = w.index('<div style="container-type'); return w[a:w.rindex('</div>')]
def dossier_tabs_only():
    w = dossier(); a = w.index('<div style="display:grid'); return w[a:w.rindex('</div></div>')]

FILES = {
    "widgets/02-aura-photo-frame/aura-frame.html": aura, "widgets/03-desktop-computer/computer.html": computer,
    "widgets/04-animated-jukebox/jukebox.html": jukebox, "widgets/05-record-player/record-player.html": record_player,
    "widgets/06-spotify-music-player/spotify-player.html": spotify, "widgets/07-top-song-header/song-header.html": song_header,
    "widgets/08-photo-gallery/gallery.html": gallery, "widgets/09-profile-tabs-dossier/dossier-tabs.html": dossier,
    "widgets/10-dividers-quotes-stats/blocks.html": blocks, "widgets/11-helper-bubble-card/helper-bubble-card.html": helper,
    "widgets/12-advent-relic-doors/relic-doors.html": relic_doors, "cards/underworld-showcase-card/description.html": showcase,
}
PREVIEW = ('<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           '<style>body{margin:0;background:#050407}.s{max-width:600px;margin:0 auto;padding:16px 8px}summary::-webkit-details-marker{display:none}'
           '@keyframes custom-flicker{0%{opacity:1}80%{opacity:.8}to{opacity:1}}@keyframes custom-light-off{to{opacity:.15}}@keyframes loading{to{transform:rotate(360deg)}}</style></head><body><div class="s">__C__</div></body></html>')
NAMES = {"%02d" % i: f for i, f in enumerate(["", "example-01-avatar-hades.png","example-02-avatar-persephone.png","example-03-banner-underworld.png","example-04-banner-spring.png","example-05-portrait-1.png","example-06-portrait-2.png","example-07-portrait-3.png","example-08-phone-wallpaper.png","example-09-album-1.png","example-10-album-2.png","example-11-helper-open.png","example-12-helper-blink.png","example-13-gif-banner.gif","example-14-gif-helper-blink.gif","example-15-gif-divider.gif"]) if i}
def main():
    prev = ROOT / "docs/previews"; prev.mkdir(parents=True, exist_ok=True)
    for rel, fn in FILES.items():
        p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True)
        h = fn(); p.write_text(h, encoding="utf-8")
        loc = h
        for k, f in NAMES.items(): loc = loc.replace("{{EXAMPLE_%s_URL}}" % k, "../../assets/" + f)
        (prev / (p.parent.name + ".html")).write_text(PREVIEW.replace("__C__", loc), encoding="utf-8")
        print(rel, len(h))
if __name__ == "__main__":
    main()
