#!/usr/bin/env python3
"""Writes the v2 READMEs, profile notes, LICENSE preface and root README sections."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
M = json.load(open(ROOT / "tools/image_urls.json")); U = lambda n: M["EXAMPLE_%02d_URL" % n]
CARD_RULE = "Card-safe: inline CSS only, layers stacked with \"display:grid\" + \"grid-area:1/1\" and exclusive \"<details name>\", \"pointer-events:auto\" on every open panel and audio tag. Checked by \"tools/validate_card_html.py\" (0 errors).".replace('"', "\u0060")
W = [
 ("13-modular-phone", "modular-phone.html", "Persephone's Phone, Modular (stretching)", 8, "A phone that grows taller when an app opens, so long chats, playlists and notes never scroll. 8 apps (Messages with Styx remembering the Meadow of Enna, Photos, Notes, Music, Calendar with *Fri: Ambrosia in bed with Hades*, Maps of the five rivers, Garden, Settings). Tap the home bar to close.", "Use **01-locked-phone** if you want one fixed size and aspect in every state; use this one if you want it to stretch."),
 ("14-phone-plus-casting-frame", "phone-casting-frame.html", "Persephone's Phone + Casting Aura Frame (linked combo)", 5, "The phone and an Aura-style digital photo frame in one widget. Tap a photo in the phone's Photos app: it opens full screen inside the phone **and** casts to the frame below at the same time (fixed 28.1cqw photo tracks, no bezel bleed). Includes Messages, Notes, Music with 12 public-domain/CC tracks, Calendar, Oracle feed, Treasury, Seasons, Settings, Profile, Openers and Bot Info.", "Want them separate? **01-locked-phone** is the phone on its own and **02-aura-photo-frame** is the frame on its own, for independent use. **14** is the linked casting combo."),
 ("15-ferry-departures-board", "ferry-board.html", "Styx & Acheron Ferry Departures Board", 3, "A split-flap departures board. Each row is a crossing (Asphodel, Elysium, Isles of the Blessed, Hall of Hades, the Crossroads, Phlegethon) that opens a boarding pass with lore and a playable track.", "Great as an openers menu: one row per greeting."),
 ("16-xenia-wristband", "wristband.html", "Xenia Guest-Right Wristband", 4, "A shimmering access wristband. Tap it for the law of xenia (enter with invitation, leave with permission, respect the house's boundaries) and three access tiers.", "Swap the tiers for your card's VIP levels, factions or relationship stages."),
 ("17-moirai-pull-card", "pull-cards.html", "Moirai Fate Pull-Card Deck", 9, "Six face-down cards. Pull one and the Fates reveal it: The Pomegranate, The Bident, The Saffron Veil, The Ivy Crown, The Golden Sickle, The Silver Obol.", "Use for fortunes, random prompts or \"who's into you tonight\" draws."),
 ("18-obol-scratch-ticket", "scratch-ticket.html", "Plouton's Silver Obol Scratch Ticket", 10, "A gold-framed ticket with six shimmering silver scratch spots. Each reveals a prize (a fountain of obols, a free crossing, a triple belly rub from Cerberus...).", "Swap the prizes for scenario hooks or bonus content."),
 ("19-underworld-stamp-board", "stamp-board.html", "Five-Rivers Stamp Board", 1, "A passport board with ten round stamps (Styx, Acheron, Cocytus, Phlegethon, Lethe, Asphodel, Elysium, Cerberus, Xenia, Throne). Honor system: if it happened in your chat, claim it.", "Works as achievement badges for any bot."),
 ("20-chthonic-mood-ring", "mood-ring.html", "Chthonic Resonance Mood Ring", 2, "An animated swirling ring plus six glowing stones. Each stone tells you what the color means for the household tonight.", "Use for a character's mood, a relationship meter or a weather/status dial."),
 ("21-treasury-vault-lock", "vault-lock.html", "Plouton's Treasury Vault Lock", 9, "A vault door and four combination codes. Only one opens the treasury (hint: count the seeds); the wrong ones make Cerberus growl.", "Hide a secret, an NSFW toggle note or bonus lore behind the right code."),
 ("22-radio-ticker", "ticker.html", "Radio Asphodel News Ticker", 3, "A scrolling ON AIR news ticker with a blinking live light.", "Put world news, rumors or patch notes in it."),
 ("23-cerberus-pet", "cerberus.html", "Cerberus, Pet Widget", 1, "Three bouncing heads and four interactions (Pet, Treat, Belly Rub, Say Sit), each with its own reaction.", "Swap in any pet or mascot."),
 ("24-asphodel-notice-board", "notice-board.html", "Asphodel Notice Board", 4, "A corkboard of tear-off flyers. Tap one to read the back.", "Use for side quests, events or world flavor."),
 ("25-crossroads-corkboard", "crossroads.html", "Hecate's Crossroads Corkboard & Rumor Mill", 11, "Red-string pairs (what the myths got wrong: Zeus's smear, Demeter & Persephone, Zagreus & Dionysus) plus a four-card rumor mill.", "Use for relationship maps and gossip."),
 ("26-ledger-gauges", "gauges.html", "Ledger of Souls Gauges", 7, "Four shimmering gauges (Asphodel, Elysium, the Wandering, the Lethe queue) that open into notes.", "Use for stats, affection, corruption or any meter."),
 ("27-five-rivers-map", "rivers-map.html", "The Five Rivers Map", 3, "A pinned route along the banks (Acheron, Styx, Cocytus, Phlegethon, Lethe, Isles of the Blessed). Each stop opens with lore and a playable track.", "Use for locations, a bar crawl or a travel route."),
 ("28-symposium-menu", "menu.html", "Symposium Menu", 10, "A chalkboard drinks menu: Nectar of Olympus, The Six Seeds, Lethe Spritz, Dionysus Reborn, Saffron Veil, Ambrosia (Friday only).", "Use for a bar, cafe or shop menu."),
 ("29-household-group-chat", "group-chat.html", "Household Group Chat", 2, "A static group-chat mockup of the Underworld family planning Friday.", "Quick personality showcase for an ensemble cast."),
 ("30-ferry-receipt", "receipt.html", "Charon Ferry Receipt", 3, "A paper receipt that unrolls when tapped, barcode included.", "Use for a purchase, a contract or a funny itemized list."),
]
def widget_readme(folder, f, title, img, desc, tip):
    return (f"# {title}\n\n<p align=\"center\"><img src=\"{U(img)}\" width=\"220\"></p>\n\n{desc}\n\n"
            f"**File to copy:** [\u0060{f}\u0060]({f}) (open it, click **Raw**, copy everything, paste into your character's Description)\n\n"
            f"> {tip}\n\n{CARD_RULE}\n\nImages are live JanitorAI Media Library examples; audio is public-domain / CC example music (credits in the root README). Swap both for your own.\n\nCC0: use, edit, remix and paste it anywhere, no credit needed.\n")
for row in W:
    (ROOT / "widgets" / row[0] / "README.md").write_text(widget_readme(*row), encoding="utf-8")

TABLE = """## Profiles vs. Character Cards: what JanitorAI allows & strips

| | Profile pages | Character cards (Description) |
|---|---|---|
| **Allowed** | \u0060<style>\u0060 blocks, CSS classes, \u0060@keyframes\u0060 animations, \u0060position: fixed/absolute/relative\u0060, \u0060z-index\u0060, \u0060transform\u0060, page-wide CSS theming | playable \u0060<audio>\u0060 tags (direct mp3 links), exclusive \u0060<details name="...">\u0060 tabs, inline CSS with \u0060display:grid\u0060 + \u0060grid-area:1/1\u0060 layering, Janitor's built-in keyframe names (\u0060loading\u0060, \u0060dot\u0060, \u0060custom-flicker\u0060...) |
| **Stripped / blocked** | playable \u0060<audio>\u0060 players (music won't play inline on a profile: use plain links there and put real players on your cards), \u0060<script>\u0060 | \u0060<style>\u0060 blocks, \u0060class=\u0060, \u0060@keyframes\u0060, \u0060position: absolute/relative/fixed/sticky\u0060, \u0060z-index\u0060, \u0060top/left/right/bottom\u0060, \u0060transform\u0060, \u0060clip-path\u0060, \u0060<svg>\u0060, \u0060conic-gradient\u0060, \u0060object-fit\u0060, \u0060overflow:visible\u0060, \u0060<script>\u0060 |

**Rule of thumb:** profile templates (\u0060profiles/\u0060) are for looks; card widgets (\u0060widgets/\u0060, \u0060cards/\u0060, \u0060nightmare-before-christmas/card-widgets/\u0060) are for music and interactive pieces. None of the profile templates here contain \u0060<audio>\u0060 tags; where a profile shows music, it uses plain links.
"""
(ROOT / "profiles" / "README.md").write_text("# Profile-page templates (PROFILE-PAGE ONLY)\n\nPaste these into your **JanitorAI profile editor**, not into a character card.\n\n| Template | Folder |\n|---|---|\n"
    "| Underworld & Spring Profile | [\u0060underworld-spring-profile/\u0060](underworld-spring-profile) |\n| Blinking Corner Helper | [\u0060helper-bubble-profile/\u0060](helper-bubble-profile) |\n"
    "| Nightmare Before Christmas Profile | [\u0060nightmare-before-christmas/\u0060](nightmare-before-christmas) |\n\n" + TABLE + "\nCC0: use, edit, remix and paste without credit.\n", encoding="utf-8")
REM = "\n\n> 📌 **Profile vs. card reminder:** profile pages allow \u0060<style>\u0060, classes, keyframes, \u0060position\u0060, \u0060z-index\u0060 and \u0060transform\u0060, but they **do not play \u0060<audio>\u0060** (use plain links). Character cards play audio but strip all of that CSS. Full table: [\u0060profiles/README.md\u0060](../README.md).\n"
for d in ["underworld-spring-profile", "helper-bubble-profile"]:
    p = ROOT / "profiles" / d / "README.md"; s = p.read_text(encoding="utf-8")
    s = s.replace("Swap the two audio URLs for your own.", "The Music Ribbons use plain \u0060▶ Listen\u0060 links (profile pages don't play \u0060<audio>\u0060); swap the two mp3 links for your own.")
    if "Profile vs. card reminder" not in s: s = s.rstrip() + REM
    p.write_text(s, encoding="utf-8")
(ROOT / "profiles" / "nightmare-before-christmas" / "README.md").write_text(
    f"# Nightmare Before Christmas Profile (PROFILE-PAGE ONLY)\n\n<p align=\"center\"><img src=\"{U(3)}\" width=\"380\"></p>\n\n"
    "> ⚠️ For your JanitorAI **profile page** only. It uses a \u0060<style>\u0060 block, classes and CSS animations, which profile pages allow and character cards strip.\n\n"
    "A gothic-holiday Halloween Town Christmas profile: snow and sleigh decor, header with arched portrait, Gift Shelf, Ornament Tree links, a Letter, Carol Ribbons, Advent Doors, a banner, a blinking two-helper bubble and a footer. Every section sits between \u0060START\u0060 / \u0060END\u0060 comments so you can cut pieces out.\n\n"
    "**File to copy:** [\u0060profile.html\u0060](profile.html)\n\nImages are already live JanitorAI Media Library examples (EXAMPLE 3, 5, 11, 12). Swap them for your own art.\n\n"
    "Want the matching card widgets (jukebox, record player, players, presents, carol ribbons, advent doors with real audio)? See [\u0060nightmare-before-christmas/\u0060](../../nightmare-before-christmas)." + REM + "\nCC0: no credit needed.\n", encoding="utf-8")

NB = [("nbc-animated-jukebox.html", "Animated Jukebox", "Cabinet bulbs pulse, records stay in their slots; tap one and it drops onto the spinning turntable below with a playable track."),
      ("nbc-record-player.html", "Gothic Record Player", "Four wrapped-present records; unwrap one and it spins on a wood-grain deck with tonearm and audio."),
      ("nbc-example-players.html", "Example Players", "Three compact styles, no plain dropdowns: candy-cane bar players, gift-tag minis and a peppermint now-playing card with equalizer bars."),
      ("nbc-present-buttons.html", "Present Buttons", "Three wrapped presents that unwrap into an image, a note and a big candy-colored link button."),
      ("nbc-carol-ribbons.html", "Carol Ribbons", "Striped ribbons that open into a carol verse and a playable track."),
      ("nbc-advent-doors.html", "Advent Doors", "Six glowing numbered doors for rules, bio, blocklist, news and more.")]
rows = "".join(f"| **{t}** | [\u0060{f}\u0060](card-widgets/{f}) | {d} |\n" for f, t, d in NB)
(ROOT / "nightmare-before-christmas" / "README.md").write_text(
    "# 🎃 Nightmare Before Christmas Collection 🎄\n\n<p align=\"center\"><b>Gothic-holiday card widgets</b> &#183; candy-cane bars &#183; peppermint discs &#183; pulsing bulbs &#183; wrapped presents</p>\n\n"
    "Halloween Town meets Christmas Town. Every file in [\u0060card-widgets/\u0060](card-widgets) is a standalone **character-card** widget: zero banned CSS, \u0060pointer-events:auto\u0060 on every player, live JanitorAI Media Library example images and real public-domain / CC example audio (credits in the root README). Swap in your own.\n\n"
    "| Widget | File | What it does |\n|---|---|---|\n" + rows +
    "\n**Full profile template:** the Nightmare Before Christmas profile page lives with the other profile templates at [\u0060../profiles/nightmare-before-christmas/\u0060](../profiles/nightmare-before-christmas) (profile pages only, \u0060<style>\u0060 allowed, no audio).\n\n"
    "Animations use Janitor's built-in keyframe names (\u0060loading\u0060 spins the discs, \u0060dot\u0060 pulses bulbs and equalizers). A local previewer may not animate them; they move on Janitor.\n\nCC0: use, edit, remix and paste without credit.\n", encoding="utf-8")

# LICENSE preface
lic = ROOT / "LICENSE"; L = lic.read_text(encoding="utf-8")
PRE = ("=====================================================================\n  IN PLAIN ENGLISH\n=====================================================================\n"
       "Everything in this repository (every template, widget, card, profile, guide\nand line of code) is 100% free under CC0 1.0 Public Domain. You can use, edit,\n"
       "remix, re-upload and paste any of it, for any bot or profile, WITHOUT credit\nor attribution if you don't want to give it. No permission needed.\n\n"
       "The only exception is the third-party demo MP3s linked as example audio:\nthose recordings belong to their performers. Most are public domain or CC0;\n"
       "two are CC BY (Clair de Lune, performed by Laurens Goedhart; Prelude Op. 28\nNo. 4, performed by Ivan Ilic), so if you keep those two tracks, credit\nthose performers. Swap in your own audio and there is nothing to credit.\n"
       "=====================================================================\n\n")
if "IN PLAIN ENGLISH" not in L: lic.write_text(PRE + L, encoding="utf-8")

# Root README
R = (ROOT / "README.md").read_text(encoding="utf-8")
R = R.replace("badge/widgets-12-", "badge/widgets-30_%2B_6_NBC-")
R = R.replace("Copy-paste widgets, profile templates and a full showcase card", "Copy-paste widgets (30 Underworld card widgets plus a 6-piece Nightmare Before Christmas collection), profile templates and a full showcase card")
NEWROWS = "".join(f"| {r[0][:2]} | **{r[2]}** | [\u0060{r[1]}\u0060](widgets/{r[0]}/{r[1]}) | <img src=\"{U(r[3])}\" width=\"150\"> |\n" for r in W)
anchor = R.index("\n\n## 🃏 Full card template")
if "13-modular-phone" not in R:
    R = R[:anchor] + "\n" + NEWROWS.rstrip("\n") + R[anchor:]
    R = R.replace("| 01 | **Persephone's Phone** (standalone, no frame attached)", "| 01 | **Persephone's Phone** (standalone locked phone, fixed size, no frame attached)")
NBSEC = ("\n## 🎃 Nightmare Before Christmas collection\n\nIts own folder: [\u0060nightmare-before-christmas/\u0060](nightmare-before-christmas). Gothic-holiday card widgets (zero banned CSS, real audio):\n\n"
         "| Widget | Copy this file |\n|---|---|\n" + "".join(f"| **{t}** | [\u0060{f}\u0060](nightmare-before-christmas/card-widgets/{f}) |\n" for f, t, d in NB) +
         "\nThe matching **profile page** template is in [\u0060profiles/nightmare-before-christmas/\u0060](profiles/nightmare-before-christmas).\n")
if "## 🎃 Nightmare Before Christmas collection" not in R:
    R = R.replace("\n## 🃏 Full card template", NBSEC + "\n## 🃏 Full card template", 1)
    R = R.replace("| **Blinking Corner Helper** | [\u0060helper-bubble.html\u0060](profiles/helper-bubble-profile/helper-bubble.html) | Fixed corner sprite with a blink and a hover speech bubble |",
                  "| **Blinking Corner Helper** | [\u0060helper-bubble.html\u0060](profiles/helper-bubble-profile/helper-bubble.html) | Fixed corner sprite with a blink and a hover speech bubble |\n| **Nightmare Before Christmas Profile** | [\u0060profile.html\u0060](profiles/nightmare-before-christmas/profile.html) | Snow &amp; sleigh decor, header, gift shelf, ornament links, letter, carol ribbons, advent doors, banner, blinking helpers, footer |")
    R = R.replace("\n## 📖 AniGrok's Guide", "\n### " + TABLE.split("\n", 1)[0].lstrip("# ") + "\n" + TABLE.split("\n", 1)[1] + "\n## 📖 AniGrok's Guide", 1)
    R = R.replace("Every file in \u0060widgets/\u0060 and \u0060cards/\u0060 is inline CSS only", "Every file in \u0060widgets/\u0060, \u0060cards/\u0060 and \u0060nightmare-before-christmas/card-widgets/\u0060 is inline CSS only")
    R = R.replace("├── widgets/               12 standalone card widgets, one folder each\n", "├── widgets/               30 standalone card widgets (01-30), one folder each\n├── nightmare-before-christmas/  6 gothic-holiday card widgets (card-widgets/) + README\n")
    R = R.replace("├── profiles/              profile-page templates (<style> allowed)\n", "├── profiles/              profile-page templates (<style> allowed, no audio):\n│                          underworld-spring-profile/, helper-bubble-profile/, nightmare-before-christmas/\n")
    R = R.replace("Free to copy, edit, re-upload and remix. No credit needed ([CC0](LICENSE)).", "Free to copy, edit, re-upload and remix. No credit needed ([CC0](LICENSE)). Want the phone and frame linked? Use **14**. Want them separate? Use **01** and **02**.")
LICSEC = ("\n## 📜 License\n\n**Use it however you want.** Every template, widget, card, profile and line of code here is **100% CC0 1.0 Public Domain**: use, edit, remix and paste any of it into your bots and profiles **without credit or attribution** if you don't want to give it. No permission needed.\n\n"
          "The only thing with strings attached is the third-party classical demo audio: two of those recordings are CC BY (*Clair de Lune* by Laurens Goedhart; *Prelude Op. 28 No. 4* by Ivan Ilic), so credit those performers if you keep those two tracks. See [Music credits](#-music-credits) and [\u0060LICENSE\u0060](LICENSE).\n")
if "## 📜 License" not in R: R = R.rstrip() + "\n" + LICSEC
(ROOT / "README.md").write_text(R, encoding="utf-8")
print("ok")
