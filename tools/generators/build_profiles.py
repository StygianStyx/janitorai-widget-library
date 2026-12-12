#!/usr/bin/env python3
"""Builds the PROFILE-PAGE templates (profiles/). Profile pages allow <style> and CSS animations. CC0."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
def U(n): return "{{EXAMPLE_%02d_URL}}" % n
STYLE = """<style>
/* ===== PROFILE-PAGE ONLY: Underworld & Spring theme (Hades & Persephone). Do NOT paste <style> into a character card. ===== */
.uw{--ob:#0b0a0f;--ob2:#16131c;--gold:#d4af37;--crim:#8b1e3f;--em:#2e6f52;--sil:#c9ccd6;--iv:#f3ead8;
  position:relative;overflow:hidden;max-width:860px;margin:0 auto;padding:28px 18px 40px;background:radial-gradient(circle at 50% 0%,#1d1824,var(--ob) 60%);
  color:var(--iv);font-family:-apple-system,'Segoe UI',Nunito,sans-serif;border:1px solid #d4af3755;border-radius:18px;box-shadow:0 0 40px #000}
.uw *{box-sizing:border-box}
.uw-dust{position:absolute;inset:0;pointer-events:none;background-image:radial-gradient(circle,#d4af37cc 0 1.5px,transparent 2px),radial-gradient(circle,#f2b8c6aa 0 2px,transparent 2.5px);
  background-size:120px 160px,210px 240px;animation:uwDrift 18s linear infinite;opacity:.55}
@keyframes uwDrift{from{background-position:0 0,0 0}to{background-position:60px 320px,-80px 480px}}
.uw h2{font-family:'Cinzel',Georgia,serif;color:var(--gold);letter-spacing:.14em;text-align:center;font-weight:600;margin:34px 0 14px}
.uw-head{display:grid;grid-template-columns:200px 1fr;gap:22px;align-items:center}
.uw-arch{border-radius:100px 100px 12px 12px;overflow:hidden;border:2px solid var(--gold);box-shadow:0 0 0 5px var(--ob),0 0 0 6px #d4af3766,0 0 30px #d4af3744}
.uw-arch img{display:block;width:100%}
.uw-name{font-family:'Cinzel',Georgia,serif;font-size:2.4rem;color:var(--iv);text-shadow:0 0 18px #d4af3788;animation:uwGlow 4s ease-in-out infinite}
@keyframes uwGlow{50%{text-shadow:0 0 30px #d4af37cc}}
.uw-sub{color:var(--gold);letter-spacing:.3em;font-size:.72rem;text-transform:uppercase}
.uw-shelf{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;padding:14px;border-bottom:6px solid #6e4e16;background:linear-gradient(180deg,transparent 70%,#2a1d0c)}
.uw-relic{text-align:center;transition:transform .3s}.uw-relic:hover{transform:translateY(-6px)}
.uw-relic img{width:100%;border-radius:10px;border:1px solid #d4af3788;box-shadow:0 6px 14px #000}
.uw-relic span{display:block;font-size:.75rem;color:var(--sil);margin-top:6px}
.uw-vine{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.uw-vine a{display:inline-block;padding:10px 18px;border-radius:999px;border:1px solid var(--gold);color:var(--iv);text-decoration:none;background:linear-gradient(90deg,#2e6f5244,#8b1e3f44);transition:.3s}
.uw-vine a:hover{background:var(--gold);color:var(--ob);box-shadow:0 0 18px #d4af37}
.uw-letter{max-width:620px;margin:0 auto;padding:26px 30px;background:linear-gradient(180deg,#f7f1e3,#e9dcc0);color:#2a1d10;border-radius:4px;font-family:Georgia,serif;line-height:1.7;box-shadow:0 10px 30px #000,inset 0 0 40px #b8955a55}
.uw-letter b{color:var(--crim)}
.uw-rib{display:flex;align-items:center;gap:14px;margin:10px 0;padding:10px 14px;border-radius:10px;background:linear-gradient(90deg,var(--crim),#4a1022);border:1px solid #d4af3766}
.uw-rib:nth-child(even){background:linear-gradient(90deg,var(--em),#163a2b)}
.uw-rib img{width:54px;border-radius:6px}.uw-rib .uw-play{margin-left:auto;padding:4px 12px;border:1px solid #d4af37;border-radius:999px;color:#d4af37;text-decoration:none}
.uw-doors{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.uw-doors details summary{list-style:none;cursor:pointer;height:120px;border-radius:60px 60px 8px 8px;border:2px solid var(--gold);background:linear-gradient(180deg,#2a2210,#120e06);
  display:flex;align-items:center;justify-content:center;font-family:'Cinzel',serif;font-size:2rem;color:var(--gold);transition:.3s}
.uw-doors details summary::-webkit-details-marker{display:none}
.uw-doors details summary:hover{box-shadow:0 0 22px #d4af3799}
.uw-doors details[open] summary{background:linear-gradient(180deg,#8b1e3f,#2a0a14)}
.uw-doors details div{padding:10px;font-size:.85rem;color:var(--sil);text-align:center}
.uw-banner img{display:block;width:100%;border-radius:14px;border:1px solid #d4af3788}
.uw-helper{position:fixed;right:18px;bottom:18px;z-index:50;display:flex;align-items:flex-end;gap:10px}
.uw-helper .bub{max-width:220px;padding:10px 14px;border-radius:14px 14px 4px 14px;background:var(--ob2);border:1px solid var(--gold);font-size:.85rem;opacity:0;transform:translateY(8px);transition:.3s}
.uw-helper:hover .bub{opacity:1;transform:none}
.uw-sprite{position:relative;width:96px;height:96px;border-radius:50%;overflow:hidden;border:2px solid var(--gold);box-shadow:0 0 18px #d4af3788;animation:uwBob 3s ease-in-out infinite}
.uw-sprite img{position:absolute;inset:0;width:100%;height:100%}
.uw-sprite .blink{animation:uwBlink 4s infinite}
@keyframes uwBlink{0%,92%,100%{opacity:0}94%,97%{opacity:1}}
@keyframes uwBob{50%{transform:translateY(-6px)}}
.uw-foot{margin-top:34px;text-align:center;font-family:'Cinzel',serif;letter-spacing:.3em;font-size:.72rem;color:var(--gold)}
@media(max-width:600px){.uw-head{grid-template-columns:1fr}.uw-shelf{grid-template-columns:repeat(2,1fr)}.uw-doors{grid-template-columns:repeat(2,1fr)}}
</style>"""
SECTIONS = [
 ("01-header", "HEADER", f'''<div class="uw-head"><div class="uw-arch"><img src="{U(5)}" alt="portrait (EXAMPLE 5, 3:4)"></div>
<div><div class="uw-sub">Keeper of the oikos &#183; Underworld &amp; Spring</div><div class="uw-name">Your Name</div>
<p>A short bio line. Bots, myths and a pomegranate or two. No sun commands here, yet nothing withers without purpose.</p></div></div>'''),
 ("02-relic-shelf", "RELIC SHELF", f'''<h2>&#10022; Relic Shelf &#10022;</h2><div class="uw-shelf">
<a class="uw-relic" href="https://janitorai.com"><img src="{U(1)}" alt=""><span>Hades</span></a>
<a class="uw-relic" href="https://janitorai.com"><img src="{U(2)}" alt=""><span>Persephone</span></a>
<a class="uw-relic" href="https://janitorai.com"><img src="{U(9)}" alt=""><span>The Mysteries</span></a>
<a class="uw-relic" href="https://janitorai.com"><img src="{U(10)}" alt=""><span>Melino&euml;&#39;s Crossroads</span></a></div>'''),
 ("03-vine-links", "VINE LINKS", '''<h2>&#10022; Vine Links &#10022;</h2><div class="uw-vine">
<a href="https://example.com">&#127800; Link one</a><a href="https://example.com">&#127925; Link two</a><a href="https://example.com">&#128142; Link three</a><a href="https://example.com">&#128172; Link four</a></div>'''),
 ("04-sovereign-letter", "SOVEREIGN LETTER", '''<h2>&#10022; A Letter &#10022;</h2><div class="uw-letter">
<p>Dear reader,</p><p>Write a welcome note here. <b>Nothing is taken that is not freely yielded</b>: say what your bots are about, what you take requests for, and how to reach you.</p><p>&#8212; Your Name</p></div>'''),
 ("05-music-ribbons", "MUSIC RIBBONS", f'''<h2>&#10022; Music &#10022;</h2>
<div class="uw-rib"><img src="{U(9)}" alt=""><b>Toccata and Fugue in D minor &#183; Bach</b><!-- profile pages do not play audio players: this is a plain link to a real public-domain mp3; replace with your own --><a class="uw-play" href="https://files.catbox.moe/18oxaz.mp3" target="_blank" rel="noopener">&#9654; Listen</a></div>
<div class="uw-rib"><img src="{U(10)}" alt=""><b>Clair de Lune &#183; Debussy (Goedhart, CC BY)</b><a class="uw-play" href="https://files.catbox.moe/di3lqr.mp3" target="_blank" rel="noopener">&#9654; Listen</a></div>'''),
 ("06-vault-doors", "VAULT DOORS", f'''<h2>&#10022; Vault Doors &#10022;</h2><div class="uw-doors">
''' + "\n".join(f'<details><summary>{r}</summary><div>Secret {i+1}: a bonus, a link or a sneak peek.</div></details>' for i, r in enumerate(["I","II","III","IV","V","VI"])) + '</div>'),
 ("07-banner", "BANNER", f'''<h2>&#10022; Banner &#10022;</h2><div class="uw-banner"><!-- animated GIF banner EXAMPLE 13 (or the still EXAMPLE 3 / 4) --><img src="{U(13)}" alt="banner"></div>'''),
 ("08-helper-bubble", "HELPER BUBBLE", f'''<div class="uw-helper"><div class="bub">Hi! I&#39;m your guide. Hover me for tips.</div>
<div class="uw-sprite"><img src="{U(11)}" alt="helper"><img class="blink" src="{U(12)}" alt=""></div></div>
<!-- One-image alternative: replace the two imgs with <img src="{U(14)}"> (EXAMPLE 14 is an animated blink GIF). -->'''),
 ("09-footer", "FOOTER", f'''<div style="margin-top:26px"><img src="{U(15)}" alt="divider" style="display:block;width:100%"></div><div class="uw-foot">&#10022; Made with love from the Underworld &#10022;</div>'''),
]
def main():
    d = ROOT / "profiles/underworld-spring-profile"; (d / "sections").mkdir(parents=True, exist_ok=True)
    body = []
    for slug, lab, html in SECTIONS:
        block = f"<!-- ===== START: {lab} (delete from here to END to remove) ===== -->\n{html}\n<!-- ===== END: {lab} ===== -->"
        body.append(block)
        (d / "sections" / f"{slug}.html").write_text(f"<!-- PROFILE-PAGE ONLY. Paste inside the <div class=\"uw\"> wrapper from 00-style-and-wrapper.html -->\n{block}\n", encoding="utf-8")
    (d / "sections" / "00-style-and-wrapper.html").write_text(
        "<!-- PROFILE-PAGE ONLY. Paste this <style> once, then put sections between the wrapper div tags. -->\n" + STYLE +
        '\n<div class="uw"><div class="uw-dust"></div>\n<!-- sections go here -->\n</div>\n', encoding="utf-8")
    full = ("<!--\n  UNDERWORLD & SPRING PROFILE TEMPLATE (Hades & Persephone)  |  PROFILE-PAGE ONLY  |  CC0\n"
            "  Paste the whole file into your JanitorAI profile editor. Swap the example image URLs for your own images.\n-->\n"
            + STYLE + '\n<div class="uw"><div class="uw-dust"></div>\n' + "\n\n".join(body) + "\n</div>\n")
    (d / "profile.html").write_text(full, encoding="utf-8")
    h = ROOT / "profiles/helper-bubble-profile"; h.mkdir(parents=True, exist_ok=True)
    hs = STYLE.split(".uw-helper{")[0].split("/* =====")[0] + "<style>\n" + "\n".join(l for l in STYLE.splitlines() if l.startswith((".uw-helper", ".uw-sprite", "@keyframes uwBlink", "@keyframes uwBob", "  --"))) + "\n.uw-helper{--ob2:#16131c;--gold:#d4af37;color:#f3ead8;font-family:sans-serif}\n</style>"
    hs = hs.replace("<style>\n<style>", "<style>")
    (h / "helper-bubble.html").write_text("<!-- PROFILE-PAGE ONLY: CSS-animated blinking corner helper. Open eyes = EXAMPLE 11, blink = EXAMPLE 12 (or one GIF: EXAMPLE 14). -->\n" + hs.strip() + "\n" + SECTIONS[7][2] + "\n", encoding="utf-8")
    # preview
    loc = full
    names = {"01":"example-01-avatar-hades.png","02":"example-02-avatar-persephone.png","03":"example-03-banner-underworld.png","04":"example-04-banner-spring.png","05":"example-05-portrait-1.png","06":"example-06-portrait-2.png","07":"example-07-portrait-3.png","08":"example-08-phone-wallpaper.png","09":"example-09-album-1.png","10":"example-10-album-2.png","11":"example-11-helper-open.png","12":"example-12-helper-blink.png","13":"example-13-gif-banner.gif","14":"example-14-gif-helper-blink.gif","15":"example-15-gif-divider.gif"}
    for k, f in names.items(): loc = loc.replace("{{EXAMPLE_%s_URL}}" % k, "../../assets/" + f)
    (ROOT / "docs/previews/underworld-spring-profile.html").write_text('<!DOCTYPE html><meta charset="utf-8"><body style="margin:0;background:#050407;padding:16px">' + loc, encoding="utf-8")
    print("ok")
if __name__ == "__main__":
    main()
