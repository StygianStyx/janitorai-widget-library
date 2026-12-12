# Styx & Acheron Ferry Departures Board

<p align="center"><img src="https://ella.janitorai.com/media-approved/HKJ9FfVoSiWkXg26huSGc.webp" width="220"></p>

A split-flap departures board. Each row is a crossing (Asphodel, Elysium, Isles of the Blessed, Hall of Hades, the Crossroads, Phlegethon) that opens a boarding pass with lore and a playable track.

**File to copy:** [`ferry-board.html`](ferry-board.html) (open it, click **Raw**, copy everything, paste into your character's Description)

> Great as an openers menu: one row per greeting.

Card-safe: inline CSS only, layers stacked with `display:grid` + `grid-area:1/1` and exclusive `<details name>`, `pointer-events:auto` on every open panel and audio tag. Checked by `tools/validate_card_html.py` (0 errors).

Images are live JanitorAI Media Library examples; audio is public-domain / CC example music (credits in the root README). Swap both for your own.

CC0: use, edit, remix and paste it anywhere, no credit needed.
