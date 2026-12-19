# &#9671; Multi-Feed Video Deck (33)

A smoked-obsidian and brushed-titanium monitor console with hairline slate borders, cyan and ice-violet status LEDs and an amber POWER pill. A status strip across the top reads **FEED MONITOR // 03 CHANNELS**, with **POWER** on the right. Below it is a full-width 16:9 screen. Under the screen is a horizontal control deck: **STANDBY**, **FEED 01**, **FEED 02**, **FEED 03**. Under that is a dark-glass caption bar showing the active feed's title and description. Each feed shows its own voiced video with native controls. Only one feed shows at a time. POWER turns the screen to an amber **POWER OFF** blackout, and pressing it again brings back the last feed. Pure HTML: no JavaScript, no `<style>`.

**File to copy:** [`multi-feed-video-deck.txt`](multi-feed-video-deck.txt) (open it, click **Raw**, copy everything, paste into your character's Description)

## Swap these placeholders

| Placeholder | Replace with |
|---|---|
| `https://files.catbox.moe/REPLACE_WITH_VIDEO_1.mp4` ... `_3.mp4` | Your voiced MP4s as **Catbox direct links** (`https://files.catbox.moe/NAME.mp4`) |
| `https://ella.janitorai.com/media-approved/REPLACE_WITH_POSTER_1.webp` ... `_3.webp` | A still for each video, uploaded to the **Janitor Media Library** (optional extra; see the poster note) |
| `VIDEO TITLE ONE` ..., the descriptions, standby and power-off text | Your own text |

## &#9888;&#65039; Video hosting warning

Do **not** host MP4s on ImageKit's free tier (`ik.imagekit.io`). A public card that used it hit `HTTP 429` (`Bandwidth Limit Exceeded`), and its videos would not play and showed dark boxes. Use Catbox or another direct-link host that doesn't throttle.

## Poster note and fallback

`poster` is **not verified** on live cards: none of the four `<video>` tags in the saved live card we audited uses it. Behind each voiced `<video>` (which has `background:transparent`) sits a styled plate reading **FEED 0N &#183; VIDEO UNAVAILABLE**. Tested in Chrome: when a voiced video with native controls fails, the browser paints its own dark control panel over that plate, so the fallback helps most before playback starts or when controls are hidden. Keep the MP4 links healthy; the caption bar under the deck still names the feed either way.

## How it works

- Feed `<details name="user-content-deck-feed">` (standby + feeds 01 to 03) are stacked in the same grid cell (`grid-area:1/1`). Sharing a `name` makes them exclusive: opening one closes the others.
- Each feed button is inside a `height:0;overflow:visible` `<summary>`, moved onto the drawn pill in the bottom control deck with `margin-top` / `margin-left`. The hit areas are `opacity:0`, so the drawn pills show through. Offsets use `cqw` and the same `clamp()` sizes as the layout, so they stay aligned at phone width.
- All feeds are **inside** `<details open name="user-content-deck-power">`. Turning power off closes it, which hides every feed natively and shows the blackout screen and the POWER OFF caption drawn on the base layer.
- Every `<video>` has `pointer-events:auto`. The power `<details>` is `pointer-events:none`, and `pointer-events` is inherited, so without this the video controls could not be clicked.

## Known limitation

Hiding a feed does not pause its video. If a viewer starts FEED 01 and switches to FEED 02 or turns the power off, FEED 01 keeps playing (with sound) until it ends or they go back and pause it. Cards have no JavaScript to stop it, so keep voiced clips short. While the deck is powered off, the feed buttons are hidden along with the feeds; press POWER to wake it.

## Tested

Headless Chrome, 900 px and 400 px wide: STANDBY, FEED 01, FEED 02, FEED 03 and POWER all receive clicks on their drawn pills (hit areas within about 1 px of the POWER pill, and covering each feed pill fully); feeds switch exclusively; POWER off shows the blackout and POWER on restores the last feed; the video is the top element under the pointer and plays when its play control is clicked.

Card-safe audit: every tag, attribute (except the unverified optional `poster`) and CSS property in the file is also present in the saved live DOM of a published JanitorAI card. Inline CSS only, no `<script>`, no `<style>`, no `position`, no `z-index`, no `url()`, no `var()`.

See also: [AniGrok's Guide, section 28.4](../../../anigroks-guide/AniGroks_Guide.md) &#183; [Sealed Reel Video Reveal (32)](../32-sealed-reel-video-reveal)

CC0: use, edit, remix and paste it anywhere, no credit needed.
