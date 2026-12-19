# 📺 TV Video Channel Switcher (33)

![Preview](./preview.png)

A retro TV with a side panel of buttons: **STANDBY**, **CH 01**, **CH 02**, **CH 03** and **POWER**. Each channel shows its own voiced video with native controls and a caption card underneath. Only one channel shows at a time. POWER turns the screen off to the standby picture, and on again. Pure HTML, no JavaScript, no `<style>`.

**File to copy:** [`tv-video-channel-switcher.txt`](tv-video-channel-switcher.txt) (open it, click **Raw**, copy everything, paste into your character's Description)

## Swap these placeholders

| Placeholder | Replace with |
|---|---|
| `https://files.catbox.moe/REPLACE_WITH_VIDEO_1.mp4` ... `_3.mp4` | Your voiced MP4s as **Catbox direct links** (`https://files.catbox.moe/NAME.mp4`) |
| `https://ella.janitorai.com/media-approved/REPLACE_WITH_POSTER_1.webp` ... `_3.webp` | A still for each video, uploaded to the **Janitor Media Library** |
| `VIDEO TITLE ONE` ..., the descriptions, header and standby text | Your own text |

## ⚠️ Video hosting warning

Do **not** host MP4s on ImageKit's free tier (`ik.imagekit.io`). A public card that used it hit `HTTP 429` (`Bandwidth Limit Exceeded`): its TV videos would not play and showed black. Use Catbox or another direct-link host that doesn't throttle, and always keep a `poster` so a failed video shows a picture instead of black.

## How it works

- Channel `<details name="user-content-tv-ch">` are stacked in the same grid cell (`grid-area:1/1`). Sharing a `name` makes them exclusive: opening one closes the others.
- Each channel button is inside a `height:0;overflow:visible` `<summary>`, moved onto the drawn button with `margin-top` / `margin-left`. The hit areas are `opacity:0`, so the drawn buttons show through.
- All channels are **inside** `<details open name="user-content-tv-power">`. Turning power off closes it, which hides every channel natively and shows the standby screen drawn on the base layer.
- Every `<video>` has `pointer-events:auto`. The power `<details>` is `pointer-events:none`, and `pointer-events` is inherited, so without this the video controls could not be clicked.

## Known limitation

Hiding a channel does not pause its video. If a viewer starts CH 01 and switches to CH 02 or turns the power off, CH 01 keeps playing (with sound) until it ends or they go back and pause it. Cards have no JavaScript to stop it, so keep voiced clips short.

## Tested

Headless Chrome, 900 px and 400 px wide: STANDBY, CH 01, CH 02, CH 03 and POWER all receive clicks on their drawn buttons; channels switch exclusively; POWER off shows standby and POWER on restores the last channel; the video is the top element under the pointer and plays when clicked; with a failing MP4 the poster shows instead of black.

Card-safe: inline CSS only, no `<script>`, no `<style>`, no `position`. Uses `overflow:visible` on zero-height summaries and `object-fit:contain` on videos, both of which survive on live cards.

See also: [AniGrok's Guide, section 28.4](../../../anigroks-guide/AniGroks_Guide.md#284-working-videos-pure-html-tv-channel-switchers-zero-height-summary-triggers--gift-unwrap-video-reveals-december-19-2026) &#183; [Gift Unwrap → Video Reveal (32)](../32-gift-unwrap-video-reveal)

CC0: use, edit, remix and paste it anywhere, no credit needed.
