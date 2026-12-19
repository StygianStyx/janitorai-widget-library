# &#9670; Sealed Reel Video Reveal (32)

An obsidian archive plate framed by film-sprocket rails, in midnight obsidian and brushed champagne gold. A round crimson wax seal sits in the middle: **BREAK SEAL &#183; PLAY REEL**. Tap anywhere on the plate and the seal fades away to reveal a silent looping video with a **REEL LIVE** badge (bottom left) and a **RESEAL** pill (top right). Tap again to reseal it. Pure HTML: no JavaScript and no `<style>`. The open/closed state reaches the layers through a `container-type:size` box and `clamp(0, 2 * tan(atan2(100cqh, 2px)), 1)`.

**File to copy:** [`sealed-reel-video-reveal.txt`](sealed-reel-video-reveal.txt) (open it, click **Raw**, copy everything, paste into your character's Description)

## Swap these placeholders

| Placeholder | Replace with |
|---|---|
| `https://files.catbox.moe/REPLACE_WITH_LOOP.mp4` | Your looping MP4 as a **Catbox direct link** (`https://files.catbox.moe/NAME.mp4`, up to 200 MB) |
| `https://ella.janitorai.com/media-approved/REPLACE_WITH_POSTER.webp` | A still frame uploaded to the **Janitor Media Library** (optional extra; see the poster note below) |
| `BREAK SEAL`, `PLAY REEL`, `RESEAL`, `REEL LIVE`, the header and footer lines | Your own labels |

## &#9888;&#65039; Video hosting warning

Do **not** host the MP4 on ImageKit's free tier (`ik.imagekit.io`). A public card that used it hit `HTTP 429` (`Bandwidth Limit Exceeded`), and every video turned into a black box. Use Catbox or another direct-link host that doesn't throttle. Check the link with `curl -sI URL`: it must return `200` and `content-type: video/mp4`.

## Poster note and fallback

`poster` is **not verified** on live cards: none of the four `<video>` tags in the saved live card we audited uses it, so we can't prove it survives the sanitizer either way. The widget doesn't depend on it. The looping `<video>` has `background:transparent`, and behind it sits a styled obsidian plate reading **REEL 032 &#183; OBSIDIAN ARCHIVE**. If the MP4 fails and `poster` is missing or stripped, that plate shows through instead of a black box (tested in headless Chrome with the MP4 returning an error and `poster` removed).

## How it works

- The video is `<video autoplay muted loop playsinline preload="auto" poster=... src=...mp4>`. Browsers only autoplay muted video, so keep `muted`.
- One `<details>` has a `height:0;overflow:visible` summary whose child is a transparent sheet covering the whole plate, so the whole plate is the button.
- When it opens, its 2 px hidden content makes the size-container row 2 px tall. Inside that container the `tan(atan2(100cqh, 2px))` formula becomes 1, the seal layer fades out and the video layer fades in.

## Tested

Headless Chrome, 900 px and 400 px wide: starts sealed; tapping the seal opens it (video layer opacity 1) and the muted loop plays; tapping the top-right RESEAL spot seals it again. With the MP4 failing and no `poster`, the opened reel shows the styled fallback plate.

Card-safe audit: every tag, attribute (except the unverified optional `poster`) and CSS property in the file is also present in the saved live DOM of a published JanitorAI card. Inline CSS only, no `<script>`, no `<style>`, no `position`, no `z-index`, no `url()`, no `var()`.

See also: [AniGrok's Guide, section 28.4](../../../anigroks-guide/AniGroks_Guide.md) &#183; [Multi-Feed Video Deck (33)](../33-multi-feed-video-deck)

CC0: use, edit, remix and paste it anywhere, no credit needed.
