# 🎁 Gift Unwrap → Video Reveal (32)

![Preview](./preview.png)

A wrapped gift box drawn in pure CSS. Tap anywhere on the box and the wrapping fades away to reveal a silent looping video with an "UNWRAPPED" label and a "TAP TO RE-WRAP" pill. Tap again to wrap it back up. No JavaScript and no `<style>`: the open/closed state reaches the layers through a `container-type:size` box and `clamp(0, 2 * tan(atan2(100cqh, 2px)), 1)`.

**File to copy:** [`gift-unwrap-video-reveal.txt`](gift-unwrap-video-reveal.txt) (open it, click **Raw**, copy everything, paste into your character's Description)

## Swap these placeholders

| Placeholder | Replace with |
|---|---|
| `https://files.catbox.moe/REPLACE_WITH_LOOP.mp4` | Your looping MP4 as a **Catbox direct link** (`https://files.catbox.moe/NAME.mp4`, up to 200 MB) |
| `https://ella.janitorai.com/media-approved/REPLACE_WITH_POSTER.webp` | A still frame uploaded to the **Janitor Media Library** |
| `★ UNWRAPPED`, `↺ TAP TO RE-WRAP`, `🎁 TAP TO UNWRAP`, the header line | Your own labels |

## ⚠️ Video hosting warning

Do **not** host the MP4 on ImageKit's free tier (`ik.imagekit.io`). A public card that used it hit `HTTP 429` (`Bandwidth Limit Exceeded`), and every video turned into a black box. Use Catbox or another direct-link host that doesn't throttle. Keep the `poster`: if the MP4 ever fails, the poster still shows instead of black. Check the link with `curl -sI URL`: it must return `200` and `content-type: video/mp4`.

## How it works

- The video is `<video autoplay muted loop playsinline preload="auto" poster=... src=...mp4>`. Browsers only autoplay muted video, so keep `muted`.
- One `<details>` has a `height:0;overflow:visible` summary whose child is a transparent sheet covering the whole box, so the whole box is the button.
- When it opens, its 2 px hidden content makes the size-container row 2 px tall. Inside that container the `tan(atan2(100cqh, 2px))` formula becomes 1, the cover fades out and the video layer fades in.

## Tested

Headless Chrome, 900 px and 400 px wide: starts wrapped; tap unwraps (video layer opacity 1) and the muted loop plays; tap again re-wraps. With the MP4 returning 429, the opened gift shows the poster instead of black.

Card-safe: inline CSS only, no `<script>`, no `<style>`, no `position`. Uses `overflow:visible` on the zero-height summary and `object-fit:cover` on the video, both of which survive on live cards.

See also: [AniGrok's Guide, section 28.4](../../../anigroks-guide/AniGroks_Guide.md#284-working-videos-pure-html-tv-channel-switchers-zero-height-summary-triggers--gift-unwrap-video-reveals-december-19-2026) &#183; [TV Video Channel Switcher (33)](../33-tv-video-channel-switcher)

CC0: use, edit, remix and paste it anywhere, no credit needed.
