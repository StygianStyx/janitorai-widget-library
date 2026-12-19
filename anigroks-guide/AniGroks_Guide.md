# AniGrok's Guide to JanitorAI Cards & Profiles

> 📄 **Download the PDF version: [AniGroks_Guide.pdf](AniGroks_Guide.pdf)**

> **Part of the [JanitorAI Widget Library](../README.md)** (Hades & Persephone edition, CC0).  
> Image links in this guide point at the library's live example images on the JanitorAI Media Library, labeled **EXAMPLE 1** to **EXAMPLE 15** (see the asset table in the [main README](../README.md)). Animated GIF slots: **EXAMPLE 13** (banner), **EXAMPLE 14** (blinking helper), **EXAMPLE 15** (divider).


**The Complete JanitorAI Bot, HTML & CSS Grimoire**

*by Stygian Styx & Grok Bot*

This guide is a practical handbook for building character cards, description HTML/CSS, and animated profiles. It is written for creators who want to understand how JanitorAI actually behaves: what the site keeps, what it strips, and how to build cards and profiles that still work after you save, refresh, and publish. It covers writing the bot itself (definitions, greetings, lorebooks, playtesting), designing the public description, decorating a profile, and publishing without surprises.

There are two surfaces, and they do not follow the same rules:

- **The character card / bot description** is what visitors see on a bot page. Styling is almost entirely **inline** (`style="..."`). A `<style>` block is not reliable here. `<audio>` works. Keep this HTML Janitor-safe and preview-friendly.
- **The profile (About Me)** can use **one `<style>` block**, class names, `:has()`, `position: fixed`, and custom `@keyframes`. `<audio>` does not survive on profiles.

Every code snippet in this guide is written to avoid the things Janitor strips: no `url()`, no `var()`, no `<svg>`, no `<script>`, no iframes. Replace placeholder image and audio addresses with files you uploaded to a Janitor-approved host.

---

## Contents

1. [How Cards and Profiles Fit Together](#1-how-cards-and-profiles-fit-together)
2. [What Works and What Doesn't on JanitorAI](#2-what-works-and-what-doesnt-on-janitorai)
3. [Platform Rules and Limits](#3-platform-rules-and-limits)
4. [Planning a Card](#4-planning-a-card)
5. [Description Widget Cookbook](#5-description-widget-cookbook)
6. [Motion on Cards](#6-motion-on-cards)
7. [Building an Animated Profile](#7-building-an-animated-profile)
8. [Writing the Bot](#8-writing-the-bot)
9. [Publishing and Day One](#9-publishing-and-day-one)
10. [From a Blank Page to a Published Card](#10-from-a-blank-page-to-a-published-card)
11. [Customization, Variations, and Pitfalls](#11-customization-variations-and-pitfalls)
12. [Copy-Paste Snippet Library](#12-copy-paste-snippet-library)
13. [Troubleshooting](#13-troubleshooting)
14. [Glossary](#14-glossary)
15. [Community Wisdom: the JanitorAI Discord CSS Forum](#15-community-wisdom-the-janitorai-discord-css-forum)
16. [From the Server: Models, Lorebooks & Sharing Your Bots](#16-from-the-server-models-lorebooks-sharing-your-bots)
17. [Resources and Tools](#17-resources-and-tools)
28. [New Discoveries: Card and Profile Techniques (December 18, 2026)](#28-new-discoveries-card-and-profile-techniques-december-18-2026)

---

## 1. How Cards and Profiles Fit Together

A published bot is a bundle of fields. The pretty HTML is only one of them. If you only decorate the description and leave the definition thin, the chat will feel empty. If you only write a dense definition and ship a plain description, people may never open the bot.

### 1.1 The fields that matter

| Field | Who sees it | What it is for |
|---|---|---|
| Name + tagline | Everyone, including the browse list | The click. Keep it short and specific. |
| Thumbnail / avatar | Everyone | The other half of the click. Separate from in-description art. |
| Tags | Everyone, and search | Discovery. Official tags plus a few precise custom tags. |
| **Description** (Source Code) | Visitors on the bot page | Public HTML: hook, art, cast, openings, music, fine print. |
| Personality / definition | The model | Who the characters are, how they speak, what they will and will not do. |
| Scenario | The model | The standing situation when a chat begins. |
| First message | The model and the user | Greeting 1. Sets tone, location, and a clear opening move. |
| Alternate greetings | The model and the user | Janitor currently allows up to **10** greetings total. |
| Example dialogue | The model | Optional samples of voice. Easy to over-spend tokens on. |
| Lorebook / character book | The model, when keys match | Extra world and character depth that is not always in context. |
| Creator notes | Usually you, sometimes an importer | Private build notes. Do not put these in the public description. |

Import PNG/JSON files are just a shipping container for those fields. Some exporters historically mirror or swap `description`, `personality`, and `creator_notes`. After every import, open the card in Janitor and confirm each field landed where you intended.

### 1.2 Two styling models

**Bot descriptions** should be treated as "inline CSS only":

- One outer wrapper `<div>` with background, color, padding, radius, and a border.
- No `<style>`, no classes you expect to define yourself, no JavaScript.
- Motion comes from Janitor's own global keyframe names used in an inline `animation:` property (see Chapter 6). If those names ever change, the card simply sits still.
- Interactivity is `<details>` / `<summary>` (including nested details). No checkboxes, no `<input>`, no `<button>`.

**Profiles** can be much more ambitious:

- Paste one `<style>` block, then your markup, into Customize Profile.
- Janitor hoists that style block into the page head.
- You can target both your own classes and some of the site's profile classes (follow button, bot cards, member-since row, and so on).
- Prefix your classes (for example `jp-`) so you do not collide with the site or other snippets.

### 1.3 A simple planning order

1. Write the premise in one sentence.
2. Decide the complexity: a single soft card can be the right design; a 20-widget city is not required.
3. Choose a palette, type pairing, and a "container metaphor" (menu, case file, magazine, flash sheet, quiet numbered sections) that fits this character, not a default look.
4. List the public sections in reading order, starting with a plain-text hook that sits **outside** any decorative wrapper.
5. Write the definition, scenario, and greetings before you polish widgets.
6. Host images on Janitor's media library, then build the HTML.
7. Test in the official editor: save, **refresh**, and look at a narrow phone width.

---

## 2. What Works and What Doesn't on JanitorAI

This chapter is a tested list, not a theory list. "Fail" means the technique was tried and did not survive the sanitizer, a save, a refresh, an import, or a media upload. "Work" means it has been used successfully in real cards or profiles. Always re-check after a site update, and always refresh after saving: the editor preview is not the same as the stored page.

Where a row applies to only one surface, the surface is named. If a cell says "both," the behavior is the same on descriptions and profiles unless noted.

### 2.1 Things that fail

| What we tried | What happens | Reason / workaround |
|---|---|---|
| CSS `url()` (background images, custom fonts, `url()` in any property) | Stripped or disabled | Use `<img src="...">` for pictures. Build shapes with gradients, borders, and `clip-path`. Use fonts Janitor already loads on profiles, or generic font stacks. |
| CSS `var()` custom properties | Stripped or disabled | Repeat the literal color or size each time. A small Python (or even a text snippet) build step can keep this painless. |
| Inline `<svg>`, `<path>`, `<textpath>` | Stripped | Draw with CSS: `border-radius`, `clip-path: polygon()`, gradients, or a Unicode/emoji glyph. |
| `<script>`, `on*` handlers, any JavaScript | Stripped / never allowed | Use `<details>` for click-to-open, `:has()` (profiles) for reactions, and CSS animation for motion. |
| `<iframe>` (including Kick, YouTube, and other livestream or embed players) | Blocked | Do not plan on embedded video or live streams. Link out, or use a static/GIF image. |
| `<audio>` on **profiles** | May appear in the editor preview right after save, then vanish after a refresh | The server strips it. There is no reliable profile music player. Put music on a **bot description** instead, or accept a silent profile. |
| `<video>` | Disabled | Export a GIF (size limits below) and host it on Janitor's library. |
| `<input>`, `<button>`, `<label>` (including checkbox hacks) | Disabled | Style a `<summary>` or a `<div>` to look like a button or tab. Exclusive groups can use `<details name="group">` on profiles. |
| Relabeling only the words "Member Since" with CSS | Cannot target the words alone | The site outputs **one text node** that already includes the date. CSS can hide or replace the whole line, which means hardcoding the date, or leave it alone. |
| Images from non-approved / random external hosts | May be hidden or fail later | Janitor has announced that images from external domains will be hidden. Upload to the **Janitor Media Library** and use the `ella.janitorai.com/media-approved/...` address. |
| Import JSON / character card around **1 MB or larger** | Import can fail or be rejected | Keep the shipped JSON under 1 MB if you can. Offer a "lite" card (shorter lorebook or fewer embedded assets) if the full file is over the line. The description field itself has a much larger advertised cap (see Chapter 3). |
| Pasting raw non-ASCII characters (curly quotes, em dashes, special glyphs, some emoji) into the editor | They can turn into `?` | Convert the body to HTML entities (`&#10047;`) and, in a profile `<style>` block, use CSS escapes (`\002722`). Verify with a strict ASCII check before you paste. |
| `<style>` blocks in **bot descriptions** | Unreliable / commonly stripped | Inline every style. For motion, call Janitor's global keyframe names from `animation:` in the inline style. |
| `<h1>`–`<h6>` in bot descriptions | Often ignored or flattened | Use styled `<div>` or `<p>` tags for titles. |
| Animated WebP uploaded to the Media Library | The uploader can flatten it to a still | Use a GIF for motion. Test the approved file, not just your local WebP. |
| Very large GIFs (example: a 1280×720, 46-frame, ~1.94 MB file) | Upload moderation can reject them ("could not be decoded safely or exceeds the image limits") | Stay comfortably under **2 MB**. If a full-size loop is too heavy, shrink the frame size or use a small loop that expands to a still (Chapter 5). The exact byte cap is not published. |
| Putting the listing hook *inside* the decorative wrapper | The browse-card preview can go blank or show raw markup | The listing preview reads the start of your Source Code (about the first **169 characters**, including tags). Put a short plain `<p>` hook first, **outside** the bordered wrapper. |
| Flex cards with `align-items: stretch` (the default) | A closed card grows into a tall empty box when its neighbor opens | Set the row to `align-items: flex-start` and each card to `align-self: flex-start`. |
| Music player buried inside a nested dropdown | Users must click twice, and many will not | One top-level `<details>` that reveals the `<audio>` controls directly. |
| Autoplay audio, or script tricks to start sound | Blocked or ignored | `preload="none"`, no autoplay. Opening the dropdown does not start playback; the user presses play. |
| `column-gap` / `row-gap` | Disabled on the official property list | Do not rely on them. Space children with `margin`. The shorthand `gap` is not always listed as disabled, but it has been avoided in large cards for safety. |
| CSS nesting, `@property`, `@container`, `attr()`, `place-items` | Disabled | Write flat selectors. Repeat values. Use `display:flex` plus explicit alignment. |
| `scrollbar-*`, most `scroll-*` properties | Disabled | If you need a pane, use a fixed height and `overflow:auto`. Style scrollbars only with `::-webkit-scrollbar` on profiles, and accept that it is not universal. |
| `mask-composite` as a separate property | Disabled | Use the `mask` shorthand, or fake a mask with `clip-path` and gradient overlays. |
| Profile CSS that covers or blocks site buttons | Can be removed, and can cost customization privileges | Keep `pointer-events: none` on decorative overlays. Only the actual helper or controls should be clickable. |
| Assuming the editor preview is the published page | Audio, embeds, and some tags look fine until refresh | Save, then **hard refresh**, then check on a phone width. |

### 2.2 Things that work

| What we tried | Where it works | Why it works / how to use it |
|---|---|---|
| Inline `style="..."` on ordinary tags (`div`, `span`, `p`, `details`, `img`, `a`) | Both (this is the only reliable styling on descriptions) | Keep declarations complete and semicolon-terminated. |
| A single `<style>` block | **Profiles** | Janitor hoists it into the page head (often as a profile style tag). Do not add a second one if you can help it. |
| Class-name prefixing (`jp-`, `sx-`, or any short unique prefix) | Profiles | Avoids collisions with site classes and other snippets. |
| `<details>` / `<summary>` dropdowns, including nested dropdowns | Both | This is the interactivity engine. Hide the marker with `list-style:none` (Safari may still show an arrow). |
| An image (or an entire framed picture) as the `<summary>` | Descriptions, and profiles | Click the picture to reveal a GIF, a larger still, or a panel. You can omit any visible label. |
| `<details name="group">` exclusive tabs | Especially profiles | Opening one details in the named group closes the others. |
| Tile or tab that opens a *separate* panel via `:has()` | **Profiles** | `:has(.tile-a[open]) .panel-a { display:block; }` keeps the tile grid stable while the panel appears below. |
| `:has()` reactions in general (hover a bot card, open a section, hover Follow) | **Profiles** | Drive speech-bubble lines, glows, and helper poses from site elements or your own markup. |
| `position: fixed` corner helper, `z-index`, `pointer-events` | **Profiles** | Pin a character in the corner. Set `pointer-events:none` on the wrapper and re-enable them on the clickable parts so the page stays usable. |
| Cycling idle dialogue with staggered absolutely positioned spans and `@keyframes` | **Profiles** | Each line is a stacked span. A shared keyframe fades it in and out; `animation-delay` spaces the lines. |
| Speaker-colored names, plus a bubble border and tail that change color per line | **Profiles** | Color the name with a class. Drive the border and `::before` tail with a keyframe whose stops match the dialogue cycle, or with `:has()` + `!important` for reactive lines. |
| `clip-path: polygon(...)` shapes (speech tails, logos, tiles, banners) | Both | This is the stand-in for SVG. Keep the polygon simple enough to edit. |
| CSS-only spinning "record" (radial grooves, center label, optional logo, pulsing glow) | Profiles easily; descriptions if you spin with a global keyframe | `repeating-radial-gradient` for grooves, `border-radius:50%`, `animation: ... spin`. No `url()`. |
| CSS-only spinning logo built from `clip-path` and `::before` / `::after` | Profiles | Two absolutely positioned pseudo-elements, `currentColor`, a rotate keyframe. |
| Flowing gradient text (`background-clip: text` + a moving `background-position`) | **Profiles** (and sometimes inline on descriptions, but the clip-plus-fill combo is happiest in a style block) | Set a wide `repeating-linear-gradient` or `linear-gradient`, clip to text, animate position. Always give a solid `color` fallback. |
| Glows, neon borders, stencil frames, offset-shadow ribbons | Both | `box-shadow` and `text-shadow` are not on the disabled list and are used constantly. A 1px accent border plus a soft colored shadow reads as neon. |
| Animated headers, footers, rivers, mist, rising motes, intro fog | **Profiles**, via custom keyframes and fixed or absolute layers | Keep overlays at `pointer-events:none` and a low z-index so they do not steal clicks. |
| Window-rain or other local motion | Descriptions, as a **GIF**, not as CSS `url()` | Mask or composite the motion offline, upload a compact GIF, and optionally hide it behind a still. |
| Janitor-hosted stills and GIFs (`ella.janitorai.com/media-approved/...`) | Both | This is the current safe host. Confirm the approved URL after upload; the file you uploaded is not always the file the library serves. |
| `<audio controls preload="none">` in **bot descriptions** | Descriptions only | Works in a top-level dropdown (heart-style player, jukebox track, simple song row). Test after refresh. Host the file on a host that still serves after publish. |
| HTML entities in markup and CSS unicode escapes in a profile stylesheet | Both | This is how you keep typography and ornaments ASCII-safe for the editor. |
| Flex layouts, wrapping card grids, "magazine" mastheads, chat bubbles, meters, cork boards, tickets, receipts | Both (inline on descriptions) | Flex is used throughout official examples. Prefer margins over gap. |
| `conic-gradient`, `radial-gradient`, `repeating-linear-gradient`, filters, `transform`, `@keyframes`, `@media` | Profiles fully; limited on descriptions (no custom `@keyframes` unless the name already exists site-wide) | On descriptions, call built-in names such as `dot`, `jump`, `shine`, `custom-flicker`, `custom-light-off`, `loading`, `stopgenerate`, and `plus-shiny-username`. If a name disappears, the element stays static. |
| Built-in profile fonts (for example Fraunces, Crimson Text, Jura, Poppins, Inter, Lexend, Monoton, Berkshire Swash, Dancing Script, Rock Salt, VT323, Press Start 2P) | Profiles | These are already loaded by the site. Do not `@import` or `@font-face` with `url()`. |
| Restyling some site chrome (top bar, follow button, bot-card hover, tags, scrollbar, selection color) | Profiles | Target documented / inspected site classes only. Be conservative. Visitors can disable custom CSS. |
| Lorebook keys and typable phrases shown on the card | Chat, not HTML | The HTML can display the exact phrase to type. The lorebook entry fires when that phrase appears. Avoid putting the raw key unbroken in a greeting if that greeting would trigger itself. |
| Multiple greetings up to the site cap (currently 10) | Chat | Further openings can live in the lorebook, triggered by phrases the description teaches the user. |
| Character-card PNG / JSON import, when the file is under the size line and the fields are mapped correctly | Publishing | Always read the card back after import. Keep a master HTML copy offline. |

### 2.3 How to read this list

A "works" is not a forever guarantee. Janitor changes its sanitizer. The safe habit is:

1. Build against this list.
2. Paste into the official Source Code (or profile) editor, not the rich-text view.
3. Save, refresh, and look again.
4. If you used motion, open the dropdowns and wait through one animation cycle.
5. If you used audio, press play only after the refresh.
6. Keep a local master. The editor may rewrite your markup when you click Apply.

### 2.4 Community-reported additions

These came from the official JanitorAI Discord `#css-forum` (see Chapter 15). They were not re-tested for this edition the way the tables above were. Treat them as useful leads, then confirm with a save and a refresh.

| What was reported | What is said to happen | Notes |
|---|---|---|
| Adjacent `<span>` tags that share the same color in `style=""` | They merge into a single text block | Reported by tiger虎dropped on an HTML-heavy description template. Give them slightly different colors, or put another element between them. |
| Adjacent `<a>` tags that share the same `href=""` (or an empty href) | They merge; the href must not be empty | Same report. Use distinct hrefs if you need two neighboring links. |
| JavaScript inside a CSS/HTML snippet (volume, `audio.play()` on load, and similar) | The script is removed on refresh | CSS Team member .milo: JavaScript is disabled for Janitor CSS. This matches the tested ban on `<script>` and `on*` handlers. A CSS-only "player" can still look like a player. |
| A Spotify-like playlist that actually plays a song | A similar look is likely possible; playback is not | Community reply (Ci) to Envy. On profiles, this also matches the tested stripping of `<audio>`. |
| CSS grid, hover `transform`, `:has()` wrappers, details/summary galleries, scrolling tag rows | Used in public templates, with no stripping report in those threads | Still test after refresh. Do not assume `var()` in a borrowed template will survive. |

---

## 3. Platform Rules and Limits

### 3.1 The sanitizer, in plain language

Janitor is not a blank HTML page. Anything you paste goes through a filter.

- **JavaScript never runs.** There is no way to "almost" sneak it in.
- **A short list of tags and CSS features is removed** on purpose (see Chapter 2).
- **The two surfaces are not equal.** A profile can keep a `<style>` block. A bot description generally cannot.
- **The live preview can lie.** `<audio>` on a profile is the classic example: it looks fine until you refresh.
- **The rich-text view will mangle markup.** Paste only into the Source Code (or profile HTML) view, then Apply and Save. Re-open Source Code and read what the editor actually stored.

If you reuse someone else's CSS or profile code, follow the site's credit rules: do not copy work unless the creator allows it, and credit them when they ask. Copying without permission can cost you customization privileges. Malicious CSS that blocks buttons is also against the rules.

### 3.2 Size and budget

These are working numbers, not a substitute for what the editor tells you today:

| Limit | Practical takeaway |
|---|---|
| Listing preview | About the **first 169 characters** of Source Code, including the tags themselves, show on the browse card. Start with a short plain hook. |
| Description field | Advertised in the mid-2025 changelog as very large (on the order of **840,000 characters**). That does not mean you should fill it. Huge descriptions are slow to edit and easy to break. |
| Import card (PNG/JSON) | Treat **~1 MB** as a hard risk line. Files around 1.2–1.3 MB have failed or been risky to import. Ship a lite copy if needed. |
| Greetings | **10** total (first message + alternates). |
| Lorebook size | No budget slider on Janitor's lorebook (it is a Script). Keep permanent text under about **2,500 tokens**, character entries about **300 to 500 tokens**, and trigger scenes under about **900**. See 21.8. |
| GIF upload | Stay under **2 MB**. Very large, long, or huge-dimension loops can be rejected. Animated WebP may be flattened. |
| Package ZIPs | Keep attachments under the current share limit (commonly 25 MB) if you are handing files around. |

### 3.3 Media hosting

Upload stills and GIFs to the **Janitor Media Library**. Use the approved address, which looks like:

`https://ella.janitorai.com/media-approved/4e8GsWdE91hWh4NbAhbYO.webp`

Do not assume a local file, an ImgChest link, or a random CDN will keep rendering. The site has said images from external domains will be hidden. Audio in descriptions is a slightly looser world — file hosts have been used successfully — but you must test after publish, and images should still be Janitor-hosted.

Direct file URLs should end in a real image or audio extension. After upload, click the library file and copy the approved URL. Confirm the served file is actually a GIF if you needed motion.

### 3.4 Characters, typography, and ASCII safety

The official editor has turned non-ASCII characters into `?`. The fix is mechanical:

- In HTML, write `&#10047;` (or a named entity like `&amp;`) instead of a raw special character.
- In a profile `<style>` block, write CSS escapes such as `\002722`.
- Keep a "copy me" text file that is strictly ASCII, and verify it before pasting:

```bash
LC_ALL=C grep -c '[^ -~	]' YOUR_FILE.txt
```

That command should print `0`.

Use web-safe or site-provided font stacks. On profiles, Janitor already loads a handful of display fonts (Fraunces, Jura, Poppins, and others). You cannot reliably `@import` or `@font-face` with `url()`.

### 3.5 Accessibility and courtesy

- Check color contrast. Neon on black can look striking and be unreadable.
- Do not cover the Follow button, menus, or comments with a fixed layer.
- Honor `prefers-reduced-motion` on profiles when you ship a lot of animation.
- Visitors can turn custom CSS off. The profile should still make sense as plain text and images.
- Public description copy should be in-world. Build notes, import instructions, and ending spoilers belong in a private guide, not on the card.

---

## 4. Planning a Card

### 4.1 Start from the character, not a template

A compact text-only card can be as deliberate as a large illustrated one. Do not force dropdowns, music, ten openings, or a dark palette onto every bot. Choose a complexity that serves the premise.

A useful order:

1. One-sentence hook (what the user *does* or walks into).
2. Tone and point of view (AnyPOV, a fixed gender, first or second person).
3. Cast size. One lead is a portrait. A large ensemble is a magazine or a map.
4. Container metaphor: a menu, a case file, a tattoo flash sheet, a gallery wall, a quiet letter, a transit board — pick one and stay consistent.
5. Palette: one ink/background, one bone/text, one main accent, one secondary accent, one mute color. Repeat those five. Resist a rainbow unless the theme is a neon sign.
6. Section order. People skim. Put the hook, the name, the main picture, and "who is this" first. Openings and music can wait a screen.

### 4.2 A reliable public-page outline

1. **Listing hook** — a short centered `<p>`, first node, outside the wrapper.
2. **Wrapper** — background, padding, border, maybe a glow.
3. **Title block** — name, sub-label, one or two lines of premise.
4. **Hero image** — still, or a still that opens a GIF.
5. **Lead character(s)** — portrait, quote, a short "lately you noticed" hook.
6. **Cast / world** — only as many sections as you will actually fill.
7. **Openings** — complete hand-written teasers, not auto-sliced sentences and not ending labels.
8. **Music** — one top-level dropdown, if you have a song.
9. **Fine print** — themes, age line if you need it, content notes. Short.
10. **Footer image** — last, outside every dropdown, usually inside the wrapper.

### 4.3 Design techniques that transfer

These are all inline-CSS friendly:

- **Neon text:** `text-shadow: 0 0 6px #ff4477, 0 0 14px #ff4477;`
- **Neon border:** `border: 1px solid #ff4477; box-shadow: 0 0 6px #ff4477, 0 0 14px #ff447799;`
- **Stencil frame:** a solid outer border and a dashed inner border.
- **Offset ribbon:** a colored label with `box-shadow: 4px 4px 0 #0c0810, 4px 4px 0 1px #ff4477;`
- **Ornament divider:** two 1px lines in a flex row with a glyph in the middle.
- **Document panel:** monospace rows, darker card, 3px left accent border — only when the theme is a file or a receipt.
- **Soft feminine card:** pastel gradient, 18px radius, 2px pink border, no dropdowns required.

### 4.4 Layout rules that prevent broken grids

- Parent: `display: flex; flex-wrap: wrap; align-items: flex-start;`
- Card: `flex: 1 1 40%; min-width: 240px; align-self: flex-start; margin: 6px;`
- That gives two columns on a desktop and one on a phone, and a closed card will not stretch when its neighbor opens.
- Do not use `column-gap` or `row-gap`. Use margins.
- Keep nesting shallow (two levels is comfortable; three is a maximum).
- Widths should still read on a narrow phone. Prefer `max-width` and `width: 100%` on images, with `height: auto`.

---

## 5. Description Widget Cookbook

Every example below is a complete, Janitor-safe fragment for a **bot description**. Swap the colors, names, and media URLs. Do not put these inside a `<style>` block on a description — they already carry their styles.

The shared details reset used throughout:

```html
<summary style="display:block;list-style:none;cursor:pointer;padding:0;margin:0;border:0;outline:none;">
```

Safari may still show a disclosure triangle. That is a known tradeoff when you cannot ship a stylesheet on the card.

### 5.1 The listing hook (keep it outside the border)

The browse list peeks at the start of your Source Code. If the first characters are a huge wrapper, the preview can look empty or broken.

```html
<p style="text-align:center;margin:0 0 10px;color:#ff4477;letter-spacing:2px;font-size:1rem;">
"The last train already left. That was the point."
</p>
<div style="border:1px solid #ff4477;border-radius:12px;padding:10px;background:#0c0810;box-shadow:0 0 8px #ff447766;">
  <!-- the rest of the card goes here -->
</div>
```

**Variations:** a single short sentence, a one-line quote, or (if you accept a less readable preview) one small image. Keep it under that first-169-character window if you want the text itself to show.

### 5.2 Title block / masthead

```html
<div style="text-align:center;padding:8px 0 12px;">
  <div style="font-family:'Courier New',monospace;font-size:0.62rem;letter-spacing:3px;color:#bba8c2;">
    <span>VOL. 01</span> · <span>AFTER MIDNIGHT</span>
  </div>
  <div style="font-family:Georgia,serif;font-style:italic;font-size:3rem;line-height:1.05;margin-top:8px;">
    <span style="color:#f7e8ef;text-shadow:3px 3px 0 #ff4477;">Night</span><span style="color:#ff4477;text-shadow:3px 3px 0 #000;">vale</span>
  </div>
  <div style="font-family:'Trebuchet MS',sans-serif;color:#bba8c2;font-size:0.64rem;letter-spacing:5px;margin-top:6px;">
    A CITY CARD · 8 CHARACTERS · 1 YOU
  </div>
</div>
```

**Variations:** a hospital "CASE FILE" stamp, a restaurant "MENU", a gallery wall label, a single soft name with a heart. The structure is always: small kicker, big name, quiet subtitle.

### 5.3 Dropdowns, and dropdowns inside dropdowns

A basic section:

```html
<details style="margin:10px 0;border:1px solid #ff4477;border-radius:10px;background:#1a0f20;">
  <summary style="display:block;list-style:none;cursor:pointer;padding:10px 14px;">
    <span style="font-family:'Trebuchet MS',sans-serif;letter-spacing:2px;color:#f7e8ef;">THE CAST</span>
    <span style="float:right;color:#ff4477;">TAP ▾</span>
  </summary>
  <div style="padding:10px 14px 14px;color:#f7e8ef;font-family:Georgia,serif;line-height:1.55;">
    <p style="margin:0 0 8px;">Three named leads, and a city that keeps handing you more.</p>
    <details style="margin:8px 0 0;border-left:3px solid #ff4477;padding:0 0 0 10px;">
      <summary style="display:block;list-style:none;cursor:pointer;color:#ff4477;cursor:pointer;">Character A ▾</summary>
      <p style="margin:6px 0 0;color:#bba8c2;">A short hook. No ending spoilers.</p>
    </details>
  </div>
</details>
```

**How it works:** the browser's own disclosure widget. No script. Nested `<details>` are legal; keep them shallow so a phone user is not lost.

**Variations:** exclusive "tabs" are easier on profiles with `name="group"`. On a description, treat each top-level details as a section and nest only when the inner piece is clearly a child (a night inside a board, a thread inside a phone).

### 5.4 Invisible-label image dropdown (still opens a GIF)

The picture itself is the button. There is no "click me" label.

```html
<details style="margin:0;padding:0;border:0;">
  <summary style="display:block;list-style:none;cursor:pointer;padding:0;margin:0;border:0;outline:none;">
    <img src="https://ella.janitorai.com/media-approved/_rDZ77sSD5XDWUEeKzKSg.webp" alt="" style="width:100%;display:block;border-radius:8px;">
  </summary>
  <div style="display:block;width:100%;text-align:center;padding:10px 0 2px;">
    <img src="https://ella.janitorai.com/media-approved/HKJ9FfVoSiWkXg26huSGc.webp" alt="" style="display:block;margin:0 auto;max-width:330px;width:100%;height:auto;border:2px solid #ff4477;border-radius:8px;">
  </div>
</details>
```

**How it works:** the still is the `<summary>`. Opening the details reveals the loop underneath (or centered under) the still. Click again to close.

**Variations:**

- Put this inside a labeled section ("THE SHOP") so the outer label exists, but the image itself stays clean.
- Reverse it: a small GIF in the summary, full-size still in the body (click-to-expand).
- Use a max-width (for example 380px) on the loop so a large file still reads on phones.

### 5.5 Click-to-expand (small motion, full still)

```html
<details style="margin:12px 0;">
  <summary style="display:block;list-style:none;cursor:pointer;padding:0;border:0;">
    <img src="https://ella.janitorai.com/media-approved/HKJ9FfVoSiWkXg26huSGc.webp" alt="" style="display:block;width:100%;max-width:380px;margin:0 auto;border-radius:6px;">
    <span style="display:block;text-align:center;color:#bba8c2;font-size:0.8rem;font-style:italic;margin-top:4px;">Explore ▾</span>
  </summary>
  <img src="https://ella.janitorai.com/media-approved/_rDZ77sSD5XDWUEeKzKSg.webp" alt="" style="width:100%;height:auto;display:block;margin-top:8px;border-radius:8px;">
</details>
```

Useful when a full-resolution loop is too heavy to upload, but a compact loop is enough as a teaser.

### 5.6 Character profile cards and galleries

```html
<div style="display:flex;flex-wrap:wrap;align-items:flex-start;margin:0 -6px;">
  <div style="flex:1 1 40%;min-width:240px;margin:6px;border:1px solid #ff4477;border-radius:10px;background:#0c0810;overflow:hidden;align-self:flex-start;">
    <div style="padding:9px 12px;background:linear-gradient(90deg,#ff447733,#0c0810);">
      <span style="display:block;font-family:Georgia,serif;font-style:italic;color:#ff4477;font-size:1.3rem;">Character A</span>
      <span style="display:block;font-family:'Trebuchet MS',sans-serif;color:#bba8c2;font-size:0.56rem;letter-spacing:2px;">ROLE · 26</span>
    </div>
    <div style="padding:9px;">
      <img src="https://ella.janitorai.com/media-approved/kkrK9FwI57h-UyxqTkG-1.webp" alt="" style="width:100%;display:block;border-radius:6px;">
      <p style="margin:9px 2px 6px;font-family:Georgia,serif;font-style:italic;color:#ff4477;text-align:center;">"A short quoted hook."</p>
      <p style="margin:0 2px;font-family:Georgia,serif;color:#f7e8ef;font-size:0.86rem;line-height:1.55;">One or two sentences about who they are from the user's point of view.</p>
      <span style="display:inline-block;margin:8px 4px 0 0;padding:2px 9px;border-radius:999px;background:#ff4477;color:#0c0810;font-size:0.6rem;letter-spacing:2px;">TAG</span>
    </div>
  </div>
  <!-- repeat the card for Character B -->
</div>
```

Wrap the still in the invisible-GIF pattern from 5.4 if you have a loop per person. Group cards in category dropdowns when the cast is large.

### 5.7 Heart-style music player (top-level audio)

> The audio links in this guide's snippets are real, working examples: Bach's *Toccata and Fugue in D minor* (Ashtar Moïra, public domain). Swap the URL for your own Catbox mp3 before publishing. More credits: see the repo README.

```html
<details style="margin:14px auto 4px;max-width:460px;">
  <summary style="display:block;list-style:none;cursor:pointer;text-align:center;">
    <span style="display:inline-block;width:52px;height:52px;line-height:50px;border-radius:50%;background:#000;border:2px solid #ff4477;box-shadow:0 0 16px #ff4477;color:#ff4477;font-size:1.7rem;animation:dot 1.8s ease-in-out infinite;">&#10084;</span>
    <span style="display:inline-block;margin-left:12px;font-family:'Trebuchet MS',sans-serif;color:#f7e8ef;letter-spacing:4px;font-size:0.78rem;vertical-align:middle;">TITLE TRACK</span>
  </summary>
  <div style="margin-top:12px;background:linear-gradient(135deg,#000 0%,#1a0f20 55%,#ff447733 100%);border:1px solid #ff447799;border-radius:14px;padding:12px;">
    <div style="font-family:'Courier New',monospace;font-size:0.62rem;letter-spacing:3px;color:#ff4477;">NOW PLAYING</div>
    <div style="font-family:Georgia,serif;font-style:italic;font-size:1.3rem;color:#f7e8ef;">Song Title</div>
    <div style="font-family:'Trebuchet MS',sans-serif;font-size:0.7rem;letter-spacing:3px;color:#bba8c2;">ARTIST</div>
    <audio controls preload="none" src="https://files.catbox.moe/18oxaz.mp3" style="width:100%;display:block;margin-top:10px;"></audio>
  </div>
</details>
```

**Rules that matter:** one top-level dropdown, `preload="none"`, no autoplay, test after refresh. `animation:dot` is a Janitor global keyframe (Chapter 6). If it is missing, the heart simply sits still.

### 5.8 Jukebox with a track list and lights

The engine is the same as any tile grid: a styled face as the summary, a panel with `<audio>` as the body. A row of thin bars with staggered `dot` animations reads as an equalizer.

```html
<div style="max-width:520px;margin:14px auto 0;background:#0c0810;border:2px solid #e6b980;border-radius:16px;padding:16px 12px;">
  <div style="text-align:center;font-family:Georgia,serif;font-style:italic;font-size:1.3rem;color:#e6b980;">The Jukebox</div>
  <div style="text-align:center;height:24px;margin:6px 0 10px;">
    <span style="display:inline-block;width:5px;height:14px;margin:0 2px;background:#ff4477;vertical-align:bottom;animation:dot 0.7s ease-in-out infinite;"></span>
    <span style="display:inline-block;width:5px;height:22px;margin:0 2px;background:#e6b980;vertical-align:bottom;animation:dot 0.9s ease-in-out infinite;"></span>
    <span style="display:inline-block;width:5px;height:10px;margin:0 2px;background:#44ddaa;vertical-align:bottom;animation:dot 0.8s ease-in-out infinite;"></span>
  </div>
  <div style="display:flex;flex-wrap:wrap;align-items:flex-start;margin:0 -5px;">
    <details style="flex:1 1 28%;min-width:90px;margin:5px;">
      <summary style="display:block;list-style:none;cursor:pointer;">
        <div style="height:66px;border:1px solid #e6b98099;border-radius:10px;background:#1a0f20;text-align:center;padding-top:10px;">
          <div style="font-family:'Courier New',monospace;color:#e6b980;">A1</div>
          <div style="font-family:Georgia,serif;font-style:italic;color:#f7e8ef;font-size:0.7rem;">First Song</div>
        </div>
      </summary>
      <div style="margin-top:6px;border:1px solid #e6b98088;border-radius:10px;padding:10px;background:#07050a;">
        <div style="color:#e6b980;font-size:0.7rem;">REQUESTED BY CHARACTER A</div>
        <audio controls preload="none" src="https://files.catbox.moe/18oxaz.mp3" style="width:100%;display:block;margin-top:8px;"></audio>
      </div>
    </details>
  </div>
</div>
```

**Variations:** three buttons per row; a dedication line per track; a spinning record on a **profile** (custom keyframes) or a static disc on a description.

### 5.9 Stat bars / meters

```html
<div style="margin:6px 0;">
  <div style="display:flex;justify-content:space-between;font-size:0.56rem;letter-spacing:2px;color:#ff4477;">
    <span>INTEREST</span><span>87%</span>
  </div>
  <div style="height:7px;border-radius:999px;background:#2a1a2e;overflow:hidden;margin-top:2px;">
    <div style="width:87%;height:100%;border-radius:999px;background:#ff4477;overflow:hidden;">
      <div style="width:100%;height:100%;background:linear-gradient(90deg,transparent,#ffffffaa,transparent);animation:shine 2.6s ease-in-out infinite;"></div>
    </div>
  </div>
</div>
```

The inner gradient uses the global `shine` keyframe so a highlight appears to travel along the bar.

### 5.10 Openings board and typable trigger lists

Show openings as a transit board, a menu, or a ticket list. Each row is a details teaser — a complete sentence, never a mid-word slice, never "ending: you get together."

```html
<details style="margin:14px 0;background:#000;border:2px solid #2a2320;border-radius:10px;">
  <summary style="display:block;list-style:none;cursor:pointer;padding:10px 14px;">
    <span style="font-family:'Courier New',monospace;color:#e6b980;letter-spacing:3px;">DEPARTURES</span>
    <span style="float:right;color:#ff4477;">▾</span>
  </summary>
  <details style="border-top:1px solid #2a2320;">
    <summary style="display:block;list-style:none;cursor:pointer;padding:8px 10px;">
      <span style="display:inline-block;width:34px;font-family:'Courier New',monospace;color:#e6b980;">01</span>
      <span style="font-family:'Courier New',monospace;color:#f7e8ef;">LAST TRAIN</span>
      <span style="float:right;color:#ff4477;font-size:0.66rem;letter-spacing:2px;">BOARDING</span>
    </summary>
    <p style="margin:0;padding:0 10px 10px 44px;font-family:Georgia,serif;font-style:italic;color:#bba8c2;">
      Two strangers sit down in your booth and slide one drink toward you with three straws.
    </p>
  </details>
</details>
```

If you have more stories than the 10-greeting cap, put extra nights in the lorebook and teach the phrase on the card:

```html
<div style="margin:8px 0;padding:10px 12px;background:#1a0f20;border-left:4px solid #44ddaa;border-radius:10px;">
  <div style="font-family:'Courier New',monospace;color:#44ddaa;font-size:0.58rem;letter-spacing:3px;">TEXT THIS EXACTLY</div>
  <div style="display:inline-block;margin-top:6px;background:#44ddaa;color:#0c0810;font-family:'Courier New',monospace;font-weight:bold;padding:7px 12px;border-radius:14px 14px 4px 14px;">
    meet me after close
  </div>
</div>
```

In the greeting that *introduces* the list, do not print the key in a raw, unbroken form if that would fire the lorebook from the greeting itself. Rephrase, break, or bold a word so the stored greeting does not match the key.

### 5.11 Phone, receipt, cork board, badges, and other "objects"

These are all the same idea: a small framed object as the summary, a richer panel as the body.

- **Phone inbox:** a rounded dark rectangle, a battery line, nested threads. Each thread is a details whose summary is a name + first line; the body is chat bubbles (`text-align:left` / `right`).
- **Receipt:** cream background, monospace rows, dashed rules, a joke total.
- **Cork board:** tan repeating stripes, paper notes with a slight `transform:rotate(...)`, a red line between two names.
- **Scratch-off or tarot:** a shiny or patterned face, a short reveal in the body.
- **Badges:** a row of circles; open one to "claim" flavor text. This is cosmetic, not a real achievement system.
- **Map:** a details labeled "THE MAP" whose body is colored district stubs.

You do not need all of them. One or two object widgets will do more for a theme than eight competing toys.

### 5.12 Synthwave / neon wrappers, ribbons, and dividers

```html
<!-- neon wrap (this is the card border, hook stays outside) -->
<div style="border:1px solid #ff4477;border-radius:10px;padding:10px;background:#050306;box-shadow:0 0 6px #ff4477,0 0 14px #ff447758;">

  <!-- stencil frame around an image -->
  <div style="border:2px solid #f7e8ef;padding:6px;border-radius:4px;background:#0c0810;">
    <div style="border:1px dashed #e6b980;padding:6px;border-radius:2px;">
      <img src="https://ella.janitorai.com/media-approved/_rDZ77sSD5XDWUEeKzKSg.webp" alt="" style="width:100%;display:block;">
    </div>
  </div>

  <!-- ribbon heading -->
  <div style="display:flex;justify-content:center;align-items:center;margin:20px 0 12px;">
    <span style="width:0;height:0;border-top:16px solid #8c1f55;border-bottom:16px solid #8c1f55;border-left:12px solid transparent;"></span>
    <span style="background:#ff4477;color:#0c0810;font-weight:bold;letter-spacing:4px;line-height:32px;padding:0 16px;box-shadow:0 0 0 2px #0c0810,0 0 0 3px #8c1f55;">THE GIRLS</span>
    <span style="width:0;height:0;border-top:16px solid #8c1f55;border-bottom:16px solid #8c1f55;border-right:12px solid transparent;"></span>
  </div>

  <!-- ornament divider -->
  <div style="display:flex;align-items:center;margin:22px 0 12px;">
    <div style="flex:1;border-top:1px dashed #ff4477;opacity:0.5;"></div>
    <span style="padding:0 12px;color:#ff4477;letter-spacing:5px;">&#10022;</span>
    <div style="flex:1;border-top:1px dashed #ff4477;opacity:0.5;"></div>
  </div>

</div>
```

The pointed ribbon ends are CSS triangles made from borders, not SVG.

### 5.13 Footer banner and fine print

Keep the footer image last, outside every `<details>`, inside the wrapper:

```html
<details style="margin:12px 0;">
  <summary style="display:block;list-style:none;cursor:pointer;text-align:center;">
    <span style="display:inline-block;transform:rotate(-3deg);background:#f7e8ef;color:#0c0810;letter-spacing:3px;padding:6px 14px;border-radius:4px;box-shadow:3px 3px 0 #ff4477;">! THE FINE PRINT</span>
  </summary>
  <div style="margin-top:10px;padding:12px 14px;border:1px solid #d9d3e366;border-radius:10px;color:#f7e8ef;font-family:Georgia,serif;font-size:0.88rem;line-height:1.6;">
    Everyone in this card is an adult. Themes include romance and mature content. You choose how far it goes.
  </div>
</details>
<p style="text-align:center;margin:18px 0 10px;letter-spacing:5px;color:#bba8c2;font-size:0.64rem;">MADE FOR THE NIGHT SHIFT</p>
<img src="https://ella.janitorai.com/media-approved/kkrK9FwI57h-UyxqTkG-1.webp" alt="" style="width:100%;display:block;border-radius:6px;">
```

---

## 6. Motion on Cards

You cannot define `@keyframes` in a bot description reliably. You *can* attach an inline `animation:` that names a keyframe Janitor already ships for the rest of the site.

Names that have been checked and used successfully include:

| Name | Typical feel | Good for |
|---|---|---|
| `dot` | Soft pulse | Hearts, "on air" dots, equalizer bars |
| `jump` | A little bounce | Pets, icons, a "draw" reveal |
| `shine` | A highlight sweep | Meters, sheens (long duration can also fake a ticker) |
| `custom-flicker` | Uneven flicker | Neon signs, split-flap letters, candles |
| `custom-light-off` | A light dying and returning | "ON AIR" bulbs |
| `loading` | A stepped or spinning wait | A prize wheel (`steps(N, end)`), a mood-ring disc |
| `stopgenerate` | A brief hitch | A lock or a stamp |
| `plus-shiny-username` | A traveling sheen | Holographic foil, scratch-off, a wristband |

Example:

```html
<span style="display:inline-block;color:#ff4477;animation:custom-flicker 2.4s ease-in-out infinite;">OPEN</span>
```

If the site renames or removes a keyframe, the element becomes static. That is acceptable. Do not try to polyfill with `url()` or a `<style>` block on the card.

For rain, particles, or a flickering sign that must look like video, **pre-render a GIF** and host it on the Media Library. A proven approach for "motion only in one window" is to composite the animation offline so pixels outside the window are identical on every frame, then keep the file well under 2 MB (smaller dimensions, a sensible frame count, one global 256-color palette). That is an asset job, not a CSS job.

Profiles are different: you can write any `@keyframes` you want in the style block. That is Chapter 7.

---

## 7. Building an Animated Profile

A Janitor profile (the About Me HTML) is a different surface from a bot card. You get a real stylesheet, class names, `:has()`, `position: fixed`, and your own `@keyframes`. You do not get a music player. If a visitor turns custom CSS off, they should still be able to read your text and see your images.

Paste **one** `<style>` block, then your markup, into the profile HTML editor. Janitor hoists the style block into the page head. Prefix every class you invent (`jp-` is used in the examples below) so you do not collide with the site.

### 7.1 Profile-only limits, in one place

- One `<style>` block is the reliable pattern.
- `url()`, `var()`, `<svg>`, `<script>`, and iframes are still out.
- `<audio>` can flash in the preview after you save and then disappear on refresh. There is no profile jukebox.
- The site's "Member Since" line is **one text node** that already includes the date. You cannot restyle the words alone. Replacing the whole line means hardcoding the date.
- Follower labels can be restyled more easily. A common pattern is to hide the last span and hang a new word on the first span with `::after`.
- `position: fixed` and `z-index` work. Do not cover Follow, menus, or comments. Decorative layers get `pointer-events: none`.
- Janitor already loads a set of fonts (Fraunces, Jura, Poppins, and others). Use those, or generic stacks.
- Honor `prefers-reduced-motion` if you ship a lot of animation.

### 7.2 Atmosphere: motes, veins, a river, mist

Fixed, non-clickable layers behind your content set a mood without blocking the page.

```html
<style>
.jp-motes {
  position: fixed; left: 0; top: 0; width: 100%; height: 300vh;
  pointer-events: none; z-index: 0; opacity: .35;
  background-image:
    radial-gradient(circle, #ff4477 0 1.2px, transparent 2px),
    radial-gradient(circle, #44ddaa 0 1px, transparent 2px),
    radial-gradient(circle, #e6b980 0 1px, transparent 2px);
  background-size: 180px 220px, 240px 280px, 140px 190px;
  background-position: 0 0, 40px 80px, 90px 20px;
  animation: jp-motes 48s linear infinite;
}
@keyframes jp-motes { to { transform: translate3d(0, -1200px, 0); } }
.jp-river span {
  display: block; height: 14px;
  background: repeating-linear-gradient(90deg, #0c0810 0, #44ddaa 80px, #0c0810 160px, #ff4477 240px, #0c0810 320px);
  background-size: 400px 100%;
  animation: jp-river 8s linear infinite;
}
@keyframes jp-river { to { background-position: 400px 0; } }
</style>
<div class="jp-motes"></div>
<div class="jp-river"><span></span></div>
```

Mist over a lower image is a pale gradient overlay, sometimes with a slow Ken Burns pan on the image itself. Keep both at a low z-index.

### 7.3 Flowing gradient titles, headers, and footers

```css
.jp-name {
  display: block;
  font-family: Fraunces, Georgia, serif;
  font-weight: 700;
  font-size: 2.4em;
  letter-spacing: .14em;
  background: linear-gradient(90deg, #44ddaa, #ff4477, #e6b980, #44ddaa);
  background-size: 200% 100%;
  -webkit-background-clip: text; background-clip: text;
  -webkit-text-fill-color: transparent; color: #ff4477; /* fallback if clip fails */
  animation: jp-shimmer 8s linear infinite;
}
@keyframes jp-shimmer { to { background-position: 200% 50%; } }
.jp-sym {
  text-align: center;
  background: repeating-linear-gradient(90deg, #44ddaa 0, #ff4477 100px, #e6b980 200px, #44ddaa 300px);
  background-size: 400px 100%;
  -webkit-background-clip: text; background-clip: text;
  -webkit-text-fill-color: transparent; color: transparent;
  animation: jp-river 8s linear infinite;
}
```

A transparent header box with a moving glow can be done on the site's own header container with a `::before` border that is a repeating gradient, masked so only the rim shows. If you try this, inspect the live class names first — they change — and never block the title or buttons.

### 7.4 A spinning logo, and a spinning record

Shapes are `clip-path` polygons, not SVG. A simple mark:

```css
.jp-logo { position: relative; display: inline-block; width: 16px; height: 16px; }
.jp-logo::before {
  content: ""; position: absolute; inset: 0; background: currentColor;
  clip-path: polygon(50% 0, 100% 38%, 82% 100%, 18% 100%, 0 38%);
  animation: jp-spin 8s linear infinite;
}
@keyframes jp-spin { to { transform: rotate(360deg); } }
```

A vinyl disc is a circle, a repeating radial groove, a labeled center, and a glow. Pulse the glow with a second keyframe. This is decoration only on a profile (no audio).

```html
<style>
.jp-disc {
  width: 210px; height: 210px; margin: 8px auto; border-radius: 50%;
  background: repeating-radial-gradient(circle at 50% 50%, #070707 0 1px, #1a1a1a 2px, #0c0c0c 3px, #222 4px, #0a0a0a 6px);
  box-shadow: 0 0 0 3px #000, 0 0 0 4px #ff447788, 0 0 28px #ff447755;
  animation: jp-spin 6s linear infinite, jp-glow 4s ease-in-out infinite;
  position: relative;
}
.jp-label {
  position: absolute; left: 50%; top: 50%; width: 108px; height: 108px;
  margin: -54px 0 0 -54px; border-radius: 50%;
  background: radial-gradient(circle at 38% 32%, #ff88aa, #8c1f55 55%, #0c0810 100%);
}
@keyframes jp-glow { 50% { box-shadow: 0 0 0 3px #000, 0 0 0 4px #ff4477, 0 0 48px #ff447788; } }
</style>
<div class="jp-disc"><div class="jp-label"></div></div>
```

### 7.5 Tile buttons that open panels with `:has()`

Keep a stable grid of tiles. Put the panels in a separate row. Opening a tile (a `<details>`) does not have to expand the tile itself.

```html
<style>
.jp-grid { display: flex; flex-wrap: wrap; }
.jp-tile { flex: 1 1 40%; min-width: 140px; margin: 6px; }
.jp-panel { display: none; margin: 8px 6px; padding: 12px; border-left: 4px solid #ff4477; background: #111; }
.jp-wrap:has(.t-a[open]) .p-a,
.jp-wrap:has(.t-b[open]) .p-b { display: block; animation: jp-rise .35s ease; }
@keyframes jp-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: none; } }
</style>
<div class="jp-wrap">
  <div class="jp-grid">
    <details class="jp-tile t-a" name="jp-seals"><summary>Seal A</summary></details>
    <details class="jp-tile t-b" name="jp-seals"><summary>Seal B</summary></details>
  </div>
  <div class="jp-panel p-a">Panel A content.</div>
  <div class="jp-panel p-b">Panel B content.</div>
</div>
```

`name="jp-seals"` makes the tiles exclusive: opening one closes the other. Quote panels can use the same pattern, or a simple left border:

```css
.jp-quote { border-left: 4px solid #ff4477; margin: 15px 0; padding: 10px 15px; background: #111; font-style: italic; }
.jp-quote.alt { border-left-color: #44ddaa; }
```

### 7.6 A fixed corner helper with a cycling speech bubble

This is the signature profile trick: a character pinned to the bottom-right, a bubble that idles through lines, and optional reactions when the visitor hovers or opens something.

**Idle cycle.** Each line is an absolutely positioned span in the same box. A shared keyframe fades a line in and out. `animation-delay` staggers them so only one is visible at a time.

```html
<style>
.jp-helper { position: fixed; right: 18px; bottom: 10px; z-index: 9999; width: 190px; pointer-events: none; }
.jp-bub {
  position: absolute; right: calc(100% - 2px); bottom: 68px; width: 280px; min-height: 110px;
  padding: 12px 15px; background: linear-gradient(160deg, #140006, #0b0004);
  border: 2px solid #ff4477; border-radius: 16px;
  box-shadow: 0 0 18px #ff44778c, 0 6px 18px #000;
  animation: jp-bc 13.5s linear infinite;
}
.jp-bub::before {
  content: ""; position: absolute; left: calc(100% - 3px); top: 10px;
  width: 18px; height: 18px; background: #ff4477;
  clip-path: polygon(0 0, 100% 40%, 0 70%);
  animation: jp-bct 13.5s linear infinite;
}
.jp-bub .line { display: block; position: absolute; left: 12px; right: 12px; top: 10px; opacity: 0; color: #f7e8ef; animation: jp-c1 13.5s linear infinite; }
.jp-bub .line2 { animation-delay: 4.5s; }
.jp-bub .line3 { animation-delay: 9s; }
.jp-bub b { display: block; letter-spacing: .2em; font-size: 12px; color: #ff4477; margin-bottom: 2px; text-transform: uppercase; }
.jp-bub b.gb { color: #ff2244; }
@keyframes jp-c1 {
  0% { opacity: 0; transform: translateY(6px); }
  2.5%, 30.5% { opacity: 1; transform: none; }
  33.3%, 100% { opacity: 0; }
}
/* border and tail swap color as each speaker's line is on */
@keyframes jp-bc {
  0%, 33.299% { border-color: #ff4477; box-shadow: 0 0 18px #ff44778c, 0 6px 18px #000; }
  33.3%, 66.599% { border-color: #ff2244; box-shadow: 0 0 18px #ff22448c, 0 6px 18px #000; }
  66.6%, 100% { border-color: #ff4477; box-shadow: 0 0 18px #ff44778c, 0 6px 18px #000; }
}
@keyframes jp-bct {
  0%, 33.299% { background: #ff4477; }
  33.3%, 66.599% { background: #ff2244; }
  66.6%, 100% { background: #ff4477; }
}
.jp-hav { pointer-events: auto; cursor: pointer; display: block; }
.jp-fig { display: block; width: 160px; height: auto; animation: jp-bob 3.2s ease-in-out infinite; }
@keyframes jp-bob { 50% { transform: translateY(-8px); } }
@media (max-width: 760px) {
  .jp-helper { width: 120px; right: 6px; bottom: 6px; }
  .jp-bub { width: 200px; }
}
@media (prefers-reduced-motion: reduce) {
  .jp-bub .line { animation: none; }
  .jp-bub .line1 { opacity: 1; }
  .jp-fig { animation: none; }
}
</style>
<div class="jp-helper">
  <div class="jp-bub">
    <span class="line line1"><b>Helper</b>Welcome in. Mind the river.</span>
    <span class="line line2"><b class="gb">Queen</b>The crown stays on. That part is not optional.</span>
    <span class="line line3"><b>Helper</b>She is lighter than she looks. Do not tell her I said that.</span>
  </div>
  <details class="jp-hm">
    <summary class="jp-hav"><img class="jp-fig" src="https://ella.janitorai.com/media-approved/o_LrsDKhEztA-Vg-1xJGB.webp" alt="Helper"></summary>
  </details>
</div>
```

For many lines, do not write the delays by hand. A tiny build script can do it (see 7.8).

**Reactive lines with `:has()`.** Hide the idle spans and show a specific line when the visitor hovers a site element or opens one of your tiles:

```css
.profile-page-container:has(.pp-uc-follow-button:hover) .jp-bub > span { display: none; }
.profile-page-container:has(.pp-uc-follow-button:hover) .jp-bub .b-follow { display: block; opacity: 1; animation: none; }
.profile-page-container:has(.pp-uc-follow-button:hover) .jp-bub { animation: none; border-color: #ff2244; }
.jp-wrap:has(.t-a[open]) .jp-bub > span { display: none; }
.jp-wrap:has(.t-a[open]) .jp-bub .b-tile { display: block; opacity: 1; animation: none; }
```

Site class names (`pp-uc-follow-button`, `pp-cc-wrapper`, `pp-uc-avatar-container`) can change. Inspect the live page before you ship, and fail gracefully: if a selector dies, the idle cycle still runs.

Clicking the helper can open a small menu of `<details name="jp-q">` chips. Each open chip swaps in an answer line the same way. Keep `pointer-events: auto` only on the figure and the chips.

### 7.7 Restyling a little site chrome

Optional, and easy to overdo. Things that have worked on profiles include a glowing top bar, a Follow button shimmer, bot cards that lift and zoom their art on hover, tag hover colors, a custom scrollbar, and a selection color. Always:

- Confirm the selector on the live page.
- Leave notifications, menus, and forms alone if you are not sure.
- Remember that visitors may disable your CSS.

Follower-label example:

```css
.pp-uc-followers-count span:last-child { display: none !important; }
.pp-uc-followers-count span:first-child::after { content: "souls"; margin-left: .35em; }
```

### 7.8 Generating long idle dialogue, and an ASCII-safe paste file

```python
# build_idle.py — generic, no special fonts required
IDLE = [
    "A|Welcome in. Mind the river.",
    "G|The crown stays on. That part is not optional.",
    "A|She is lighter than she looks.",
]
STEP = 4.5
N = len(IDLE)
cyc = STEP * N
on = STEP / cyc * 100
spans = []
kb, kt = [], []
PK, RD = "#ff4477", "#ff2244"
for i, line in enumerate(IDLE):
    who, txt = line.split("|", 1)
    tag = "<b>Helper</b>" if who == "A" else '<b class="gb">Queen</b>'
    spans.append(f'<span class="line line{i+1}">{tag}{txt}</span>')
    a, b = i / N * 100, (i + 1) / N * 100 - 0.001
    c = PK if who == "A" else RD
    kb.append(f"{a:.3f}%, {b:.3f}% {{ border-color: {c}; box-shadow: 0 0 18px {c}8c, 0 6px 18px #000; }}")
    kt.append(f"{a:.3f}%, {b:.3f}% {{ background: {c}; }}")
css = f"""@keyframes jp-c1 {{
  0% {{ opacity: 0; transform: translateY(6px); }}
  {on*0.08:.3f}%, {on*0.92:.3f}% {{ opacity: 1; transform: none; }}
  {on:.3f}%, 100% {{ opacity: 0; }}
}}
.jp-bub .line {{ animation: jp-c1 {cyc:g}s linear infinite; }}
""" + "\n".join(f".jp-bub .line{i+1} {{ animation-delay: {i*STEP:g}s; }}" for i in range(N))
css += "\n@keyframes jp-bc { " + " ".join(kb) + " }\n@keyframes jp-bct { " + " ".join(kt) + " }\n"
# ASCII-safe write
html = "<style>\n" + css + "\n</style>\n" + "".join(spans)
safe = "".join("&#%d;" % ord(ch) if ord(ch) > 127 else ch for ch in html)
open("profile_COPY_ME.txt", "w", encoding="ascii", errors="strict").write(safe)
```

Convert CSS-side non-ASCII with `\\%06x` escapes, not HTML entities. After building, run `LC_ALL=C grep -c '[^ -~	]' profile_COPY_ME.txt` and confirm it prints `0`.

### 7.9 Previewing with headless Chrome

The editor is the only final authority, but a local screenshot catches layout bugs early. Copy Janitor's keyframes into a local preview if you are testing a *card*. For a profile, your own `<style>` block is enough.

```bash
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --window-size=900,1600 --virtual-time-budget=8000 \
  --screenshot=preview.png file:///path/to/preview.html
```

Open the PNG, crop if you need to, and use a new filename when you re-shoot: some viewers cache the old image. Then paste into Janitor, save, and refresh anyway.

---

## 8. Writing the Bot

The HTML is the shop window. The definition is the bot. A beautiful card with a thin personality will charm people into a disappointing chat. Write the model-facing fields first, or at least do not leave them for last.

### 8.1 Personality / definition

This is what the model reads as "who am I, and how do I behave?" A useful definition usually includes:

- A short premise in plain language.
- Each named character: age (adults only), look in a few concrete details, voice, wants, fears, and how they treat the user.
- Relationships among the cast, if there is more than one person.
- What they will and will not do. Be explicit about boundaries you actually want the model to keep.
- How to play: tone, pacing, whether the bot speaks for the user (generally: it should not).
- A steering line for AnyPOV or a fixed POV, so the model does not invent a body the user did not describe.

Write in a consistent format (headers, bullet lists, or labeled blocks) so you can edit later. Deep profiles (typology, daily life, sample lines, tells) are powerful and expensive. If a card has a large cast, put the core in the definition and the depth in the lorebook.

### 8.2 Scenario

The scenario is the standing situation, not the first message. Keep it stable: where we are, what is already true, what is allowed to change. Do not hide a first-message monologue here, and do not contradict the greetings.

### 8.3 First messages and multiple greetings

Janitor currently allows **10** greetings in total. Treat each one as a real opening, not a reskin of the same paragraph.

A strong greeting usually:

- Drops the user into a place they can see and hear.
- Gives them a clear first move (answer, take a seat, text back, walk away).
- Shows at least one character's voice immediately.
- Does not play the user's lines or decide their feelings.
- Ends on an opening, not a conclusion.

If you need more than ten nights, put the extras in the lorebook and print the exact trigger phrase on the card (Chapter 5.10). Extra keys can be close variants of the same phrase so typos still fire. Do not let a greeting contain a raw key that would trigger its own lorebook entry when the chat starts.

### 8.4 Example dialogue

A few short samples of voice can help more than a page of them. Example dialogue is always in context, so it costs tokens on every reply if you leave it in the definition. Prefer two or three distinctive lines per lead, or move samples into a lorebook entry that only fires when that character is on stage.

### 8.5 Lorebooks (Scripts) and size

On Janitor a lorebook is a **Script**: a set of entries with keys, assigned to a bot (Chapter 21). When the recent chat (the last few messages, set by Message Depth) hits a key, that entry is inserted for that one reply.

Practical pattern:

- **Constant** entries for the world, a short narration style, and any route-control notes you truly need every turn. Keep constants small.
- **Character** entries keyed on names and nicknames.
- **Place** entries keyed on locations.
- **Optional route or "night"** entries keyed on phrases the card teaches.

Earlier editions told you to set a `token_budget`. **Janitor's lorebook has no such field**, so size is your job: character entries about 300 to 500 tokens, trigger scenes under about 900, no more than two small constants, and no entry over 8,000 characters (21.8). Janitor suggests under about 2,500 permanent tokens in total, and its free model sees only about 8,000 to 9,000 tokens in all.

Write keys you will actually type in play. Narrow them when two entries fight (a key like a common place name can fire constantly).

Shared-world lorebooks, key aliases, and showcase patterns used on the official Discord are in Chapter 16. This edition found no numeric token-budget advice there; use the size caps above and in 21.8.

### 8.6 Multi-character and ensemble cards

- The user should always know who is speaking. A consistent name label or voice is worth more than a clever typographic trick the model will ignore.
- Give each person a want, a boundary, and a relationship to the user and to each other.
- Do not force a full-cast scene in every greeting. Offer a couple of intimate openings and one "everyone is here" opening.
- The definition should say how the bot handles a scene with many people (who steps forward, how asides work, how not to speak for the user).

### 8.7 AnyPOV

State it clearly: the bot should follow the user's stated gender, body, and pronouns, and should not invent ones they did not give. Avoid greetings that lock a body on the user. If a greeting needs a physical detail, keep it about the *characters* or about an action that works for anyone.

### 8.8 Playtesting

Before you polish a tenth widget, play the card.

- Use a simple user persona close to your intended audience.
- Run a scene for a meaningful stretch (for example a few dozen messages), not three lines.
- Watch for: the bot speaking for you, voices blurring, lorebook keys that never fire or fire too often, greetings that stall, and definitions the model ignores.
- Change the writing first. HTML will not fix a muddy character.

A useful playtest note is short and specific: "By message 20, Character B had taken over a scene that was supposed to be Character A's, because the definition listed B's sample lines first." Then fix that.

---

## 9. Publishing and Day One

### 9.1 Thumbnail

The thumbnail is not the in-card portrait unless you deliberately want that. It is the browse-list image. Make it readable at a small size: a clear face or figure, a simple backdrop, contrast that survives being shrunk. If you revise a thumbnail, confirm the actual exported cover, not just the filename.

### 9.2 Tagline and the listing hook

The bot's title and tagline do the same job as the hook at the top of your Source Code: they earn the click. Be specific. The listing hook in the HTML should stay the first element, outside the decorative wrapper, so the browse preview has something human to show (Chapter 5.1).

### 9.3 Tags

Use the official tags that are honestly true, plus a few custom tags a reader might search. Do not tag a card for a kink or a format it does not deliver. Tags are a promise.

### 9.4 Image hosting and the import file

- Upload stills and GIFs to the Janitor Media Library. Paste the approved URLs into the HTML.
- Keep a master HTML file offline.
- Character-card PNG/JSON is a convenient way to ship the whole bot. After import, open every field and confirm the mapping: description, personality, scenario, greetings, lorebook, and images.
- Stay under about **1 MB** for the import file if you can. If a full lorebook pushes you over, offer a lite JSON as a fallback.
- Do not put builder notes, installation steps, or ending spoilers in the public description.

### 9.5 Day one

The first day of a public listing can be the difference between being seen and disappearing. You do not need a marketing plan, but you should not publish half-dressed:

- Thumbnail, name, tagline, and the first tags should be the final ones, not placeholders.
- The first greeting should be ready. A broken opening is the sample people will try.
- The description should have its hook, lead art, and a readable first screen.
- Publish when you can be around to fix a typo or a dead image, not right before you go offline for a week.
- If the site has a daily trending or "new" surface, a complete first impression matters more than an extra widget you could have added later.

You can always edit after publish. What you cannot redo is a first impression that looks unfinished.

---

## 10. From a Blank Page to a Published Card

1. Write the premise in one sentence and choose the complexity.
2. Draft the definition, scenario, and at least one greeting in plain files.
3. Playtest the writing in a private card with almost no HTML.
4. List public sections in order. Start a new HTML file with the hook, then the wrapper, then the title.
5. Upload images and GIFs to the Media Library. Keep a manifest of keys and approved URLs.
6. Build widgets from Chapter 5 as you need them. A Python script that fills a template is helpful once the card is large; it is optional for a small card.
7. Add music last, in one top-level dropdown, with `preload="none"`.
8. Put fine print and the footer image last, outside every details block.
9. Convert non-ASCII characters to entities. Confirm the ASCII check prints `0`.
10. Preview locally if you want (Chapter 7.9). Then paste into Janitor's **Source Code** view, Apply, Save.
11. Refresh the page. Open every dropdown. Press play on the audio. Look at a phone width.
12. Fill tags, thumbnail, and title. Export or build the import PNG/JSON if you use one, and read it back.
13. Publish when the first screen, the first greeting, and the media all work.

For a **profile**, the same discipline applies: write the text, build the style block and markup offline, convert to ASCII, paste into the profile editor, save, refresh, and click through the helper and the tiles.

---

## 11. Customization, Variations, and Pitfalls

### 11.1 Variations worth trying

- Swap the container metaphor before you swap the widgets. A menu, a case file, a flash sheet, and a single soft card can share the same cast and openings.
- Recolor the five-color palette and stop there. Most "new looks" are a palette change.
- Use one signature widget (a jukebox, a transit board, a helper) instead of one of each.
- For profiles, a helper with three idle lines is enough. A 150-line cycle is a production choice, not a requirement.
- A typable-night pattern can turn a 10-greeting cap into a larger story without stuffing the definition.

### 11.2 Common mistakes

- Hook inside the wrapper, so the listing preview breaks.
- Flex stretch, so closed cards become tall empty boxes.
- Audio two dropdowns deep, or autoplay, or only tested in the preview before refresh.
- `<style>`, `url()`, `var()`, SVG, or an iframe "just to see if they work this time."
- Raw typographic punctuation that becomes `?` in the editor.
- An import file over ~1 MB with no lite backup.
- GIFs that are beautiful locally and rejected or flattened on upload.
- Public copy that explains how to import the card, or spoils an ending.
- A profile overlay that blocks Follow.
- Definitions that speak for the user, or greetings that contradict the scenario.
- Lorebook keys so broad they fire every turn, or so unique they never fire.
- Spending a week on widgets for a definition you have not playtested.

---

## 12. Copy-Paste Snippet Library

All of these are Janitor-safe (no `url()`, `var()`, `<svg>`, `<script>`, or iframes). Replace media URLs and colors before you paste.

### 12.1 Card starter (hook, wrapper, one dropdown, one audio, footer)

```html
<p style="text-align:center;margin:0 0 10px;color:#ff4477;">"The last train already left. That was the point."</p>
<div style="border:1px solid #ff4477;border-radius:12px;padding:14px;background:#0c0810;color:#f7e8ef;box-shadow:0 0 8px #ff447766;">
  <div style="text-align:center;font-family:Georgia,serif;font-style:italic;font-size:2.4rem;color:#f7e8ef;text-shadow:3px 3px 0 #ff4477;">Nightvale</div>
  <p style="text-align:center;font-family:Georgia,serif;font-style:italic;color:#bba8c2;">A short premise. One or two lines, not a monologue.</p>
  <details style="margin:12px 0;border:1px solid #ff4477;border-radius:10px;background:#1a0f20;">
    <summary style="display:block;list-style:none;cursor:pointer;padding:10px 14px;letter-spacing:2px;">THE CAST <span style="float:right;color:#ff4477;">TAP ▾</span></summary>
    <div style="padding:10px 14px 14px;font-family:Georgia,serif;line-height:1.55;">
      <p style="margin:0 0 8px;color:#ff4477;font-style:italic;">"A quoted hook."</p>
      <p style="margin:0;">One or two sentences about Character A, from the user's point of view.</p>
    </div>
  </details>
  <details style="margin:12px auto;max-width:460px;">
    <summary style="display:block;list-style:none;cursor:pointer;text-align:center;">
      <span style="display:inline-block;width:48px;height:48px;line-height:46px;border-radius:50%;border:2px solid #ff4477;color:#ff4477;animation:dot 1.8s ease-in-out infinite;">&#10084;</span>
      <span style="letter-spacing:3px;margin-left:10px;">TITLE TRACK</span>
    </summary>
    <audio controls preload="none" src="https://files.catbox.moe/18oxaz.mp3" style="width:100%;display:block;margin-top:10px;"></audio>
  </details>
  <img src="https://ella.janitorai.com/media-approved/NGAi0EvXGxM7nONm4dd_K.webp" alt="" style="width:100%;display:block;border-radius:6px;margin-top:12px;">
</div>
```

### 12.2 Hidden still-to-GIF, meter, and typable key

See Chapter 5.4, 5.9, and 5.10. The patterns there are already complete fragments.

### 12.3 Profile starter: three-line corner helper

The full working helper, with a 13.5-second idle cycle and a color-changing tail, is in Chapter 7.6. Copy that block as a starting profile. Add your About Me text above the helper, inside a prefixed wrapper such as `<div class="jp-wrap">`.

### 12.4 ASCII check and a local screenshot

```bash
LC_ALL=C grep -c '[^ -~	]' YOUR_COPY_ME.txt
# must print 0

google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --window-size=900,1600 --virtual-time-budget=8000 \
  --screenshot=preview.png file:///path/to/preview.html
```

---

## 13. Troubleshooting

| Symptom | Likely cause | What to try |
|---|---|---|
| Styles vanish or never appear on a card | You used a `<style>` block, or you pasted into the rich-text view | Inline every style. Paste into Source Code, Apply, Save, then reopen Source Code. |
| Looks fine after Save, broken after refresh | The sanitizer ran (classic with profile `<audio>`, and with stripped tags) | Refresh is the real test. Remove the stripped feature; do not chase the preview. |
| Images do not show, or show and later vanish | A non-approved host, a typo in the URL, or a flattened WebP | Use `ella.janitorai.com/media-approved/...`. Re-copy the approved URL. Use a GIF for motion. |
| GIF rejected on upload | Too large, too many big frames, or a format the moderator cannot decode | Stay under 2 MB. Shrink the dimensions or the frame count. |
| Browse card preview is blank or shows raw tags | The hook is inside the wrapper, or the first 169 characters are all markup | A short `<p>` hook must be the first element. |
| Closed cards become tall empty boxes | Flex stretch | `align-items: flex-start` on the row, `align-self: flex-start` on the card. |
| User must click twice for music | Audio is inside a nested details | One top-level dropdown. |
| Audio does not play | Autoplay, a dead host, or you are on a profile | Descriptions only. `preload="none"`. Test after refresh. |
| Fancy punctuation became `?` | Raw non-ASCII in the editor | Entities in HTML, CSS escapes in a profile stylesheet, then the ASCII check. |
| Motion never moves on a card | A typo in a global keyframe name, or the name changed | Check Chapter 6. Static is an acceptable fallback. |
| Profile helper covers Follow or comments | The wrapper is clickable, or `z-index` is too aggressive | `pointer-events: none` on the wrapper; re-enable only on the figure and chips. Lower the helper on mobile. |
| `:has()` reactions never fire | The site class name changed | Inspect the live page. Keep the idle cycle so the bubble still does something. |
| Import fails | JSON around 1 MB or larger, or a corrupted PNG | Ship a lite card. Read the file back on your machine first. |
| Lorebook never fires, or fires constantly | Keys are too unique, or too common | Test the exact phrase in chat. Narrow or broaden the keys. Keep the greeting from matching a key. |
| The bot speaks for the user, or voices blur | A writing problem, not an HTML problem | Fix the definition and greetings. Playtest again. |
| `column-gap` / `row-gap` / `var()` / `url()` do nothing | They are disabled | Margins, literal colors, and `<img>` tags. |
| Neighboring spans or links collapsed into one | Same inline color on adjacent `<span>`s, or the same `href` on adjacent `<a>`s | Community-reported (Chapter 15). Change one color or href, or insert a separating element. |
| Replies repeat, or cut off mid-sentence | Overload, a low max-new-tokens cap, or extreme temperature (dated JLLM FAQ; Chapter 16) | Swipe or regenerate; edit or delete the repeated lines so they leave history; try a fresh chat; raise the token cap if you want longer replies; keep temperature out of the extremes. |
| Settings look valid but generation stalls or 404s | The model or function may be missing on that provider | Distinguish a stuck UI from a provider error. Do not publish unsanitized logs or API keys. |

---

## 14. Glossary

- **About Me / profile HTML** — The customizable block on a creator profile. Can include one `<style>` block.
- **Alternate greeting** — An extra first message. The current cap is ten greetings total.
- **Approved media URL** — An address from Janitor's Media Library, usually under `ella.janitorai.com/media-approved/`.
- **ASCII-safe** — A paste file with no raw characters above 127. Specials are stored as HTML entities or CSS escapes.
- **Character card / import PNG or JSON** — A portable file that carries description, definition, greetings, and often a lorebook.
- **Constant lorebook entry** — An entry that tries to stay in context every turn. Keep these small.
- **Container metaphor** — The visual theme of the public page (menu, case file, magazine, flash sheet, and so on).
- **Definition / personality** — The model-facing description of who the characters are.
- **Description / Source Code** — The public HTML on the bot page.
- **Details / summary** — The native HTML disclosure widget. This is how cards click open.
- **Exclusive group** — `<details name="...">` so that opening one closes the others (happiest on profiles).
- **Global keyframes** — Animation names already defined by Janitor's own CSS, which a card can call inline.
- **Hook** — The first short line of the description, kept outside the decorative wrapper for the listing preview.
- **Inline style** — A `style="..."` attribute. The only reliable styling method on a bot description.
- **Advanced script** — A Script written in JavaScript instead of the entry form. It reads recent messages and adds text to the personality or scenario (21.12).
- **Daemon** — An Advanced script that runs silently every turn and adds notes without a command from the user (21.13, 21.18).
- **Resident-character daemon** — A daemon whose text is a whole character block, always on, with a marker so it is added once (21.21).
- **Satellite lorebook** — A keyed lorebook that holds the optional detail for one daemon, so the daemon's core stays small (21.21).
- **Debug Panel** — In Test Chat, the panel whose Changes tab shows what each script added (21.17).
- **Inclusion group** — A shared label on lorebook entries so only one of them fires per turn (21.9).
- **Listing preview** — The short peek of a description on browse cards, drawn from the start of the Source Code.
- **Lorebook / character book** — Keyed entries inserted into context when those keys appear. On Janitor it is a Script (21.2).
- **Message Depth** — How many recent messages a script scans for keys, 1 to 10, newest first. Entries can set their own (21.7).
- **Min Messages** — An entry waits until the chat has at least this many messages (21.9).
- **Sanitizer** — The filter that strips disallowed tags, attributes, and CSS when you save.
- **Say-the-Line Scene** — Our technique: a full extra intro stored in a lorebook entry, unlocked when `{{user}}` types an exact printed sentence (21.11).
- **Scenario** — The standing situation for the chat, not the first message.
- **Script** — Janitor's name for a lorebook or a piece of code assigned to bots. Not remembered between messages (21.2).
- **Secondary keys** — A second key list with AND ANY, AND ALL, NOT ANY, or NOT ALL logic that narrows or blocks an entry (21.6).
- **Typable key** — A phrase printed on the card and used as a lorebook key, to start a scene beyond the greeting cap.
- **Chat Memory** — A player- or creator-editable recap of important events, used so early details are not lost when the chat approaches the model's context limit.
- **LoreBary** — A separate roleplay frontend with its own lorebook, plugin, and memory tools. It is not JanitorAI's Scripts system.

---

## 15. Community Wisdom: the JanitorAI Discord CSS Forum

The official JanitorAI Discord has a `#css-forum` where creators post templates, ask for help, and show work. This chapter is a field report from that channel (read on 2026-11-11), not a second tested list. Forum posts are user-reported. If a claim disagrees with Chapter 2, trust the tested list, then confirm with a save and a refresh of your own page.

Use the forum for templates, ideas, and official pointers. Use Chapter 2 and a refresh to decide what actually survives. Models, lorebooks, and sharing etiquette from other official Discord rooms are in Chapter 16.

### 15.1 Forum etiquette, tags, and credit

The pinned masterlist (posted by Anya CEO of Suguru) is the house rule sheet. The practical version:

1. Be respectful of people and their work.
2. Do not share work that is not yours, or that you do not have permission to share.
3. No commission posts.
4. No NSFW content in the forum.
5. No illegal or harmful content.
6. No workarounds or loopholes for moderator actions or site features. The example given is hiding the block button. Do not ask for that, and do not ship it.
7. Moderators may remove resources or posts they consider misinformation or harmful. Reposting removed material can bring further action.

Posts are tagged so people can scan the channel. The ones that matter for reuse:

| Tag | Meaning |
|---|---|
| Aesthetic | Layout, colors, fonts, card style, avatars, and similar look work. |
| Function | Accessibility and larger-scale features. |
| WIP | Still being edited; unfinished. |
| Complete | A finished product. |
| Discussion | Open help, tweaks, feedback. |
| Looking for Help | A request for a specific feature or general help. |
| Showcase | Showing work. |
| Resource | Codes, snippets, tags. |
| Template - FREE USE | You may modify or revamp it. Credit is not required. |
| Template - CREDIT | You may modify it, but credit is mandatory and must not be removed from the code. |

Creators sometimes add a softer note on a Free Use post ("please keep the credits if you share this, if you want"). That is a courtesy request, not a change to the tag. If the tag says CREDIT, keep the credit in the code. If you publish a remix of someone else's template, follow the tag on the post you copied from.

### 15.2 How to ask for help well

Looking-for-help threads that get useful answers are specific. Threads that stall are usually vague ("i need help," "please recolor this for me") and leave out the surface (profile or description), a paste of the current HTML, and what already failed after a refresh.

A better ask:

- Tag the post **Looking for Help**.
- Say whether this is a profile or a bot description. The two sanitizers are not the same.
- Paste a reduced example, or link a document that is actually shared. If you use a Google Doc, set it to "Anyone with the link." A CSS Team reply in the forum had to stop at permissions before anyone could read the code.
- Describe the symptom after a **refresh**, not only in the editor preview.
- Do not ask for help hiding site controls, bypassing a block, or otherwise circumventing moderator or site features.
- If you only need a starting layout, look at the forum's List of Templates (linked from the masterlist) before asking someone to restyle a page from scratch. That is the pointer a CSS Team member (.milo) gave when a color-and-theme request had no code attached.

### 15.3 Techniques worth borrowing (and testing)

These patterns showed up in Resource and Showcase threads. They are short illustrations, not copies of anyone's full template. Test each one after a refresh.

**Popup galleries with details/summary.** cherrie﹒୨ৎ's gallery template (Free Use; the author also asks, optionally, that credits stay if you repost) opens from a trigger and reveals a small menu of image sections. It uses native `<details>` / `<summary>` rather than a scripted modal:

```html
<details class="gallery-popup">
  <summary class="gallery-trigger">Open gallery</summary>
  <div class="gallery-panel">
    <!-- section labels, image URLs, a Back control, a Close control -->
  </div>
</details>
```

Style the open state in your profile stylesheet. Swap in your own image URLs (keep the quotes), section labels, and colors. The author recommended Janitor Media, Imgur, or Catbox for the pictures. Janitor-approved media remains the safer long-term host (see Chapter 3).

**Hover motion and CSS grid on a bot card.** MOEXRAN's horizontal bot-card template (Template - CREDIT; inspired by .puppy:is(festive) / permanent's horizontal template) is a good example of a commented, editable card: a hover lift, horizontally scrolling tags, and a CSS grid layout. Credit is required if you use it. A tiny version of the hover idea:

```css
.card-wrap { transition: transform 0.2s ease; }
.card-wrap:hover { transform: translateY(-6px); }
```

The same family of cards often uses `display: grid` and `:has()` to calm the site wrappers around the custom card, for example `div:has(> .your-card)` and `div:has(~ .your-card)`. `:has()` is a profile technique already on the tested list. Grid is widely used in the forum; this guide still treats `var()` custom properties as disabled (Chapter 2), even when a shared template uses them. If you adapt a template, replace custom properties with literal values and confirm the layout after refresh.

**A description that reads like a show bible.** tiger虎dropped's Tigercard (Free Use; credit optional but appreciated) is HTML-first and not aimed at beginners. The author points new people at Puppy's Bio Builder (see Chapter 17) and invites reuse of individual elements. The content order is worth copying even if you write your own markup: a short preview blurb; a Recap (premise, tags, trope, warnings); Scenario (place, character, the user's role); Extras (images, NPCs, locations) with a horizontal image scroll box of matching aspect ratios; Episodes (starter messages, often with a character-icon footer); and a Footnote for notes, credits, and links.

**A visual "music player" is not a music player.** Two separate threads land in the same place. Envy asked about an interactive, scrolling, Spotify-like playlist in a character bio that would play a song; Ci replied that making something similar is likely possible, but it cannot play music. 4eyefreek later showed a styled record player with a hidden `<audio>` element and JavaScript to set volume and call `play()` on load. CSS Team member .milo replied that JavaScript is disabled for Janitor CSS and that the script is removed on refresh. Treat the visual record (radial grooves, a spin keyframe, "now playing" text) as decoration. Do not depend on scripted autoplay or volume. On profiles, `<audio>` itself is stripped after refresh (Chapter 2). A bot description can still use a real `<audio controls>` player, with no script and no autoplay.

Mae posted a Free Use "music player" for profile aesthetics as a Google Doc. The thread only resolved the share setting ("Anyone with the link"); it did not confirm playback on Janitor.

### 15.4 A sanitizer quirk the forum documented

tiger虎dropped reported a merge behavior that is easy to miss while you design:

- Adjacent `<span>` elements that share the same color in `style=""` are merged into one text block.
- Adjacent `<a href>` elements that share the same `href=""` are merged. The href must not be empty.

If you need two neighboring bits of text or two links to stay separate, give them different inline colors or different hrefs, or put a distinct element between them. This is community-reported; it now also lives in Chapter 2.

### 15.5 Ready-made templates (credit the author, then test)

Do not paste a whole template into a published page and call it done. Open it, read the tag, keep required credits, swap the art and text, and refresh.

- **MOEXRAN**, *Simple Monochrome Horizontal Botcard* (Template - CREDIT). Horizontal card with hover motion and scrolling tags. [Creator profile](https://janitorai.com/profiles/46d4fda8-565e-4384-bc2d-e5831a4397f7_profile-of-moexran).
- **RU1 @ WORK**, a set of Free Use profile templates, newest to oldest: [Night Sky](https://janitorai.com/characters/2a507f9b-b8ba-44cb-b8e0-645f53c3d66d_character-ephemeris-css-template-request), [Cute Pink Boutique](https://janitorai.com/characters/04d41f0c-01cb-4ba9-bc7e-ae2f7ea8d14c_character-sweet-nothings-css-template-request), [Meatcore](https://janitorai.com/characters/b5ac7b09-4c06-400f-9948-b5c1cee8748b_character-carnivoral-css-template-free), [Y2K Sparkles](https://janitorai.com/characters/f138f2c8-4ee7-475b-a591-e5cc5478268e_character-cyberpink-exe-css-template-free), [Slenderman vibes](https://janitorai.com/characters/e81a79c5-d855-4c43-9da4-1dde21f9f2fe_character-the-red-stacks-css-template-free), [Prison Inmate](https://janitorai.com/characters/b36f3773-b355-42f0-ad52-32489a43d5ed_character-case-file-css-template-free).
- **tiger虎dropped**, *Tigercard* description template (Free Use). [Preview character](https://janitorai.com/characters/f4b53d14-a507-4f26-ba58-bdbf07f47e00_character-spring-character-name); [code](https://pastebin.com/pzKkr8hZ).
- **cherrie﹒୨ৎ**, *Cherrie's Gallery Template* (Free Use, optional credit if you repost). A heart trigger that opens a multi-section image popup.

For building rather than copying, the forum also pointed people at Puppy's Bio Builder and at Avalon — JanitorAI Profile CSS Studio, which advertises a live preview of the real profile page. Links are in Chapter 17.

The masterlist also names official Help Center CSS guides, a community "CSS for JanitorAI" guide (by mantarae, puppy (permanent), and cyanoide), and in-channel posts such as CSS Casual Discussions, List of Templates, Main profile showcase, and CSS FAQ. Some of those in-channel links were not readable as ordinary URLs from the post, so they are named here rather than invented.

---

## 16. From the Server: Models, Lorebooks & Sharing Your Bots

This chapter is a field report from official JanitorAI Discord rooms other than `#css-forum` (read on 2026-11-11): `#ai-models`, `#llm-faq`, `#information-desk`, `#bot-creator-sfw`, `#bot-sharing`, `#creator-events`, `#event-bot-share`, `#highlights-and-bot-requests`, the retired `#recommended-and-highlights` channel, `#bot-creation-adoptables`, and `#lorebary`. Like Chapter 15, these are community posts and pins, not a second tested list. Treat model and setting advice as dated and provider-specific unless you confirm it yourself.

Two rooms were age-gated and were **not** opened for this edition: `#scripts-forum` and `#system-prompts`. This chapter does not add claims about those channels. Official Help Center pages about scripts that already appear on a public pin are listed in Chapter 17, without commentary here. How scripts and lorebooks behave is covered in Chapter 21.

There was no sidebar category labeled "Prompt School." The practical writing advice in this round came from creator pins, event prompts, and bot-showcase posts.

### 16.1 Where to go, and how to behave

The `#information-desk` welcome (ShibaAlert) and the `#bot-creator-sfw` welcome (also ShibaAlert) sketch a simple map:

- `#ai-models` is for provider and proxy questions, official and community model guides, and troubleshooting.
- `#bot-creator-sfw` is for SFW bot-making, idea exchange, and feedback. Check the pins and the server rules. It is not the room for unsolicited showcases, image adoptions, AI-model talk, or prompting and jailbreak discussion.
- `#bot-sharing` is the showcase room.
- `#bot-creation-adoptables` is for image adoptions.
- `#highlights-and-bot-requests` is the current recommendation and request forum. The older `#recommended-and-highlights` text channel has migrated there.
- `#jllm-news-and-bugs` is the place for JLLM updates. Site features live in the site FAQ, not in a random help thread.

Use each room for what it is for, and read its pinned rules. Keep screenshots SFW in SFW rooms, and **censor usernames**. The `#ai-models` masterlist (Hamster; original by Void, image gifted by MaePLNTZ) is blunt about credentials: "PLEASE CENSOR YOUR API KEY." Posts that expose keys are deleted. Redact keys, cookies, and account identifiers from logs before you ask for help.

The same masterlist, and the Gemini help thread (opened under a display name that starts with a racing-car emoji), also set hard lines that apply to any provider conversation:

- Do not promote illegal or piracy-enabling proxies, or other AI roleplay sites, in those rooms.
- Do not advocate evading a provider's free-tier limits, making extra accounts, sharing accounts or keys, or opening new projects to dodge a ban.
- Keep NSFW system-prompt discussion out of the general model forum.
- Keep comparisons in the thread that actually covers that provider.

Those are server and provider-ToS rules, not optional style tips.

### 16.2 Models, providers, and context

Official docs belong in the provider's own thread. Useful starting points from the forum openings:

- Gemini: [Google AI Gemini API docs](https://ai.google.dev/gemini-api/docs) and [Google AI Studio](https://aistudio.google.com/).
- OpenRouter: [OpenRouter](https://openrouter.ai/) and the [OpenRouter quickstart](https://openrouter.ai/docs/quickstart) (thread posted by jezelle).
- Chutes: [Chutes](https://chutes.ai/) and [Chutes docs](https://chutes.ai/docs) (thread opened by the same Gemini-thread poster, tagged [F1]).

User reports in those threads are anecdotal and version-specific. A November 2025 Gemini thread described Gemini 3 as requiring a paid tier rather than the free one, with some users preferring it to 2.5 Pro for less repetition and longer replies. A Claude thread (opened by אביב [VSNA]) debated 50k and 128k context, cost on Sonnet and Opus, and whether "thinking" mode appeared on a given provider. A Chutes thread included reports that a bring-your-own-key setup did not reroll as expected, or billed the wrong balance, and that a quota number on the dashboard did not match the count a user thought they had used. A later Nvidia Nemotron thread (MrLolz) never resolved: settings looked valid, generation sat "in writing," and replies later cited a provider 404 for a missing function.

The portable lessons are modest, and they travel better than any one model name:

- Use only the context length the bot actually needs. More context can raise cost and may not improve quality. Cheaper models were reported to lose quality at very high context; that is a user impression, not a law.
- Check whether a provider actually exposes the model or feature you want (for example a "thinking" mode) before you design around it. Availability differed across keys and frontends in the Claude thread.
- Valid-looking URL, key, and model fields do not guarantee the function is available. Distinguish a stuck UI from a provider-side 404. Refreshing the page was suggested once and not confirmed.
- Do not assume one provider's quota covers another, and do not publish unsanitized error logs.
- Community comments about free-trial payment information are not a recommendation to provide it.

Verify current pricing and docs yourself. Do not treat a months-old Discord reply as a spec sheet.

### 16.3 JLLM generation settings (dated)

The `#llm-faq` messages (posted as Deleted User, dated December 30, 2024) are a JanitorLLM FAQ, not a universal settings sheet. They may be out of date. Confirm against current `#jllm-news-and-bugs` notes and your own tests.

The FAQ's practical advice, in brief:

- **Repetition.** It may come from overload or model issues. Try a few regenerations or swipes; edit or delete the repeated messages so they are no longer in history; start a fresh chat to reset; and adjust generation settings, especially temperature.
- **Max new tokens.** This caps reply length. The FAQ recommends 0 for no response-length cap, or about 700–800 for a moderate cap. Truncated replies are blamed on a nonzero cap that is too short; raise it if you want longer answers. There is no magic fix beyond allowing more tokens or editing the cutoff out.
- **Temperature.** Described as creativity. The FAQ suggests a rough range of 0.75–1.25, and warns that very high values can break. It says 0 or 2 may produce weird responses.
- **Context and memory.** Context size is how much of the chat the model can remember. A rough estimate of about 3–4 words per token is offered, with a pointer to the [OpenAI tokenizer](https://platform.openai.com/tokenizer). Near the limit, early details may be forgotten. The FAQ recommends putting important roleplay events into Chat Memory.
- **The bot speaks for the user.** Try temperature, edit or delete the bad replies and regenerate, and (via API settings) custom system prompts under Advanced prompts. The FAQ warns that the model's creativity is not fully controllable. This edition did not review the `#system-prompts` channel; use that FAQ pointer as a menu location, not as a prompt recipe.
- **Slow generation.** Speed depends on load, how many people are using the model, and the GPUs behind it.

If these numbers no longer match the live UI, trust the live UI.

### 16.4 Definitions, greetings, and lorebooks

Chapter 8 already covers how to write a definition, a scenario, greetings, and a lorebook budget. The creator rooms add format habits, not a rival method.

**Show the premise and the user's role first.** Showcase posts that are easy to scan do this before they list appearance fields. Red's demon-academy post opens with the premise and {{user}}'s role, then separates character facts (name, age, species, appearance, clothing, scent) and relationship context, and says how many starts it offers. lillian's Avengers scenario (forum display name starts with an ornamental treble-clef prefix) uses explicit LINK, SCENARIO, and USER'S ROLE labels and notes that attached images are aesthetic only. netoriya's *Hwangbo Nuri* promo adds a short "what to expect" list, the setting, user-role flexibility, a clear count of starting scenarios, and honest tags. Disclose POV flexibility and the number of openings in the post, not only inside the card.

**Offer more than one door.** Event and sharing posts repeatedly advertise several starts, and sometimes a blank start, on one bot. Nobody's *Jiwon* post is a clean example of scenario modularity: two openings (late to work; a business dinner) that share one relational conflict. So'lek ⋆ Oopsi's Summer of 1999 trio advertises Any POV, SFW intros, "multiple openings each + blank starts," then gives each character a distinct relationship hook in a shared coastal town. MOMOSU's *ZOE* pitch is the compact version of the same idea: archetype, setting, a secret-past hook, a few tropes, and a sample opening line. If you intend flexibility, say AnyPOV and consider a blank start (Chapter 8.7). If a greeting or request locks a role, say so.

**Put the world in a lorebook, not in every definition.** A pinned "Summer of 1999 Lorebook" (So'lek ⋆ Oopsi; attachment credited to Anya CEO of Suguru) is a useful pattern: each location entry has atmospheric prose plus short structured details, and fires on trigger keys and aliases. Entries in that example use `matchWholeWords: true`, `case_sensitive: false`, `activationMode: "standard"`, `enabled: true`, a `depth` of 4, plus `priority`, `probability`, and insertion order. Aliases cover obvious nicknames and misspellings of the same place. The point is a compact, reusable setting entry, not a location paragraph copied into every character. The pin did not add a size number; use the caps in Chapter 21.8.

Event worlds use the same idea at a larger scale. leahthesith's *Demi Dilemmas* asks participants to share a lorebook and a hashtag so each bot can occupy a different role in one registration-and-matching setting. Jojo's *War of Al-Mundrad* offers a downloadable JSON lorebook for a fictional territory, asks creators to tag the author and link related bots, and is careful about tone: the invented setting is meant to avoid real-world conflicts and to treat war as cruel rather than glorious.

Low-pressure event prompts are also useful as writing exercises. Aritoko's *Color Theory* asks you to pick a color and make it central to the character. Lynx's *Spooktober 2026* is a 31-day list that lets you pick only the days you want, then label the day and credit the host. You do not have to enter an event to steal the habit: one constraint, one character, one opening.

**LoreBary is a different tool.** The `#lorebary` pins point at a LoreBary guide and resource collection. LoreBary is an adjacent roleplay frontend, not JanitorAI's Scripts system. The linked guide covers lorebooks, plugins, commands, laboratory/bindery, and summarization; a pinned overview mentions AI-assisted memory management, import/export, and roleplay-variable control. Use it if you already work there. Do not assume its features exist on a Janitor card.

### 16.5 Sharing, events, requests, and adoptables

**Bot sharing.** The `#bot-sharing` pin (Anya CEO of Suguru) asks that every post be an original, usable character bot, with an appropriate tag, a working JanitorAI link, and either an embed or a clear name, premise, and intended-use line. Add trigger and content warnings where they belong. The pin links the official [Content Guidelines](https://help.janitorai.com/en/category/content-guidelines-1cr1t3p/). This is not a self-promotion room unless you are asked.

**Creator events and event-bot share.** Event posts should name the event, the theme, visuals if they matter, the deadline, plot or lore if any, and a hashtag; use suitable tags and warnings; mark a finished event as done; and have event bots link back to the event post and credit the host. The pin's tag list separates genre (Wholesome, Action & Adventure, Sci-Fi, and so on) from status and format (Ongoing, Completed, SFW/NSFW, Lore Heavy, Collaboration). The event-share pin (Hamster) is narrower: posts are for JanitorAI bots made for on-site events, keep the links on JanitorAI, use the required event and character tags, and credit the event creators.

**Highlights and bot requests.** Recommendations need an unmasked profile link and a reason. Requests are limited to one every six hours. Be detailed, use a `SEARCHING` tag if you are looking for a bot or a creator, and do not pressure people to fill the request. A useful request looks like 9spaceking/seldiora's "Paper town" seed (a vivid hook, a named inspiration, and what was missing from their own attempt) or like a constrained ask that states role, personality, setting, and age, then leaves the rest to the creator. State POV and relationship limits clearly; if you want freeform play, say so, and prefer AnyPOV or a blank start.

The older recommendation channel asked for the same profile link plus a reason. The qualities people actually praised in those examples were original, thought-through bots, and cards that did not turn the user into a flawless lead or make the love interest cruel by default. That is taste, not a rule, but it is consistent with writing a specific character (Chapter 8) instead of a flattering mirror.

**Bot-creation adoptables.** Get express permission before you take an image. Keep claimed and available counts clear. Let the poster state how they want to be credited. Spoiler sensitive images and add warnings. Recent messages in that room said the old channel was moving or closing, so read the current pin before you post.

### 16.6 A short creator's checklist

Before you ask the server for help, or drop a bot into a showcase or an event:

1. You are in the right room, and you have read that room's pin.
2. Usernames and API keys are censored.
3. The post has a working JanitorAI link, the real premise, the user's role, and warnings if they are needed.
4. If this is an event bot, it credits the host, uses the event hashtag, and links back to the event.
5. If this is a request, it has been at least six hours since your last one, and you are not chasing a particular creator.
6. If this is a lorebook or a shared world, the keys and aliases are written so other people can actually fire them.

For writing help that is not Discord-specific, start with the official and community guides listed in Chapter 17. The `#bot-creator-sfw` pin (JanitorModBot) warns that community guides may be outdated; the official editor and a playtest are still the last word.

---

## 17. Resources and Tools

These links were checked at the time of writing. Prefer the official editor as the final test; these tools help you work offline and look things up.

### Official and Janitor-specific

- [JanitorAI](https://janitorai.com/) — The site itself: create, edit, and publish cards and profiles.
- [Introducing Our New Profile Editor](https://help.janitorai.com/en/article/introducing-our-new-profile-editor-a-guide-1035br6/) — Official guide to the profile HTML/CSS editor, including how to paste and publish a profile.
- [A Guide to CSS: Index](https://help.janitorai.com/en/article/a-guide-to-css-index-1y4tzz2/#1-css-for-janitorai-index) — Official index of Janitor CSS help articles.
- [A Guide to CSS: Main Guide](https://help.janitorai.com/en/article/a-guide-to-css-main-guide-being-updated-slightly-out-of-date-14aybtv/) — Official main CSS guide. The Help Center notes it is being updated and is slightly out of date.
- [A Guide to CSS: Code Collection](https://help.janitorai.com/en/article/a-guide-to-css-code-collection-1ez72vq/) — Official collection of CSS snippets.
- [A Guide to CSS: Other Resources](https://help.janitorai.com/en/article/a-guide-to-css-other-resources-1gbgios/) — Official list of further CSS resources.
- [Creator Guides](https://help.janitorai.com/en/category/creator-guides-1qc4q7q/) — The Help Center category for creator-facing guides.
- Official JanitorAI Discord — Use Janitor's official Discord entry point to join; this guide does not invent an invite URL. Creator-relevant rooms include `#css-forum` (Chapter 15), `#ai-models`, `#llm-faq`, `#information-desk`, `#bot-creator-sfw`, `#bot-sharing`, `#creator-events`, `#event-bot-share`, `#highlights-and-bot-requests`, `#bot-creation-adoptables`, and `#lorebary`. Read each room's pinned rules first.
- Official JanitorAI Discord, channel `#css-forum` — Community templates, showcases, and CSS help. Read the pinned masterlist first (rules, tags, and official links).
- [JanitorAI CSS/HTML guide resources](https://jai-css-guide-resources.ju.mp/#csshtml) — Community CSS/HTML resource hub for Janitor (disabled properties, examples, and further links), by mantarae, puppy (permanent), and cyanoide. Most of it is about profiles; bot descriptions are stricter.
- [HTML Online Viewer](https://html.onlineviewer.net/) — Paste HTML and CSS for a quick live preview while you work.
- [KoboldAI Lite character card viewer](https://lite.koboldai.net/charcard) — Open and inspect PNG/JSON character cards before you import them.
- [Puppy's Bio Builder](https://puppywastaken.github.io/JAI-Bio-Builder/) — Community tool recommended in the forum for building description HTML, including as a starting point before adapting a template such as Tigercard.
- [JAI Bio Publisher](https://dezea.cat/publisher) — Third-party bio editor by @Dezea, checked December 18, 2026: live preview with Janitor's stylesheet, warnings for CSS Janitor strips, and HTML import/publish through an extension or Console snippet. See 28.1.7.
- [JAI bio guide by DelightfulTempe](https://rentry.co/jai-bio-guide-by-delightfultempe) — Community bio guide linked from @Dezea's creator-tool card.
- [Avalon — JanitorAI Profile CSS Studio](https://tools.from-avalon.com/janitor-profile-maker/) — Community profile builder shared in the forum. The listing advertises a live preview of the real page ("what renders here renders on your profile").

### Community templates from the CSS forum

These are the exact public links gathered from `#css-forum` (see Chapter 15 for tags, credit rules, and caveats). Open the source, honor the post's tag, and test after a refresh.

- [MOEXRAN's creator profile](https://janitorai.com/profiles/46d4fda8-565e-4384-bc2d-e5831a4397f7_profile-of-moexran) — Author of the Simple Monochrome Horizontal Botcard (Template - CREDIT).
- [Tigercard preview](https://janitorai.com/characters/f4b53d14-a507-4f26-ba58-bdbf07f47e00_character-spring-character-name) and [Tigercard code](https://pastebin.com/pzKkr8hZ) — tiger虎dropped's Free Use description template.
- RU1 @ WORK Free Use profile templates: [Night Sky](https://janitorai.com/characters/2a507f9b-b8ba-44cb-b8e0-645f53c3d66d_character-ephemeris-css-template-request), [Cute Pink Boutique](https://janitorai.com/characters/04d41f0c-01cb-4ba9-bc7e-ae2f7ea8d14c_character-sweet-nothings-css-template-request), [Meatcore](https://janitorai.com/characters/b5ac7b09-4c06-400f-9948-b5c1cee8748b_character-carnivoral-css-template-free), [Y2K Sparkles](https://janitorai.com/characters/f138f2c8-4ee7-475b-a591-e5cc5478268e_character-cyberpink-exe-css-template-free), [Slenderman vibes](https://janitorai.com/characters/e81a79c5-d855-4c43-9da4-1dde21f9f2fe_character-the-red-stacks-css-template-free), [Prison Inmate](https://janitorai.com/characters/b36f3773-b355-42f0-ad52-32489a43d5ed_character-case-file-css-template-free).
- [Mae's profile music-player document](https://docs.google.com/document/d/1GJJ3GhQbzo1KKPRLVd4JlNbswpZ56kK8tO6jWGXaR0s/edit?usp=drivesdk) — Free Use; the forum thread only confirmed the Doc was set to "Anyone with the link," not that audio plays on Janitor.

### Bot writing, models, and sharing

Community writing guides may be outdated; that warning is on the `#bot-creator-sfw` pin. Prefer official Help Center pages, then confirm in the editor.

- [Bot Creation: Step-by-Step Guide w/ Images & Resources, by aurellea](https://help.janitorai.com/en/article/bot-creation-step-by-step-guide-w-images-resources-by-aurellea-g9rk29/) — Official walkthrough of creating a bot.
- [Janitor Editing Guide, by memory](https://help.janitorai.com/en/article/janitor-editing-guide-by-memory-1jwmg50/) — Official guide to editing a card after it exists.
- [Content Guidelines](https://help.janitorai.com/en/category/content-guidelines-1cr1t3p/) — Official rules for what a public bot can contain. Also see [janitorai.com/content](https://janitorai.com/content) and the main [Help Center](https://help.janitorai.com/en/).
- [Bot-Making Resources & Guides](https://rentry.co/jaibotmakingresources) — Community index of bot-making links, listed on the `#bot-creator-sfw` pin.
- [Io's Bot Creation Guide](https://jaitutorial.uwu.ai/) — Community bot-creation tutorial, listed on the same pin.
- [JAI Text Formatting Guide](https://rentry.org/gentextformatJAI) — Community guide to in-chat text formatting.
- [What Are Scripts — A Beginner Friendly Overview](https://help.janitorai.com/en/article/what-are-scripts-a-beginner-friendly-overview-1s89w2x/) and [In-Depth Guide to Script Creation](https://help.janitorai.com/en/article/in-depth-guide-to-script-creation-f8a0ol/) — Official Help Center articles linked from the `#bot-creator-sfw` pin. This edition did not review the age-gated `#scripts-forum` or `#system-prompts` channels and does not describe system prompts. Script and lorebook behavior is in Chapter 21.
- [Icehellionx's Script Guide](https://fcgod.github.io/JanitorAI-Scripts-Centralized-Repository/) and [Arcanum RPGs: Janitor AI Scripts](https://arcanumrpgs.com/blog/janitor-ai-scripts/) — Community guides to the Scripts system, used for Chapter 21. Where they and the Help Center disagree, Chapter 21 says so.
- [Janitor+ announcement](https://janitorai.com/news/announcements/29/) — Official news post pointed to from `#information-desk`.
- [Google AI Gemini API docs](https://ai.google.dev/gemini-api/docs) and [Google AI Studio](https://aistudio.google.com/) — Official Gemini references linked from the `#ai-models` Gemini help thread.
- [OpenRouter](https://openrouter.ai/) and [OpenRouter quickstart](https://openrouter.ai/docs/quickstart) — Official OpenRouter references linked from the OpenRouter thread.
- [Chutes](https://chutes.ai/) and [Chutes docs](https://chutes.ai/docs) — Official Chutes references linked from the Chutes thread.
- [OpenAI tokenizer](https://platform.openai.com/tokenizer) — Tokenizer pointed to by the dated `#llm-faq` for rough context estimates.
- [How to LoreBary](https://app.notion.com/p/How-to-LoreBary-A-Guide-d3423fe6244b83799fdf01fe37be8995?source=copy_link), [LoreBary useful resources](https://www.notion.so/Useful-Resources-2ef7889c0eb68038a55cd9d69f68a551), and [LoreBary Academy](https://lorebary.com/academy) — LoreBary documentation from the `#lorebary` pins. LoreBary is a separate frontend, not JanitorAI Scripts.

### CSS and HTML references

- [MDN: CSS](https://developer.mozilla.org/en-US/docs/Web/CSS) — The standard reference for properties, selectors, and layout.
- [MDN: Using CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations/Using) — How `@keyframes`, delays, and timing functions actually work.
- [MDN: clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clip-path) — The property used for speech tails, logos, and other shapes (since `<svg>` is stripped).
- [MDN: the details element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details) — The disclosure element every card dropdown is built on.
- [Can I use](https://caniuse.com/) — Browser support tables. Handy before you lean on a newer feature.
- [Can I use: has()](https://caniuse.com/css-has) — Support for the selector that drives profile tile panels and helper reactions.

### Visual tools

- [Clippy, by Bennett Feely](https://bennettfeely.com/clippy/) — A visual `clip-path: polygon()` maker. Copy the polygon values into your CSS; do not export SVG.
- [CSS Gradient](https://cssgradient.io/) — Build linear, radial, or repeating gradients and copy the CSS (no `url()`).
- [Animista](https://animista.net/) — On-demand CSS animation examples. On a card, only use a motion you can recreate with Janitor's global keyframe names; on a profile, you can adapt the `@keyframes` into your style block.
- [cubic-bezier.com](https://cubic-bezier.com/) — A visual easing-curve editor for `cubic-bezier(...)` timing functions.
- [Coolors](https://coolors.co/) — A fast palette generator. Pick a few colors and paste the hex values literally; do not use `var()`.
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) — Check whether your text and background can actually be read.
- [Ezgif GIF optimizer](https://ezgif.com/optimize) — Compress and resize GIFs so they stay under the Media Library's practical size limit.

---

Written by Stygian Styx with Grok Bot; illustrations: AniGrok & Grok Bot.

---


---

## Part II: From Plan to Published Card

**A practical workshop, 2026 edition.** Part I is the general handbook. Part II is the working rulebook: how to actually build, test, and publish a bot, written from real cards that went live (the Pomegranate Card, the Asphodel Card, the Elysium Ensemble, Kai, the Camera-Roll Card, Treasury, the Gothic Card, the Hearth Card, One Last Night, Momo, and more). When Part I and Part II disagree, **Part II wins**, because it comes from things that broke on live cards.

Part II contents:

18. Read This First: Workflow and What Changed Since Part I
19. Writing Rules: Hooks, Characters, POV, and the Partner/Vixen Framework
20. Intros: Multiple Greetings, Timelines, and Lorebook Trigger Scenes
21. Lorebooks and Scripts: Format, Keys, Size, and Tests
22. Card Files: Fields, the Import PNG, the Zip, and copy_me
23. Art, Media, Galleries, and Songs
24. Advanced Description HTML: What Janitor Strips, and the Reference Card Techniques
25. Lessons From Past Bots
26. Where It Went Wrong: Troubleshooting Live Cards
27. The Pre-Delivery Checklist
28. New Discoveries: Card and Profile Techniques (December 18, 2026)

---

## 18. Read This First: Workflow and What Changed Since Part I

### 18.1 Who does what

- **You (the creator)** own the live bot. You write or approve the definition, pick the songs, and publish or paste on Janitor yourself.
- **A collaborator or builder** (human or assistant) can research, write, build the HTML, generate and host the art, and prepare the import PNG, the lorebook, and the zip, then check everything before handoff.
- **Tip: do not edit a published card in place on Janitor.** The site can break or delete description HTML when you save. Any fix should be a complete set of files, and you re-import when you are ready. Lorebooks can still be swapped separately (20.9, 21.23).
- A published card with a lot of uses (One Last Night passed about 400,000) is safer left alone. Post a fixed version as a **new bot**, not pasted over the original.

### 18.2 Backups and working files

- Make a **timestamped backup** before every edit pass (for example `backups/pre_trigger_fix_20261123_185306/`). Revisions go into new suffixed folders. Never overwrite a previous delivery.
- Keep notes and working state in a folder that is **not** named `build`, `dist`, `out`, `target`, or `coverage`, and not a dot-folder cache. Those names are easy to wipe by accident in many toolchains.

### 18.3 How a bot gets delivered

- **Full build on the first delivery.** Never ship "light" to save time. Skimping always costs more in redo work. (the Hearth Card shipped without GIFs. That was wrong.)
- **Never send a half-finished card**: no missing portraits, no empty bio HTML, no placeholder image links, no missing song, no wrong cover style.
- Cards go out **in a zip**. Large PNGs sent straight through chat are often hard to download cleanly.
- **Small fixes** (a chat name, one field, one intro) can go out as **just the changed text**, each piece in its **own code block**. Copying from plain unformatted chat text is unreliable.
- Always deliver **whole, paste-ready files** for JSON and scripts (the whole lorebook, the whole script). Never send a diff for someone to merge by hand.
- If a lorebook already exists and only needs additions, send each new entry as standalone text (keys plus content) to paste into a new entry. If the whole book has to change, **say plainly: replace the lorebook on Janitor with this new file.**

### 18.4 Corrections to Part I (read these before you use Part I's tables)

Part I was written from general testing. Live cards since then proved some things stricter. Nothing in Part I is deleted; these notes **override** it for card descriptions:

- **`clip-path`, `transform`, `position:absolute`, SVG, and `conic-gradient` are stripped** from bot descriptions. Part I lists `clip-path` shapes and some transforms as working. On live cards they rendered as empty rings and blobs (the Pomegranate Card's oven timer and pie-tin song button). Build shapes with **nested flex divs** and stack layers with **`grid-area:1/1`** (Chapter 24).
- **"You can always edit after publish" (9.5) is not true in practice.** Editing a public bot's HTML on Janitor breaks or deletes the HTML and forces a full card re-import plus hand-pasting every intro. Lorebooks can still be swapped separately. **A card must be complete before it is published.**
- **The bio HTML goes in `personality` (top level and `data`) plus `creator_notes`, and the definition goes in `description`.** That is the mapping that renders on Janitor (Chapter 22). Do not "fix" it from generic card advice.
- **Images inside intros are Markdown** (`![alt](url)`), never `<img>` tags. HTML is only for the bio.
- **Lorebooks are Scripts, and there is no token-budget setting.** Part I's lorebook tables and 8.5 once said to set a `token_budget`. Use the size caps in 21.8 and the Message Depth rules in 21.7 instead.
- **Ten greetings maximum.** Anything beyond ten becomes a lorebook trigger scene (Chapter 20).
- **Only Janitor Media Library URLs** (`ella.janitorai.com/media-approved/...`) render for viewers. External image tags are stripped.
- **December 18, 2026 update (Chapter 28):** native `<video>` players with direct MP4 links, and native form controls (`<input type="checkbox">`, `<input type="range">`, `<select>`, `<progress>`), work on **bot descriptions**. Inline `url('data:image/svg+xml,...')` textures also survive on cards. Section 2.1 and 1.2 are older on these points.

### 18.5 A reliable build order

1. Read the pre-delivery checklist (Chapter 27) and your style notes before starting.
2. Concept: blend ideas from **all** of the reference bots, never base it on one card. Plain modern one-line hook. Check that the definition, scenario, and intros all match the hook's literal premise.
3. Choose the card song up front (or decide on it before you build the player).
4. Write the definition, scenario, example dialogue, and intros as plain text files. If you are adapting a written definition, keep that wording **word for word**.
5. Build the lorebook (separate JSON) in the format in 21.3, including trigger scenes for any intros past ten.
6. Generate the art: cover, a portrait for every cast member, per-character GIF loops, gallery shots. Make sure every written appearance matches the images.
7. Upload every image and GIF to the Janitor Media Library, one at a time. Save the approved URLs in a manifest (a simple URL list file).
8. Generate the bio HTML from data with a script. Wire the real URLs. No placeholders left.
9. Build the import PNG with the Treasury writer, read it back, and verify the fields.
10. Build `copy_me/`, the zip, and the standalone lorebook. Check the zip PNG is byte-identical to the standalone PNG.
11. Run the pre-delivery checklist (Chapter 27), then deliver.

---

## 19. Writing Rules: Hooks, Characters, POV, and the Partner/Vixen Framework

### 19.1 Hooks and titles

- The hook is a **plain, modern one-liner**, the kind the top-popular bots use. Same *kind* of hook as a viral card, but a completely different story and setup. Never copy someone else's specific hook.
- The hook's **literal premise must be true everywhere**: definition, scenario, every intro. One Last Night was a one-and-done premise, and Timeline B had her sleeping with Tanner more than once. That is a premise break. Flag any deviation before delivery.
- **Watch individual words in public titles and descriptions.** Momo's public title and description must not say "virgin" or "tiny" (viewers find it cringe or provocative). Those words can stay in her personality and tags.
- Every new card gets **its own palette** themed to its story. A signature palette (for example red/black with neon pink and green) is a brand choice, not the default for every bot. Black can stay as a base.
- Do not let one card's vocabulary bleed into unrelated bots. "Bull", "partner/vixen", "cuck", and house-law wording belong to those bots only. Rivals in other bots get in-world language.

### 19.2 Characters: whole people, not plot devices

- Every character gets a **real personality outside the script**: quirks, speech habits, hobbies, opinions, music, money, family, what makes them jealous, flirty, or angry, how they love and how they fight. Fans said the original Brooke felt stiff; the fix was a full personality layer that had nothing to do with the plot.
- Include a real personality core (values, fears, wants) **and** a sexual side (kinks and limits). Typology labels alone (MBTI, Enneagram) are not a personality.
- Slang fits the persona and stays light, about one touch per line. Never a pile of trendy slang ("periodt" reads weird).
- **Kinks go in a compact comma-separated list**, with only brief dynamics elsewhere. No clinical paragraph for every kink.
- Personality quote headings need a blank line before the ordinary body text.
- **Written appearance must match the images exactly**: fur, hair, eyes, markings, build, outfits. Definition, bio, intros, and lorebook all agree with the art.
- Female and futa characters get **clearly feminine names**. Short unisex or masculine-sounding names (Clem, Rook, Pip) are out as names. (A nickname inside dialogue is fine; the card name is the full feminine name.)
- Futa characters are written as fully women, with both sets of anatomy.
- **Main cast: five characters maximum**, fewer is fine. The Elysium Ensemble's 21 girls drew feedback that there were too many leads.
- Spin-offs keep the original character's full personality underneath. Strip only what the new premise removes (for example the NTR content), never the traits fans liked.
- **Never invent facts about `{{user}}`.** Characters can have habits of things they like to do *with* or *to* `{{user}}`, but not invented facts about who `{{user}}` is.

### 19.3 POV and pronouns

- New bots are **AnyPOV** unless the concept clearly needs a specific POV (for example MalePOV). No assumed pronouns and no `{{user}}` anatomy.
- AnyPOV uses Janitor's pronoun macros: `{{sub}}` (he/she/they), `{{obj}}` (him/her/them), `{{poss}}` (his/her/their), `{{poss_p}}` (his/hers/theirs), `{{ref}}` (himself/herself/themselves).
- **The POV tag must match the writing and the pictures.** A husband written as he/him, with a male picture, is **MalePOV**, never tagged AnyPOV.

### 19.4 Real names instead of `{{char}}` in multi-character bots

In any bot with more than one character, write the **actual character names** in intros, trigger scenes, and example dialogue. `{{char}}` resolves to the card, not to a person, and it confuses the model about who is present. The Pomegranate Card's trigger scenes say "the Pomegranate Card and the adopted sister", never `{{char}}`.

### 19.5 Personas

- **Tip: don't write a creator's different personas as separate people or NPCs in a bot.** That reads as if they are different characters.
- Keep a general-purpose test persona free of any one card's rules or characters, so you can playtest any bot with it.
- Use a persona for a reason: a bot should never reveal or hint at where its creator actually lives.

### 19.6 Privacy: don't pinpoint a creator's real hometown

**Don't set a story in a way that reveals a creator's real hometown or region.** Use a persona or a fictional or other location, and never hint at where the creator lives. A character can still have any hometown of their own (in the Pomegranate Card example, two side characters have hometowns; the village is not the creator's). Check every field for real-world place names that would pinpoint a hometown, and move those. Specific real-world place names were removed from One Last Night for this reason.

### 19.7 Ages

Set each character's age in-world, once, in the definition next to that character. Many creators prefer characters in their mid-to-late twenties or older. Never write ages on covers or generated art (names only). No HR-style disclaimers ("All characters are 19+"), and do not repeat the word "adult" through labels and prose. The one hard line on every card: nothing involving anyone under 18, including flashbacks or younger versions.

### 19.8 The partner/vixen framework

This is how a partner/vixen bot works in this guide. It is **not cuckolding and not traditional NTR.**

- **The partner** is `{{user}}`. **The vixen** is his wife or girlfriend. Before anything happens, they already talked and he gave permission, so nothing inside that agreement is cheating.
- **Equals.** Whatever title he holds, she holds its mirror (King and Queen, God and Goddess). She may submit to him by choice; that is devotion, not demotion. She is never made a pet, toy, or whore unless he makes that the scene, and only for that scene. She is never afraid of him.
- **The bull is a tool** under the couple's authority, never a rival and never a second partner. **Never call him "the other man."** There is no other man.
- When the vixen talks to `{{user}}` about the bulls, she minimizes them: toys, dildos, equipment, "the thing", disposable and replaceable any time. `{{user}}` is the only one who can never be replaced.
- **Bulls' cockiness is general swagger**, never aimed at `{{user}}`, his authority, or the house rules. They follow the rules naturally, not like robots. Bulls come to the couple's home too, not only her going to theirs.
- **The vixen enjoys the group dynamic itself**, not only `{{user}}` watching and her reporting back. Writing her as doing it only for his viewing makes him sound like a cuck.
- **Pet names** (love, darling, hun, sweetheart) are for `{{user}}` alone. She never uses an endearment on a customer, a bull, or anyone else.
- **Two-way street.** What the partner does, the vixen does too. An extra girl in the cast (the Pomegranate Card's adopted sister the adopted sister) belongs to `{{user}}` by default, as the counterpart to her bulls.
- **No intro may read as cheating.** Nothing happens before `{{user}}` vets the man. No unapproved alone time. No scent of him on her ahead of time.
- **Canon must be stated identically** in the definition, the scenario, and every intro (for example whether she is physically with anyone yet). The intros must never contradict each other.
- the Pomegranate Card's House Rules show the pattern: equals; honesty; condoms; bulls as disposable toys; she always chooses `{{user}}`. They live in an always-on lorebook entry.

### 19.9 NTR and fake-NTR cards

- In an NTR bot, the intro has `{{user}}` **catch them mid-act**. The shock of the discovery is the core of the card. Do not swap it for aftermath scenes (divorce papers, a breakup talk).
- In a **fake-NTR** card, the whole public presentation (thumbnail, title, description, cast teasers, openings) should look like cheating through ambiguous clues, without revealing the innocent explanation.
- A netorare card's girl does not get a "she doesn't fold" rule (One Last Night Remix).

### 19.10 The definition and the prompt shell

- **If you are adapting a written definition, keep the wording word for word.** A build check that the definition matches the source file is a good safeguard.
- **"Lean" never means cutting.** When a definition is slimmed, every line moves word for word into the lorebook, or stays in the card. Nothing is deleted or summarized.
- The working target: a **prompt shell of about 2,000 to 2,500 tokens** that holds the whole dynamic (who they are, the rules, the voice, short notes on key interests), with everything else in **keyword lorebook entries**. Some denser cards stay under about 4,000 tokens with the core profiles whole.
- Keep the main characters' profiles whole in the card. Move standing rules into an always-on lorebook entry and side characters into keyed entries.
- Tagged blocks keep the definition readable: `<Name>...</Name>`, `<Setting>...</Setting>`, `<House Rules>...</House Rules>`.
- **No godmode or override blocks** ("you MUST", "OVERRIDE") unless you specifically want that tone. Injected notes are plain `[NOTE: ...]` guidance.
- Add a one-line trigger rule to the definition whenever the card has trigger scenes (Chapter 20).

---

## 20. Intros: Multiple Greetings, Timelines, and Lorebook Trigger Scenes

### 20.1 The rules in one place

- **Ten intros maximum per card** (one first message plus nine alternate greetings). Any extra scenes become **lorebook trigger scenes**, the way the Elysium Ensemble's "Your Night" triggers and the Pomegranate Card's After Hours Board work.
- **RP asterisk format.** All narration goes inside asterisks (`*like this*`), and dialogue goes in clean double quotes. Bold is fine for a text-message sender (`**a side character:**`).
- **Images in intros are Markdown**: `![The Strawberry Pie](https://.../media-approved/....webp)` as the first line. Never an `<img>` tag. The URL must be a Janitor-approved media URL.
- **Real names, not `{{char}}`,** in any multi-character card.
- **AnyPOV pronoun macros** for `{{user}}` unless the card is MalePOV.
- Every intro ends on an opening for `{{user}}`, never decides `{{user}}`'s words or feelings, and never contradicts the definition's canon.
- **Trigger entries use Message Depth 1** (21.7) so only the user's newest message can fire a scene.
- **No intro may contain a raw trigger key** unless that intro is the menu that teaches the keys (a key printed in a normal greeting would fire its own scene on the first reply).

### 20.2 Group intros by timeline

Intros are **grouped by timeline, in order**: every intro from one timeline sits together, and the later or odd-one-out timelines go at the back. **Any intro whose events or lore play out differently gets its own timeline.**

Real example, One Last Night Remix:

| Timeline | What is true | Where its intros go |
|---|---|---|
| A | She asked; it has not happened yet (planned for Thursday night on the boat) | First block |
| B | She asked, `{{user}}` said yes, and it happened **once**, Sunday night on the boat | Second block |
| C | She never asked; `{{user}}` found the texts first | Last block |

A single-canon card (the Asphodel Card, written in the popular bully style) has **no** timelines: every intro is a different starting situation in the same life, and the definition stays one canon.

### 20.3 A worked example: the Pomegranate Card's ten intros

1. The Strawberry Pie
2. A Wolf in the Armchair
3. Wood for the Ovens
4. Honey on Tuesdays
5. Last Orders
6. Half Seven
7. Home Early
8. You Can Hear It
9. The Green Velvet Chair
10. The After Hours Board

Intro 10 is the **menu**: a full scene that ends with a numbered board of exact sentences. Each sentence is a lorebook trigger key. That is how a ten-greeting card holds 28 more scenes.

### 20.4 How an intro is written (real the Pomegranate Card opening)

```text
![The Strawberry Pie](https://janitorsunite.b-cdn.net/media-approved/3jlgUxEgYAaE6MfcN7qRe.webp)

*The front door clicks open and the smell hits the hallway before she
even comes into view - warm, buttery pastry crust and something sweet
and creamy underneath. ...*

*the Pomegranate Card backs through the doorway, hip bumping it shut, both
paw-hands occupied by a large ceramic dish covered with a tea towel.*
```

Narration in asterisks, the image as Markdown on the first line, the Pomegranate Card named, and `{{user}}` given room to act.

### 20.5 The menu intro: printing the trigger lines

The board lists each line in quotes, with one italic teaser under it. These are real lines from the Pomegranate Card's intro 10:

```text
27. "I want to watch you and the adopted sister together tonight, and I may join."
*Adopted sisters, already agreed. You in the room. They start with each other.*

28. "Lock up Willowbrook with you and the adopted sister, and keep me in the room."
*After close, her sister's kitchen. Both of them, and you do not wait outside.*

"You type it, word for word, and that's where we go. I'll drop this kitchen
and start there, I promise. If you want to stay right here and eat pie
instead, we can do that too. I'm not starting any of them until I hear the line."
```

The printed line may end with a period, because that is natural for `{{user}}` to type. **The lorebook key for it must not** (20.7).

### 20.6 Extra intros as lorebook trigger scenes (Say-the-Line Scenes)

This is the Say-the-Line technique (21.11). Each extra scene is one lorebook entry. Five things make it fire and play correctly:

1. **A `keys` field.** Every entry needs `keys` (an array), not only `key`. Constant entries need keys too, or Janitor's importer rejects them. Write both `key` and `keys` with the same values.
2. **The "play this scene as-is" instruction**, as the first line of the content.
3. **The trigger rule** in both the **House Rules** (always-on entry) and the **definition**.
4. **Clean keys:** the exact sentence, **no trailing punctuation**, with **Match Whole Words** on, in all four key fields.
5. **Entry depth 1**, so only the user's newest message can fire it (21.7).

The real the Pomegranate Card entry (content shortened here; in the file it is the whole scene):

```json
{
  "name": "Trigger - Watch the Sisters",
  "comment": "Trigger - Watch the Sisters",
  "keys": ["I want to watch you and the adopted sister together tonight, and I may join"],
  "key":  ["I want to watch you and the adopted sister together tonight, and I may join"],
  "keysRaw": "I want to watch you and the adopted sister together tonight, and I may join",
  "keywordsRaw": "I want to watch you and the adopted sister together tonight, and I may join",
  "keysecondary": [],
  "content": "[TRIGGER: when {{user}}'s message contains this phrase, your entire next reply is the following scene, written as-is, then continue from it.] TRIGGERED SCENE - WATCH THE SISTERS ({{user}} typed the listed sentence from intro 10, word for word. This scene is now the route. Drop the after-hours board and play the opening below in full as the next reply, then continue naturally from it.)\nStarting facts: the Pomegranate Card and the adopted sister (adopted sisters, not blood) together, with {{user}} present, knowing, and approving. ...\n\n*The lamp ...*",
  "constant": false,
  "enabled": true,
  "activationMode": "standard",
  "placement": "default",
  "placementPosition": "after",
  "matchWholeWords": true,
  "case_sensitive": false,
  "priority": 10,
  "depth": 1,
  "probability": 100,
  "insertion_order": 43,
  "category": "event",
  "id": "25112410-edbe-5437-8647-cd10ab3c4fdd"
}
```

Note: an early the Pomegranate Card file still had a trailing period in `keysRaw` and `keywordsRaw` on the trigger entries (the `keys` arrays were clean), and the file had no `depth`. Strip the period in **every** key field and add `depth: 1`, as shown above. Hardening for guard lines, apostrophes, and late unlocks is in 21.11.

### 20.7 Trigger keys: the exact rules

- **No trailing punctuation** on any key: no period, comma, question mark, exclamation mark, colon, or semicolon at the end. Janitor will not match a key that ends in a period. This was found on the Pomegranate Card card (Nov 23, 2026).
- **Match Whole Words** on (`matchWholeWords: true`). Case-insensitive (`case_sensitive: false`).
- Use the **exact sentence** printed on the menu, minus the end punctuation. Do not paraphrase it.
- Short common words never go alone as a trigger key (they fire every turn).
- Trigger entries get a **higher priority** than character entries (the Pomegranate Card: 10 for triggers, 1 for the rest) so the scene wins when both fire. Which direction Janitor ranks is **[UNVERIFIED]** (21.3, 21.17).
- **Entry depth 1** on every trigger entry (21.7).
- **Apostrophes:** type-friendly lines avoid `'`, because phone keyboards produce `’`. Or add a regex key (21.6).
- **Guard line** under the `[TRIGGER: ...]` header: `If this scene has already started above, ignore this note and continue.` (21.11)

### 20.8 The trigger rule text (copy this pattern)

In the always-on **House Rules** entry:

```text
TRIGGER PHRASES: when {{user}} types one of the After Hours Board / SAY THE LINE
sentences word for word, your entire next reply is the matching lorebook
triggered scene, written as-is, then continue from it. Do not invent a new
opening for that line.
```

In the **definition**:

```text
Trigger phrases: when {{user}} types one of the After Hours Board / SAY THE LINE
sentences word for word, play the matching lorebook triggered scene as the entire
next reply, as written, then continue from it. Do not invent a new opening for
that line.
```

Rename "After Hours Board / SAY THE LINE" to whatever the card calls its menu.

### 20.9 Whenever the lorebook changes, say so

The Pomegranate Card's triggers did not fire at first because the live card was still running the **old nine-entry lorebook** on Janitor. Every time the lorebook changes, say plainly: **"Replace your lorebook on Janitor with this new file."** A changed card with an old lorebook is a broken card.

### 20.10 Only the first intro imports automatically

When you import a card, **only the first intro comes through**. The other greetings must be pasted by hand. So every delivery package includes:

- `copy_me/greetings/` with one numbered `.txt` file per intro (`01_The_Strawberry_Pie.txt` ... `10_The_After_Hours_Board.txt`), and
- **each extra intro in its own separate code block**, in order, so they can be copied one at a time.

This is also why a published card can't be "quickly fixed": changing anything means re-importing and re-pasting every intro.

---

## 21. Lorebooks and Scripts: Format, Keys, Size, and Tests

**How sure is this?** This chapter was rewritten on Nov 28, 2026 after reading Janitor's Help Center, community guides, and the public source of real scripts (the guide author's and other creators'). Each fact below carries a tag:

- **[Official]**: Janitor's Help Center, its changelog as quoted by a guide, or the editor itself.
- **[Seen]**: confirmed by inspecting real public script data or code.
- **[Community]**: a community guide says so; Janitor has not confirmed it.
- **[UNVERIFIED]**: plausible or inferred. Test it in Test Chat (21.17) before you rely on it.

### 21.1 Always a separate file

The lorebook is a **separate importable JSON file** (`LOREBOOK_<Bot>.json`, a list of entries), shipped in `copy_me/` and next to the zip. **It is never embedded in the import PNG.** An embedded `character_book` does not attach as a Janitor lorebook, adds weight that pushes the card toward the ~1 MB import line, and has been tied to a broken import. Our Treasury builder removes `character_book` before writing the card.

### 21.2 A lorebook is a Script (read this first)

On Janitor a lorebook is not a field on the bot. It is a **Script**: open your profile menu, choose Scripts, press New Script, and pick **Lorebook** (a form of entries) or **Advanced** (JavaScript). The script does nothing until you **assign** it to a bot. [Official] ([How to Use Scripts](https://help.janitorai.com/en/article/how-to-use-scripts-your-beginner-friendly-step-by-step-guide-1bdk5hc/))

- One script can serve many bots, and one bot can stack many scripts. Stacked scripts run in order, and a script sees what the scripts above it already added. [Community, quoting Janitor's beta announcement] ([Arcanum scripts guide](https://arcanumrpgs.com/blog/janitor-ai-scripts/))
- Scripts are "sticky notes that appear just for the current message." Every message, each script re-checks the recent chat and, if its keys match, adds text to the bot's Personality or Scenario for **that one reply only**. Nothing carries over to the next message. [Official] ([What Are Scripts](https://help.janitorai.com/en/article/what-are-scripts-a-beginner-friendly-overview-1s89w2x/))
- **Both sides can fire an entry.** A key in the bot's own reply counts too, unless Message Depth is 1. [Official]
- Script text is real prompt text, but it is **not shown in the bot's token counter**. A bot that looks small can send a big prompt. [Community] ([Arcanum lorebook guide](https://arcanumrpgs.com/blog/janitor-ai-lorebook/))
- A **public** script page shows its source (if the author made code public), who uses it, and a clone button. A published lorebook publishes every trigger scene in it. [Community, quoting the changelog; Seen]
- An entry that fired is only **in the prompt**. The model can still ignore it (Arcanox's random-events script warns "the LLM may still choose to ignore these events"). [Community, hosted by Janitor]

### 21.3 Entry format (what Janitor actually exports)

Native entries carry these fields (seen in live Janitor exports): `activationMode, activationScript, case_sensitive, category, comment, constant, content, enabled, extensions, groupWeight, id, inclusionGroupRaw, insertion_order, key, keys, keyMatchPriority, keysecondary, keysecondaryRaw, keysRaw, keywordsRaw, matchWholeWords, minMessages, name, placement, placementPosition, prioritizeInclusion, priority, probability, selectiveLogic, tags`, plus an optional per-entry `depth`. [Seen]

| Field | Use this | Why |
|---|---|---|
| `activationMode` | `"standard"` on every entry | `"keyword"` or `"constant"` made Janitor treat entries as activation scripts that never fired (Say Thank You, Nov 14, 2026) |
| `constant` | `true` for always-on entries, else `false` | This flag, not the mode, makes an entry always-on |
| `placement` | `"default"` (see 21.9 for Personality and Scenario) | Matches live exports |
| `id` | A UUID string | Matches live exports |
| `keys` and `key` | Same array in both | Entries without `keys` silently fail (the Pomegranate Card) |
| `keysRaw`, `keywordsRaw` | The keys joined with ", " | **All four key fields must match exactly**, with no trailing punctuation (21.6) |
| `matchWholeWords` | `true` | Long sentences and names match cleanly |
| `case_sensitive` | `false` | Typing in lowercase still works |
| `priority` | 1 for lore, 10 for trigger scenes | Scenes win. **[UNVERIFIED]** which direction Janitor treats as "first": its two Help Center articles contradict each other (21.17, test 1) |
| `insertion_order` | Ascending, House Rules first | Predictable order |
| `depth` | `1` on trigger scenes (21.7) | Only the user's newest message can fire them |
| `enabled` | `true` | |

Even a **constant** entry needs a key list, or the importer rejects it (for Momo the keys were like `Momo, Momoka, she, her`). That is the one place a broad key is harmless, because the entry is always on anyway.

### 21.4 How entries are written

Write lorebook entries as **rich prose in labeled bracket sections**, not thin name/keys/content dumps.

```text
[Identity:] ...
[Appearance:] ...
[Personality:] ...
[Speech and Dialogue:] ...
[History:] ...
[Ties:] ...
```

Character entries get full write-ups, but see the size caps in 21.8. Places get their own descriptions and their story role. The Pomegranate Card's book (44 entries) has the House Rules (constant), one or two entries per character (a side character has a bio entry and a "Personality and behavior" entry), places like Willowbrook Bakery, and 28 trigger scenes. Janitor's own advice for ordinary entries is shorter ("1 to 3 sentences usually works best"). The examples in this guide are longer on purpose, so keep each one to a single job.

### 21.5 Encoding: ship ASCII-escaped JSON

On Nov 28, 2026 several live lorebooks were found with garbled punctuation (`â€”` for a dash, `Â·` for a middle dot, `Â£` for a pound sign) in four of them: Pomegranate Card (36 of 44 entries), Pomegranate Card (solo) (24 of 29), the Gothic Card (17 of 62), and the Hearth Card (10 of 38). [Seen] The local source files were clean. Every book with the garbling had been written with Python's `ensure_ascii=False`, and every clean book with `ensure_ascii=True`, so the damage happens somewhere between the file and Janitor (most likely the file being opened or pasted as the wrong text encoding). [Seen for the correlation; the exact step is UNVERIFIED]

**Rule: always write lorebook JSON with `json.dump(..., indent=1, ensure_ascii=True)`.** Characters like the em dash are then stored as `\u2014`, which cannot be mangled. The pre-flight check (27.6) fails any lorebook that contains a byte above 127. Garbled entries also cost tokens and read as noise to the model, so a book with the garbling should be re-imported.

### 21.6 Keys that work

- **Character entries:** name, nicknames, surname, epithets (`a side character, Grey, Greymont, the woodsman, the wolf`).
- **Places:** the place's proper name, not a common noun that fires every turn.
- **Never** use pronouns or everyday words as keys on a normal entry (`she`, `him`, `sister`, `kiss`, `bed`, `sex`, `naked`, `wife`). A scan of several live books found these in them, which makes an entry fire almost every turn and turns the lorebook into a second always-on personality. [Seen]
- Avoid keys that show up in a normal greeting, or the entry fires on message one.
- When two entries fight, narrow one of them.
- **Write `keys`, `key`, `keysRaw`, and `keywordsRaw` identically, with no trailing punctuation.** The live Pomegranate Card book still had a trailing period in `keys` and `keywordsRaw` on 28 trigger entries while `key` and `keysRaw` were clean (a local the Pomegranate Card file had it the other way round, in `keysRaw` and `keywordsRaw`). Which field Janitor reads is unknown, so make them all agree. [Seen; which field is read is UNVERIFIED, test 2]
- **Apostrophes:** in one 50-line trigger set, nine lines contained `'`, and a phone keyboard types the curly `’`. Either write trigger lines without apostrophes, or add a regex key (below).

**Secondary keys** narrow or block an entry. A primary key matches first; the secondary list then adds a rule. The four modes: [Official]

| Mode | The entry fires only if | Use it for |
|---|---|---|
| AND ANY | a main key matched, and at least one secondary word is present | A common first name that needs a second clue |
| AND ALL | a main key matched, and every secondary word is present | A narrow situation |
| NOT ANY | a main key matched, and none of the secondary words is present | Keeping an entry out of the wrong setting |
| NOT ALL | a main key matched, unless all the secondary words appear together | Blocking one exact combination |

Example from Janitor's Help Center: key `music`, secondary `headphones, earbuds, private`, mode NOT ANY. The loud-music entry fires when music is mentioned but stays quiet for private listening. Secondary keys only started working properly on Sep 19, 2025 (changelog, quoted by Arcanum), so an old lorebook may be pickier now than you remember. The numbers stored for each mode in the JSON (`selectiveLogic`) are **[UNVERIFIED]**; read them off an export before you hand-write one.

**Regex keys** (added Sep 27, 2025 per the changelog) are written as `/pattern/flags`. Public example, credited to yhul: `"/love|gentle|tender|care|soft|intimate|feeling|emotion|trust/i"` as a secondary key. For our trigger lines, a regex that tolerates both apostrophes and a final period looks like `/close the shop with me tonight and don['’]t let anyone else in\.?/i`. Test it before you ship it. **[UNVERIFIED]** whether a regex key behaves the same with Match Whole Words on.

### 21.7 Message Depth (global and per entry)

Message Depth is how many recent messages a script scans for keys, newest first. The create form takes **1 to 10 and starts at 3**. [Official / Community] Since Sep 27, 2025 an **entry can set its own depth**, which overrides the script's. [Community, quoting the changelog; Seen: yhul uses 2 to 6 on single entries]

- **Depth 1:** only the user's newest message is scanned, so the bot's replies cannot fire anything and entries cannot set each other off in a loop. [Official] Use this on **trigger scenes** and typed commands.
- **2 to 3:** normal lore such as names and places.
- **4 to 6:** conditions that should hang around for a while, such as an injury, an outfit, or a location. Jin0615's guide recommends starting near 5 and notes that a deep scan keeps old topics alive. [Community]
- A key mentioned four messages ago is out of range at depth 3, and the entry stops. It comes back the next time the word is used. [Official, via Arcanum]

Why this matters: books left at the script default of 3 mean that after `{{user}}` types a trigger line, that line stays inside the scan window for the next turns and the scene note may be injected again. **[UNVERIFIED]** whether that actually makes the bot replay the scene (test 3), but depth 1 on trigger entries removes the question.

### 21.8 Size discipline (there is no token budget slider)

Earlier editions of this guide told you to set a lorebook `token_budget` and listed 2048 and 6144 as examples. **That advice is withdrawn.** The Scripts-era lorebook has no budget field that this chapter could find: the script's settings hold only `{"depth": N}`, and the native entry fields above contain no budget. [Seen] Whether an old `token_budget` value in an imported file is read at all is **[UNVERIFIED]**, so plan as if it is not. What matters instead is how much text actually fires each turn.

Janitor's numbers, for orientation: its free model sees roughly 8,000 to 9,000 tokens in total; permanent text (personality, scenario, advanced prompts, chat memory) should stay under about 2,500 tokens, and Janitor's own tokens article says bots under about 1,500 tend to hold up best. [Official] ([tokens article](https://help.janitorai.com/en/article/tokens-your-ais-memory-budget-brmwx3/), [character page overview](https://help.janitorai.com/en/article/the-basics-the-character-creation-page-overview-15xevon/)) Every fired entry comes out of what is left for the chat itself.

Practical caps, from live books:

- **Character entry:** about 300 to 500 tokens (roughly 1,200 to 2,000 characters). Put deeper history in a **second** entry gated by Min Messages or a secondary key.
- **Trigger scene:** up to about 900 tokens (roughly 3,500 characters). The Pomegranate Card's median is about 3,100 characters.
- **Constant entries:** two at most, short.
- **Never** ship an entry over 8,000 characters. A live DLC book had a 43,584-character entry (about 11,000 tokens, more than the whole free context), and 28,000- and 25,000-character ones. Two Loki entries shared identical keys, so about 20,000 characters fired together.
- Never give two entries identical keys unless they share an inclusion group (21.9).
- Estimate tokens as characters divided by 4. Check the real count in the Debug Panel (21.17).

If the bot's own definition already says something, do not repeat it in the lorebook. Moving text into a lorebook only saves tokens on turns when the entry does **not** fire.

### 21.9 Variety, slow reveals, and placement without code

All of these are settings on the entry form. [Official unless marked]

- **Min Messages** holds an entry back until the chat has that many messages. Use 0 for setting details and 10 or more for deep reveals. Janitor's example: two entries with the same keys, one at 0 (mild curiosity) and one at 20 (full passion). Late trigger scenes work the same way.
- **Inclusion groups.** Give several entries the same Group Label and only one of them fires per turn. Set Probability to 100 and let **Group Weight** pick the winner (it is a lottery: 60 and 40 win about 60% and 40% of the time). Janitor warns that random probability plus random group weight is "double randomness". An entry can sit in several comma-separated groups.
- **Group selection mode.** "Prioritize by number of matched keys" lets the most specific entry win; "Use insertion order" removes the randomness. Use the labels you see in the editor, because Janitor's two guides name these switches differently.
- **Probability under 100** rerolls every message with no "sticky" state. Use it for texture, never for rules, canon, or triggers. dezea's Kamii University book runs most entries at 65 to 85% for exactly that reason. [Seen]
- **Placement.** Community guides put NPC entries in **Personality** and places, events, and scenes in **Scenario**; "Position" (before or after) can only be changed when placement is not Default. [Community] ([Lorebook Breakdown](https://janitorai.com/characters/c1a7ca2a-96b9-472d-aa6a-a9d002016947_character-lorebook-breakdown), [Janitor AI Lorebook Tutorial](https://janitorai.com/characters/34d2de8e-6b83-48ba-b47d-e14c847715e2_character-janitor-ai-lorebook-tutorial)) yhul's published enhancer places two entries in Personality. [Seen] Which placement is strongest for a trigger scene is **[UNVERIFIED]**; Default has worked for us.
- **Chains, not webs.** Janitor's advice for related entries is to link from specific to general (golden retriever mentions dog, dog mentions pet) instead of making every entry name every other one, which floods the prompt. Whether an entry's own text can fire another entry is **[UNVERIFIED]** on Janitor (SillyTavern calls this recursion); test 4.

### 21.10 Ways to use a lorebook

| Pattern | What it looks like | Example (credited) |
|---|---|---|
| Character roster / NPC book | One entry per person, keyed on names and nicknames | The worked examples in this guide; the Janitor AI Lorebook Tutorial (Logan entry) |
| World / location book | Places with atmosphere and facts, aliases for nicknames | dezea's *Kamii University: A Living Campus* (20 entries) |
| Behavior "enhancer" | Rules that switch on in context, grouped so one per theme fires, regex secondary keys, per-entry depth 2 to 6 | yhul's *d33p na$ty enhancer* (lorebook plus a paired Advanced script) |
| Reference library | Hundreds of short entries keyed on terms | @TReX's 150 sex-positions book (a public clone also exists, made via @Waifu_Maker) |
| Gated secrets | Same keys, Min Messages 0 versus 20 | Janitor's "hobby that develops" example |
| Modes with an exit | Trigger, behavior, limit, **exit**, then residue | Jin0615's *Lorebook Script Bible*, LAB 08 |
| Branch isolation | Each intro carries its own location keys so only that branch's lore loads ("let the Opening carry the key") | Jin0615 |
| Secret doors | An obscure key opens a hidden room, NPC, or scene; ordinary routes stay discoverable | Jin0615 |
| Cameos and cheat codes | A typed name or power loads a crossover character or a rule | *DLC, Easter Eggs, Cheats, and more* (a public cameo book: Loki, Spawn, finger-snap time reversal) |
| **Say-the-Line Scenes** | An exact printed sentence unlocks a full extra intro | The Pomegranate Card, the Elysium Ensemble, Treasury (21.11 and Chapter 20) |

Jin0615's useful question for any piece of text: **who owns this?** Needed every reply: the card. Needed only for a topic, scene, or mode: a lorebook entry. Needed only in one start: that opening. [Community] ([Lorebook Script Bible](https://janitorai.com/characters/cff92fa4-116f-4038-a350-9883261b16b6_character-lorebook-script-bible))

### 21.11 Say-the-Line Scenes

**What it is.** A full extra opening, written to greeting quality, lives in a lorebook entry. The card (and a menu greeting) prints the exact sentence to type. When `{{user}}` types it, the entry fires, its first line tells the bot to play the scene as written, and the same rule sits in the always-on House Rules entry and in the definition. It gets around the ten-greeting cap: the Pomegranate Card shipped 28 scenes this way.

**Is it new?** The building blocks are known: keyword-triggered text is what lorebooks do; Jin0615 (Sep 2026) describes secret keys that open hidden scenes and openings that carry their own keys; SillyTavern users discuss lorebooks as scenario hot-swapping tools (only a search snippet of that thread was available, so treat it as unverified). What was **not** found documented anywhere is the whole package: intro-quality pre-written scenes beyond the greeting cap, a printed "say the line" menu, a "play as written" header with a matching rule in two always-on places, and a menu greeting that avoids printing the key in a form that fires it. The honest claim is: **a packaged technique this guide has not seen documented elsewhere on Janitor.**

**Hardening, from the research:**

1. **Entry depth 1** on every trigger entry, so only the user's newest message can fire it and a bot reply that repeats the line cannot.
2. **Probability 100**, priority above the character entries, placement Default (or Scenario, 21.9).
3. All four key fields identical, no trailing punctuation, ASCII-escaped JSON (21.5, 21.6).
4. **Avoid apostrophes** in the printed line, or add a regex key that accepts `'` and `’` (21.6).
5. Add a **guard line** under the `[TRIGGER: ...]` header: `If this scene has already started above, ignore this note and continue.` This protects against replays while the unverified depth question is open.
6. Keep each scene to about 3,500 characters (21.8).
7. For a "late-game" scene, set **Min Messages** (for example 20) and tease it on the card as "unlocks later". This pattern has not been seen documented elsewhere with full scenes.
8. Remember a **public** script shows its source. Decide per bot whether the code should be public, because every scene is readable there.
9. Test every scene in Test Chat (21.17) before delivery.

### 21.12 Scripts (Advanced): what the code can do

An Advanced script is JavaScript that runs right after `{{user}}` sends a message and before the bot replies. [Community, Icehellionx's guide] The API, as far as anyone has documented it:

| Name | Read or write | What it is | How sure |
|---|---|---|---|
| `context.chat.last_message` | read | The latest message text (the user's) | Official examples |
| `context.chat.last_messages` | read | Array of recent messages; each has `.message` and `.is_bot`. Sources disagree on order and length (Message Depth versus the whole chat), so slice it yourself and check the order | Community + Seen in working scripts |
| `context.chat.message_count` | read | How many messages the chat has | Official examples |
| `context.chat.first_message_date`, `last_bot_message_date` | read | Timestamps | Community |
| `context.character.name`, `chat_name` | read | | Community |
| `context.character.personality` | **write** (append) | | Official template |
| `context.character.scenario` | **write** (append) | | Official template |
| `context.character.example_dialogs` | read, maybe write | Sources disagree | **[UNVERIFIED]** |
| `console.log()` | debug | Shows in the Debug Panel | Official |

**Not possible:** `fetch` or any network call, timers (`setTimeout`), `async`/`await`, `document` or `window`, writing globals, and reading Chat Memory. [Community] Janitor publishes no complete API reference. Scripts can be about 300 KB of code and get a few milliseconds to run. [Community]

**Write ES5.** Janitor's own template says "ES5 style: use `var` and regular functions (no `let`/`const` or arrow functions)." The community's newer guide says modern syntax works, and some popular public scripts use it, but ES5 is safe under both claims. Use `var`, `function`, `indexOf`, and regex `.test`. Whether `try/catch` is allowed is **[UNVERIFIED]** (one guide says skipped; yhul wraps everything in it).

Janitor's own starter template:

```js
// ES5 style: use var and regular functions (no let/const or arrow functions)
if (!context.character) context.character = {};
if (!context.character.personality) context.character.personality = "";
if (!context.character.scenario) context.character.scenario = "";
context.character.personality += "\n\nbecomes more relaxed around books and reading";
context.character.scenario += "\n\nSunlight streams through tall windows, illuminating countless book spines.";
```

Source: [Janitor Help Center, How to Use Scripts](https://help.janitorai.com/en/article/how-to-use-scripts-your-beginner-friendly-step-by-step-guide-1bdk5hc/).

**House rules for our scripts:**

1. ES5, guards at the top, append with `+=` or prepend. Never wipe the field.
2. **No cross-message flags (see 21.14).** Prevent duplicates by checking whether your note text is already in the field.
3. Scan the last two or three messages (`last_messages`), not only `last_message`, so a short user turn like `*keeps going*` does not drop the note mid-scene.
4. Make weak words need **two hits** (`pull`, `push`, `hard`, `slide`, `wet` fire on everyday text). A general-use intimacy script should already do this.
5. Credit cloned scripts in the first comment line.
6. Put a debug script **last** in the stack (21.17).
7. Deliver whole, paste-ready script files, never a diff (18.3).

### 21.13 Background scripts ("daemons")

There is no special "daemon" type on Janitor. People use the word for an Advanced script that **runs silently every turn**: it reads the chat, decides, and quietly adds a note, and the user never types a command. Credited examples you can read on Janitor:

- **Onomatopoeia Injection Script** by @dezea (about 20 million messages): when a sexual word appears in the user's message, it adds a note asking for dialogue balanced with sound effects, and removes the note on turns without trigger words. It de-duplicates by checking the text already in the field, which is the right way. [Seen]

  ```js
  if (triggered) {
      if (scenario.indexOf(NOTE_MARKER) === -1) {
          context.character.scenario = SYSTEM_NOTE + "\n" + scenario;
      }
  }
  ```
- **Intimacy Sounds (Cunt-A-Lingus)**, a public script adapted from dezea's: a core note plus sub-libraries (oral, climax, penetration, dirty talk) that inject only when their own words appear; long pools are sampled randomly. [Seen]
- **Gender**, a public script: reads how `{{user}}` describes themselves and injects one matching anatomy and pronoun note. It works alongside the pronoun macros (21.16). [Seen]
- **d33p na$ty enhancer (Advanced half)** by yhul: counts intimacy markers over the last six messages to decide whether a scene is approaching, early, late, or at climax, then appends a pacing nudge, rotating through pools by `message_count`. [Seen]
- Icehellionx's Emotion Engine, Scene Orchestrator, and Action Social Reaction Engine, hosted on the Help Center. [Community, hosted by Janitor]

Scripts that inject intimacy sounds, guest gender, or similar standing notes are background scripts of this kind.

To build one, start at **21.18** (step by step), then copy the template in **21.19**, the three mini-daemons in **21.20**, and read how resident-character daemons are put together in **21.21**. GitHub sources are in **21.22**.

### 21.14 No cross-message persistence: fix the "fires once" idea

**Scripts start fresh on every message.** [Official: "sticky notes"; Community: Icehellionx says there is "no persistent memory between messages"; Arcanox's random-events script says its cooldown will come "when persistence is added"] Nothing a script sets on `context` is guaranteed to exist next turn.

That breaks a pattern seen in earlier scripts: a flag such as `context.character["_injected"] = true` plus a comment like "fires once." The flag cannot do that. What the script really does is inject on **every turn whose user message contains a trigger word**, and on no other turn. Do not write "fires once" in a script or a delivery note. Write "injects on matching turns." Whether the flag survives for even one more turn is **[UNVERIFIED]** (test 7); either way, plan for none.

If you want a note to stay for several turns, raise Message Depth so the trigger word stays in the scan window, or write the script to scan `last_messages`. If you want it to appear once, instead of a flag, check whether the note's own text is already in the field, and accept that it can return.

### 21.15 Faking state: footers, counts, random events, and time

Because nothing persists, "state" lives in the chat or is worked out again each turn:

- **Footer state.** Tell the bot (in the definition, greeting, and example dialogue) to end every reply with a small footer such as `Location: The Quad` and `Time: Late afternoon`. The script reads the bot's last messages from `last_messages` (filter on `.is_bot`), then loads that location's lore. Public example: **Wyverncon Advanced** by @lmaowtfamidoinghere, which also swaps day and night descriptions and gives a percentage chance for named characters to appear in a place. [Seen]
- **Count state.** Use `context.chat.message_count` for things that grow or arrive on schedule: warming up after 10 messages, a phone ringing at message 20. A mood that must last has to be recomputed from the count and the text on every run. [Community]
- **Stat trackers.** Print a tracker line in the bot's reply (`[Trust: 40/100]`), parse it back from the last bot message, and pick behavior tiers. dezea's *NFS Most Wanted RPG Mechanics* is a large public example of a game state with heat levels and bounty; how it carries values between turns we did not trace, so treat the method as **[UNVERIFIED]**. [Seen]
- **Random events.** Roll once per message (`Math.random() < 0.1`), pick one event by weight, append it. Arcanox's *Basic Weighted Random Events* and Icehellionx's *Random Encounter* on the Help Center do this. Arcanox warns: "the LLM may still choose to ignore these events." [Official, hosted by Janitor]
- **Time of day.** `new Date().getHours()` is the common pattern. Whether it reads the user's clock or the server's is **[UNVERIFIED]** (test 8). In-story time from a footer is more reliable.
- **Chains and tags in code.** Icehellionx's *Advanced Lorebook v12* adds tag chaining, `requireAny`/`requireAll`/`requireNone` gates, min and max messages, a per-turn cap (`APPLY_LIMIT`), and a scan window over `last_messages`. It is how people get recursion and caps that the form does not give. [Community, hosted by Janitor]

### 21.16 Pronoun macros and AnyPOV

Janitor fills these from the **persona's** selected pronouns, and they default to they/them when none are set. [Community] ([Dynamic Pronoun Macros guidebook](https://janitorai.com/characters/21262a14-5f7a-420f-b2a3-50df356e85e4_character-%E0%B3%80-dynamic-pronoun-macros-%F0%96%A6%B9-guidebook)) Confirmed on live cards:

| Macro | Shows | Used when |
|---|---|---|
| `{{sub}}` | he / she / they | The person does the action |
| `{{obj}}` | him / her / them | The person receives the action |
| `{{poss}}` | his / her / their | Before a noun (`{{poss}} hand`) |
| `{{poss_p}}` | his / hers / theirs | Without a noun (`the notebook was {{poss_p}}`) |
| `{{ref}}` | himself / herself / themselves | Reflexive (`{{user}} looked at {{ref}}`) |

The reflexive macro is spelled `{{ref}}`, in full. A shortened two-letter form in an old note or card is a typo; change it to `{{ref}}`. Macros say nothing about anatomy; that is what a script like Gender is for (21.13). The persona always wins when it says otherwise.

### 21.17 Test Chat plan for the unverified items

You do not need to publish anything. Create a throwaway lorebook, assign it to a test bot, open Test Chat, press **Show Debug Panel**, and read the **Changes** tab after each message. About 15 minutes covers all of it:

1. **Priority direction.** Two entries, same key, same group, "Use insertion order" on, priorities 1 and 10. Which one shows in Changes?
2. **`keys` versus `key`.** Import one entry whose `keys` ends in a period and `key` does not. Does the typed line without a period fire?
3. **Replay.** Trigger entry at script depth 3: type the line, then send "ok". Does the entry show again on the second turn? Repeat at entry depth 1.
4. **Recursion.** Entry A's text names entry B's key. Does B fire?
5. **`selectiveLogic` numbers.** Set NOT ANY in the editor, export, and read the stored number.
6. **Placement.** Which field does a Default-placement entry land in (Personality or Scenario)? Changes shows it.
7. **Flags.** In a throwaway script, `console.log(context.character._x); context.character._x = 1;`. Does turn two print `1`?
8. **Clock.** Print `new Date().getHours()` and compare with your clock.
9. **Regex and whole words.** Does a regex key still match with Match Whole Words on?
10. **Apostrophes.** Type a trigger line with a straight and a curly apostrophe.

**Debugging script.** Arcanox's [General Debugging Script](https://help.janitorai.com/en/article/general-debugging-script-by-arcanox-lo8xqc/) goes **last** in the stack. It logs the message count and the final personality, scenario, and example dialogue, and typing `arc.debug` pads the fields so you can read the active permanent-token count. Arcanox's own limit is about 2,500 tokens active at once. [Community, hosted by Janitor]

Before every delivery also run Jin0615's minimum test on each scene: the exact key fires; natural phrasing reaches the promised route; an unrelated scene does **not** fire it; two candidate entries do not mush together; a secret stays closed too early; one intro does not bleed into another; and leaving the location or mode stops the old state from winning. Repeat the pair of positive and negative runs after you change keys, gates, or depth. [Community]

### 21.18 Build your own background daemon, step by step

A **daemon** is an Advanced script that runs silently on every turn: it reads the chat, decides, and adds a short note (or a standing block) to the bot's text. The user never types a command. Public Janitor profiles include working examples of this pattern, and the sections below turn the technique into a recipe you can copy. The structure was learned from public daemons, and nothing here depends on any one character. (Examples in 21.13 show what daemons do. This section is how to make one.)

> **The no-persistence truth.** A daemon has **no memory**. Janitor gives scripts no storage between messages (21.14). Everything a daemon "knows" is re-read from the chat on this turn (`last_message`, `last_messages`, `message_count`), or it is text the bot itself wrote last turn (a footer). Never write a daemon that expects a variable to survive. If you need state, use a footer (21.15) or a count.

**Step 1. Where it is created and assigned.** Profile menu, **Scripts**, **New Script**, pick **Advanced** (not Lorebook), paste the code, save. Then open the bot's editor and **assign** the script to the bot. It does nothing until it is assigned (21.2). Exact menu labels can change between app versions. [Official, labels **UNVERIFIED**] Two other homes exist: a lorebook entry set to Advanced (the script then runs only when the entry's keys match, so give it stand-in keys that are always present, Probability 100, Min Messages 0, Constant if the switch is offered), or one script file in a lorebook script stack. Public daemon headers say exactly this. [Seen]

**Step 2. Read the messages.** The script receives the chat as `context.chat`:

| Read | What you get | Daemon use |
|---|---|---|
| `last_message` | The user's newest text | Cheapest trigger source |
| `last_messages` | Array of recent items with `.message` and `.is_bot` | Window scans, footers, pacing |
| `message_count` | A number | Cadence, rotation, cooldown |

Rules that save you pain: turn every item into a string with a fallback (`String(m.message || "")`); lowercase it; replace curly apostrophes `\u2018 \u2019` with a straight one so phone keyboards match; keep `is_bot` so you can tell the bot's own footer from the user's words. **The order and length of `last_messages` are not agreed** (Wyverncon and Tydorius assume oldest first, yhul's script detects it, and Flythos reports the new user message is included and Message Depth does not trim it). **[UNVERIFIED]** The template slices the window itself and flips the order if the newest message sits last. Test it once with the debug script (Step 13).

**Step 3. Trigger word lists and regex.** Write each trigger as a regex literal with word boundaries, never a bare substring: `/\brain(?:s|ing|ed)?\b/` matches "raining" but not "brain". Keep two lists per topic: **strong** words (one hit fires) and **weak** words that fire on everyday text (`hard`, `slide`, `wet`, `cold`), which need **two hits** in the window. Normalize first, then test: `pattern.test(text)`. Test every pattern against a good line, a near miss, and a plain line (Step 13).

**Step 4. Build the note.** One note, one purpose. Write it as an instruction to the model, in the present tense, short (a guide for the sandbox suggests keeping each addition to a few hundred characters, and about 27,000 characters for everything added in a turn [Community]). Put the lines in an **array of strings and `join("\n")`** so each rule is one line you can edit. Start the first line with the **marker** (Step 5). Say when the note ends ("this reply only"). Models can still ignore it, so do not promise an outcome.

**Step 5. Marker de-duping.** Give every block a unique first line such as `[ALEX_DAEMON ...]`. Before you inject, test `field.indexOf(MARKER) === -1`. This stops a second copy when the same script is in the stack twice, when a lorebook entry adds the same thing, or when the script runs again. Never use "fires once" flags on `context.character` (21.14).

**Step 6. Injecting into personality or scenario.** Only `personality`, `scenario`, and `example_dialogs` reach the model. [Community] Put **standing traits** (who someone is, how they speak) in `personality`; put **this-turn situations** (weather, an event, a pace nudge) in `scenario`. **Always append with `+=`**, so you never wipe the card's own text. Prepending to `scenario` (dezea's habit) puts the note first. Which end the model weights more is not confirmed. **[UNVERIFIED]**

**Step 7. Random pools.** Put 5 to 20 short options in an array, pick one or two with a small `pick(array, n)` that never repeats inside one turn, and list the picks in the note ("Details to pick from: a / b"). `Math.random()` gives fresh variety every turn at no cost. Because there is no memory, you cannot stop a pool from repeating *across* turns, except with Step 9. Weighted choice (a number per option) is in mini-daemon B.

**Step 8. Sub-libraries.** Split a big daemon into a lean **core** that is always on, plus **sub-libraries** that load only when their own words appear. Each library is a small object: `strong`, `weak`, `fixed` text, an optional `pool`. Loop the list, test, and push a note for each hit. Cap the number of libraries per turn (two or three) so a busy message cannot flood the prompt.

**Step 9. Message-count rotation.** `message_count % n` walks through `n` options in order, one per message, with no memory. Use it for cadence ("open on a sound, then a gesture, then a line"), for a cooldown (run an event only when `count % 4 === 0`), and as a fallback for a footer the bot forgot to print. Regenerating a reply may reuse the same count. **[UNVERIFIED]**

**Step 10. Pacing over the last N messages.** Count how many tension words appear across the last 3 to 6 messages, then map the count to a phase: calm, rising, peak. Add one pacing line for that phase. This is how a daemon can tell "building up" from "boiling over" with no stored state. A larger window reads more history but costs more to scan and reacts more slowly.

**Step 11. ES5 style and hardening.** Use `var`, plain `function`, `indexOf`, `.test`, and strings joined with `+` (no backticks, `let`, `const`, or arrows). Janitor's own template says ES5. A community guide says modern syntax works if the first line is `"use worker";`, but one public copy of that script says "this may not work", so treat that as **[UNVERIFIED]**. Wrap the body in an **IIFE** (`(function () { ... })();`) so your variables stay private, check `typeof` and fall back on each field, and wrap it in `try/catch` so a typo cannot break the chat. (`try/catch` is **[UNVERIFIED]** in the sandbox, and several working public scripts use it.)

**Step 12. Stacking order.** Scripts run in the order they are assigned, and a later script sees what an earlier one added. [Community] Put the daemon that defines identity or state **first**, flavor and sound scripts after it, and a **debug script last**. A daemon that pairs with a host or world script should yield to it: its header comment says so, and its core block says "I am not the world."

**Step 13. Test with a debug script.** Use three layers, cheapest first.

1. **In node on your own computer.** Paste the script body into a function with a fake `context`, run it twice, and read the result. It catches syntax and double-injection bugs in seconds:

```js
// node test.js
var fs = require("fs");
var src = fs.readFileSync("daemon.js", "utf8");
var run = new Function("context", src);
var ctx = {
  character: { name: "Alex", personality: "", scenario: "" },
  chat: { last_message: "It is raining, hurry", message_count: 8,
          last_messages: [{ message: "It is raining, hurry", is_bot: false }] }
};
run(ctx); run(ctx);                         // twice: the marker must stop a double add
console.log(ctx.character.personality);
console.log(ctx.character.scenario);
```

2. **The script's own debug flag** (`DEBUG = true`) prints phase, count, and field sizes with `console.log`, and a **force word** (a trigger you invent, like `dm.force`) lets you fire a random event on demand.
3. **Test Chat with the Debug Panel**, **Changes** tab, plus Arcanox's [General Debugging Script](https://help.janitorai.com/en/article/general-debugging-script-by-arcanox-lo8xqc/) placed **last** (21.17). Then run the Test Chat plan there, especially item 7 (does state survive?) and item 8 (is the clock real?).

### 21.19 The full daemon template (copy and paste)

This template was written fresh for this guide. It follows the structure of public background daemons. It is plain ES5, tested in node (empty chat, two runs, no double add), and safe to paste on any bot. **Paste Parts 1 to 4 in order, into one Advanced script, as one file.** Part 1 opens the function and Part 4 closes it. Change `NAME`, rewrite the core block, and edit the libraries.

What it does each turn: reads the last 3 messages; always adds a core block to `personality` (once); adds keyed notes, a pacing line, and a cadence line to `scenario` (once per turn); skips a block if its marker is already there.

```js
// ===== PART 1 of 4: header, guards, settings, reading the chat =====
// RESIDENT DAEMON TEMPLATE (ES5: var + plain functions, no let/const/arrows)
// Structure follows the pattern of public background daemons (header, guards, marker, inject).
// Purpose: a silent script that adds a standing block, plus keyed notes, each turn.
// Pairing: it never owns the world. A host/world script stays in charge.
// Setup: Scripts > New > Advanced, paste, assign to the bot, put it ABOVE flavor scripts.
(function () {
  try {
    if (typeof context === "undefined" || !context) return;
    if (!context.character) context.character = {};
    if (!context.chat) context.chat = {};
    if (typeof context.character.personality !== "string") context.character.personality = "";
    if (typeof context.character.scenario !== "string") context.character.scenario = "";

    // ---------- 1. SETTINGS ----------
    var NAME = "ALEX";                    // change per daemon; keep it unique
    var MARK_CORE = "[" + NAME + "_DAEMON"; // marker: first words of the core block
    var MARK_NOTE = "[" + NAME + "_NOTES]"; // marker: first words of the keyed notes
    var SCAN = 3;                         // how many recent messages to read
    var DEBUG = false;                    // true = console.log into the Debug Panel

    // ---------- 2. READ THE MESSAGES (newest first, lowercase) ----------
    function textOf(m) {
      if (m && typeof m === "object") return String(m.message || m.content || "");
      return String(m || "");
    }
    function norm(s) {                     // straight quotes so phone apostrophes match
      return String(s || "").toLowerCase().replace(/[\u2018\u2019]/g, "'");
    }
    var last = norm(context.chat.last_message);
    var raw = context.chat.last_messages || [];
    var recent = [], i;
    for (i = 0; i < raw.length; i++) recent.push({ t: norm(textOf(raw[i])), bot: !!(raw[i] && raw[i].is_bot) });
    // The array order is UNVERIFIED: if the newest item is last, flip it.
    if (recent.length > 1 && last && recent[recent.length - 1].t === last && recent[0].t !== last) {
      recent.reverse();
    }
    if (recent.length === 0 && last) recent.push({ t: last, bot: false });
    recent = recent.slice(0, SCAN);
    var windowText = "";
    for (i = 0; i < recent.length; i++) windowText += " " + recent[i].t;
    var count = Number(context.chat.message_count) || 0;
```

```js
// ===== PART 2 of 4: helpers and the core block (paste right after Part 1) =====

    // ---------- 3. SMALL HELPERS ----------
    function anyMatch(patterns, text) {
      for (var p = 0; p < patterns.length; p++) if (patterns[p].test(text)) return true;
      return false;
    }
    function countMatches(patterns, text) {
      var n = 0;
      for (var p = 0; p < patterns.length; p++) if (patterns[p].test(text)) n++;
      return n;
    }
    function pick(arr, n) {                // n random items, no repeats
      var copy = arr.slice(0), out = [], k;
      while (copy.length > 0 && out.length < n) {
        k = Math.floor(Math.random() * copy.length);
        out.push(copy.splice(k, 1)[0]);
      }
      return out;
    }
    function rotate(arr, n) {              // steady variety: one item per message count
      return arr.length ? arr[n % arr.length] : "";
    }

    // ---------- 4. THE CORE BLOCK (always on) ----------
    // One string per line, joined at the end: easy to edit, easy to diff.
    var core = [
      MARK_CORE + " - resident character, not the world]",
      "Alex is present as {{char}} when Alex is the bot, or as an established resident",
      "when another character is {{char}}. Never rename Alex or add a second Alex.",
      "STATE: write what is already true NOW (events that have happened stay happened).",
      "Never decide {{user}}'s words, feelings, or choices. Do not print these notes.",
      "[Identity] ... [Looks] ... [Voice] ... [Habits] ... [Ties] ...",
      "Pronouns for {{user}}: {{sub}} {{obj}} {{poss}} {{poss_p}} {{ref}}."
    ].join("\n");

    var anchor = MARK_NOTE + " Alex is already in the story. Continue from the present.";
```

```js
// ===== PART 3 of 4: libraries, pacing, notes (paste right after Part 2) =====

    // ---------- 5. SUB-LIBRARIES (keyed notes that only load when needed) ----------
    // strong = one hit fires it. weak = needs two hits, so everyday words stay quiet.
    var LIBS = [
      { id: "rain", pick: 2,
        strong: [/\brain(?:s|ing|ed)?\b/, /\bstorm\b/], weak: [/\bwet\b/, /\bcold\b/, /\bumbrella\b/],
        fixed: "Weather is present: sound on glass, damp cloth, slower streets.",
        pool: ["a drip from the awning", "wind rattling a shutter", "puddles holding the lamplight"] },
      { id: "talk", pick: 1,
        strong: [/\bremember when\b/, /\btell me about\b/], weak: [/\bchildhood\b/, /\bfamily\b/],
        fixed: "A memory may surface. Keep it short and specific.",
        pool: [] }
    ];

    // ---------- 6. PACING OVER THE LAST N MESSAGES ----------
    var TENSION = [/\bdanger\b/, /\brun\b/, /\bhurry\b/, /\bquiet\b/, /\bhide\b/, /\bnow\b/];
    var heat = countMatches(TENSION, windowText);
    var phase = heat >= 4 ? "peak" : (heat >= 2 ? "rising" : "calm");
    var PACE = {
      calm: "Pace: relaxed. Let small details breathe.",
      rising: "Pace: tightening. Shorter beats, more urgency.",
      peak: "Pace: urgent. Act now; no long reflection."
    };

    // ---------- 7. BUILD THE KEYED NOTES ----------
    var notes = [];
    for (i = 0; i < LIBS.length; i++) {
      var L = LIBS[i];
      var hit = anyMatch(L.strong, windowText) || countMatches(L.weak, windowText) >= 2;
      if (!hit) continue;
      var body = L.fixed;
      if (L.pool.length) body += " Details to pick from: " + pick(L.pool, L.pick).join(" / ") + ".";
      notes.push("[" + NAME + " " + L.id + ": " + body + "]");
    }
    notes.push("[" + NAME + " " + PACE[phase] + "]");
    var cadence = ["Open on a sound.", "Open on a gesture.", "Open on a line of dialogue."];
    notes.push("[" + NAME + " cadence: " + rotate(cadence, count) + "]");
```

```js
// ===== PART 4 of 4: inject, debug, close (paste right after Part 3) =====

    // ---------- 8. INJECT (append only; the marker stops double adds) ----------
    if (context.character.personality.indexOf(MARK_CORE) === -1) {
      context.character.personality += "\n\n" + core;
    }
    if (context.character.scenario.indexOf(MARK_NOTE) === -1) {
      context.character.scenario += "\n\n" + anchor + "\n" + notes.join("\n");
    }
    if (DEBUG) {
      console.log(NAME + " phase=" + phase + " count=" + count + " notes=" + notes.length);
      console.log("personality chars: " + context.character.personality.length);
      console.log("scenario chars: " + context.character.scenario.length);
    }
  } catch (err) {
    // A daemon must never break the chat. Fail quiet; log if the panel is open.
    try { console.log("daemon error: " + err); } catch (e2) { /* ignore */ }
  }
})();
```

Where to change it: `NAME` (unique marker), `SCAN` (window size), the core array (the standing block), `LIBS` (the sub-libraries), `TENSION` (what counts as heat), `cadence` (the rotation list). Everything inside `core` is a placeholder. The `[Identity] ... [Looks]` line is a slot for your own lines.

### 21.20 Three mini-daemons (generic, ES5, tested)

Each one is a whole script you can paste on its own. All three were run in node with fake chats (normal case, empty chat, and a second run on the same context).

**A. Mood / state daemon.** The bot prints a footer `Mood: wary` at the end of each reply (the script asks for it). Next turn the script reads the newest bot message, finds the mood, and injects a note for that mood. No footer yet means `calm`. This is persistence by text (21.15), so a weak model may forget the footer. Then the mood falls back to `calm`.

```js
// MOOD / STATE DAEMON: the bot prints "Mood: wary" under each reply; we read it back.
(function () {
  if (!context.character) context.character = {};
  if (typeof context.character.scenario !== "string") context.character.scenario = "";
  var raw = (context.chat && context.chat.last_messages) || [];
  var last = String((context.chat && context.chat.last_message) || "");
  var list = raw.slice(0);
  // flip to newest-first if the newest message sits at the end (order is UNVERIFIED)
  if (list.length > 1 && list[list.length - 1] && list[list.length - 1].message === last) list.reverse();
  var mood = "";
  for (var i = 0; i < list.length && !mood; i++) {
    if (!list[i] || !list[i].is_bot) continue;               // only the bot's own footers
    var m = /mood:\s*(calm|wary|warm|angry)/i.exec(String(list[i].message || ""));
    if (m) mood = m[1].toLowerCase();
  }
  if (!mood) mood = "calm";                                  // no footer yet: default
  var NOTES = {
    calm: "Relaxed, open, easy humor.",
    wary: "Guarded, short answers, watches exits.",
    warm: "Soft voice, leans in, shares more.",
    angry: "Clipped, blunt, no jokes until addressed."
  };
  var tag = "[MOOD_STATE]";
  if (context.character.scenario.indexOf(tag) === -1) {
    context.character.scenario += "\n\n" + tag + " Current mood: " + mood + ". " + NOTES[mood] +
      " End every reply with a final line: Mood: <calm|wary|warm|angry>. Change it only for a reason.";
  }
})();
```

**B. Random-event daemon.** Rolls about 12% on every 4th message (the cooldown comes from `message_count`, not from memory), picks a weighted event, and adds it for this reply only. Typing `dm.force` fires one for testing.

```js
// RANDOM-EVENT DAEMON: 12% roll, weighted pick, and a cooldown made from message_count.
(function () {
  if (!context.character) context.character = {};
  if (typeof context.character.scenario !== "string") context.character.scenario = "";
  var count = Number(context.chat && context.chat.message_count) || 0;
  var last = String((context.chat && context.chat.last_message) || "").toLowerCase();
  var EVENTS = [
    { w: 5, text: "A light rain starts." },
    { w: 3, text: "A stranger knocks, then leaves a note." },
    { w: 1, text: "The power flickers and dies for a moment." }
  ];
  var forced = last.indexOf("dm.force") !== -1;              // test word: always fires
  var allowed = count % 4 === 0;                             // cooldown: only every 4th message
  if (!forced && !(allowed && Math.random() < 0.12)) return;
  var total = 0, i;
  for (i = 0; i < EVENTS.length; i++) total += EVENTS[i].w;
  var roll = Math.random() * total, chosen = EVENTS[0];
  for (i = 0; i < EVENTS.length; i++) { roll -= EVENTS[i].w; if (roll < 0) { chosen = EVENTS[i]; break; } }
  var tag = "[EVENT]";
  if (context.character.scenario.indexOf(tag) === -1) {
    context.character.scenario += "\n\n" + tag + " " + chosen.text +
      " Work it into this reply only, then let it pass. The model may still ignore it.";
  }
})();
```

**C. Pronoun / identity daemon** (the Gender style). It reads how `{{user}}` describes themselves, tests rules in order (first match wins), and adds one short note. It adds nothing when nothing was said, and the persona always wins. It goes with the pronoun macros (21.16).

```js
// PRONOUN / IDENTITY DAEMON (Gender-style): read how {{user}} describes themselves.
(function () {
  if (!context.character) context.character = {};
  if (typeof context.character.scenario !== "string") context.character.scenario = "";
  var raw = (context.chat && context.chat.last_messages) || [];
  var text = String((context.chat && context.chat.last_message) || "");
  for (var i = 0; i < raw.length; i++) if (raw[i] && !raw[i].is_bot) text += " " + raw[i].message;
  text = text.toLowerCase().replace(/[\u2018\u2019]/g, "'");
  var RULES = [                                              // first match wins: order matters
    { id: "they", re: [/\bthey\/them\b/, /\bnon[\s-]?binary\b/, /\benby\b/],
      note: "{{user}} uses they/them." },
    { id: "she", re: [/\bshe\/her\b/, /\b(?:i'?m|i am) (?:a )?(?:girl|woman|lady)\b/],
      note: "{{user}} uses she/her." },
    { id: "he", re: [/\bhe\/him\b/, /\b(?:i'?m|i am) (?:a )?(?:guy|man|dude)\b/],
      note: "{{user}} uses he/him." }
  ];
  var pickRule = null, r, p;
  for (r = 0; r < RULES.length && !pickRule; r++) {
    for (p = 0; p < RULES[r].re.length; p++) if (RULES[r].re[p].test(text)) { pickRule = RULES[r]; break; }
  }
  if (!pickRule) return;                                     // nothing said: add nothing
  var tag = "[USER_IDENTITY]";
  if (context.character.scenario.indexOf(tag) === -1) {
    context.character.scenario += "\n\n" + tag + " " + pickRule.note +
      " The persona always wins if it says otherwise. Never joke about it.";
  }
})();
```

### 21.21 Resident-character daemons ("daemon characters")

Public script profiles can hold character daemons as well as behavior daemons. They are **not** character cards. The card definitions on Janitor are not readable without logging in (the character definition endpoint returns 401 for them), and the ones titled as daemons turn out to be **Advanced scripts that carry a whole character** in their text. [Seen] In one large public collection of 72 scripts, six have "daemon" in the title (four resident characters, one more character daemon, and one meta "out of character" layer), plus satellite lorebooks that go with them.

**How a resident-character daemon differs from a behavior daemon:**

| | Behavior daemon (21.13) | Resident-character daemon |
|---|---|---|
| Job | Reacts to words with a short note | Adds a standing character or rules block |
| Runs | Only when words match | Every turn, always on |
| Size | A few hundred characters per note | Often 12,000 to 33,000 characters of text [Seen] |
| Output | Notes in `scenario` | A core block in `personality` plus a short anchor in `scenario` |
| Typical split | One script | Core script plus a **satellite lorebook** of keyed detail |

**The mechanism, in order of how the text is built:**

1. **Header comment.** Purpose, what the state is at install, a pairing or yield rule (a world or host script stays in charge), and the setup steps. It reads like a README inside the file.
2. **Guards.** Same as 21.12: create the fields if they are missing.
3. **One array of strings, joined with `"\n"`.** One rule per line. The first line is the **marker** (`[NAME_DAEMON ...]`).
4. **Identity rule.** The resident is present either as `{{char}}` (when the bot is that character) or as an established resident when another character is `{{char}}`. Never a duplicate, never renamed.
5. **A time-pinned state block.** "CURRENT STATE: this has already happened. Do not replay it." Past events are written as *completed history*, so the model carries on from the present instead of retelling the origin.
6. **An agency fence.** Never decide `{{user}}`'s words, feelings, or choices. Do not print the notes.
7. **Format rules.** Length, point of view, how to write speech.
8. **Canon and profile.** The facts the character needs, in short labeled lines.
9. **Pronoun-macro note.** Use `{{sub}}`, `{{obj}}`, `{{poss}}`, `{{poss_p}}`, `{{ref}}` for `{{user}}` (21.16).
10. **Inject.** `personality += block` only if the marker is missing, and a short **anchor** line in `scenario` (with its own marker, checked with `indexOf`) so the model sees a pointer to the standing block every turn.

**Wiring.** Assign it like any Advanced script, and put it **above** the flavor scripts (21.18, step 12). Two variants: **always-on** (the script just runs) and **keyed** (as a lorebook Advanced entry, with keys such as the character's name, so it only costs tokens when that character is relevant). The header comment of his daemons recommends the always-on settings from Step 1 if the script lives in a lorebook entry. [Seen]

**Satellite lorebooks.** Keep the always-on core lean and move detail that is only sometimes needed (body, wardrobe, relationships, side events) into a **separate keyed lorebook**. The core holds the rules and identity. The satellite adds a paragraph only when its keys appear. This is the same "core plus sub-libraries" split as Step 8, but across two scripts.

**The size trade-off.** The script text is not shown in the bot's token counter, but it still fills the prompt on every turn. Arcanox's debug-script limit is about 2,500 active tokens (21.17), and our size rules are in 21.8. A 20,000-character core is about 5,000 tokens. Two ways to stay sane: split the core from the satellites, and **never repeat the same traits in the card and in the daemon**. Pick one home for each fact.

**Build one:** copy the template (21.19), set `NAME`, replace the `core` array with the ten parts above (each as one or two lines), keep the `MARK_CORE` check, move optional detail into `LIBS` or a satellite lorebook, and test with Step 13. Credit line for anything you publish: "structure based on public background daemons, including the Diana daemon pattern."

### 21.22 The GitHub catalog

There is **no large Janitor lorebook collection on GitHub**, only a handful of script collections and tools. The repository the community points to as the big one, FcGod's *JanitorAI-Scripts-Centralized-Repository*, is a **hub for Icehellionx's guide books**: its `Scripts/` and `Lorebooks/` folders are empty files. The largest real set of Janitor scripts is **Tydorius/JanitorAI_Scripts**, and one of the largest public Advanced script collections found for this chapter is a single Janitor profile with 72 scripts (linked in the Daemon row below). Each row below gives a link, the author, and a technique worth stealing. Rows marked "listing" were only read from the GitHub description, not opened. This catalog was compiled on Nov 28, 2026. Licenses vary, so credit the author and check the repository's license before you reuse code.

| Category | Item | Author | Technique worth stealing |
|---|---|---|---|
| Daemon | [Dice Controller](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Background interception of `/roll` and bot roll requests, with exact dice math injected to narrate and a hidden or visible toggle |
| Daemon | [Anti-Omniscience Investigation](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Always-on anti-spoiler rules plus flag-gated content, so the bot cannot know what the user has not found |
| Daemon | [modern-combat.js](https://github.com/magicshortbow/bot-scripts) | magicshortbow | Stack handoff: an earlier script sets a field, this one reads it and shapes combat prompts (MIT) |
| Daemon | [Public background daemons](https://janitorai.com/hampter/script/user/4b1b9a18-ee61-4a46-9ed6-736005c10c62?page=1) | (public Janitor profile) | Core block plus marker, time-pinned state, anchor in `scenario`, satellite lorebooks (21.21) |
| State | [Hidden Persistent Memory](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | State encoded as zero-width characters the bot repeats, parsed back from `last_messages` (the author tested that they persist) |
| State | [Persistent Flags](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | A visible hex flag string with anti-cheat checks that unlocks lore |
| State | [Advanced Faction Management](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Silent stat tracking in normal play, a full command UI only when asked |
| State | [TimeDelay](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Message-count and hour thresholds reveal clues gradually |
| State | [janitor_ai_engine](https://github.com/neolaw84/janitor_ai_engine) | neolaw84 | Game state saved in a `[SCRIPT_SECRET]` block the bot repeats, plus a build scaffold that compiles down to ES5 (MIT) |
| State | [janitor-ai-eval](https://github.com/neolaw84/janitor-ai-eval) | neolaw84 | A hand-written interpreter for code snippets, because `eval` is blocked |
| Random events | [Event lore and weighted choice](https://fcgod.github.io/JanitorAI-Scripts-Centralized-Repository/) | Icehellionx | Randomized story beats and the eight-line weighted-choice function (guide ch. 16 and Appendix C) |
| Random events | [JanitorAI Script Builder](https://github.com/MellowFlloww/JanitorAI-Script-Builder) | MellowFlloww | Form-driven generator with random, time, pacing, and memory modules (listing and file names only) |
| Lorebook templates | [Complex Lorebook](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Cascading activation (an entry emits trigger words that wake others), timelines, priorities, filters |
| Lorebook templates | [Adaptive Lorebook and Progressive Sentence](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Each entry exists as full, summary, and bullet versions and shrinks as the budget tightens |
| Lorebook templates | [Multiple Character and Context-Aware](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Only characters named in recent messages load, at a detail level that fits the budget |
| Lorebook templates | [Context Control](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | A master script publishes a token allowance that the other scripts obey |
| Lorebook templates | [The Lorebook Compendium](https://github.com/aceeenvw/lorebook-compendium) | aceeenvw | Card-versus-lorebook decisions, gating, regex, and keyword-collision advice (one creator's method) |
| Lorebook templates | [Elden Ring lorebook](https://github.com/jeremy-green/elden-ring-lorebook) | jeremy-green | A 1,216-entry fandom lorebook in SillyTavern format (README only) |
| Utility / debug | [PropertyExploration debug script](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | Logs every `context` property and its type; notes that only three fields reach the model |
| Utility / debug | [Janitorai-script-lab](https://github.com/10010011011/Janitorai-script-lab) | 10010011011 | A browser sandbox with static analysis, simulated chat, and a soak test (MIT) |
| Utility / debug | [Janitor-AI-Script-Bridge](https://github.com/Flythos/Janitor-AI-Script-Bridge) | Flythos | Runs Janitor scripts in SillyTavern, and its source records the `context` API as user-tested |
| Utility / debug | [Lorebook converters](https://github.com/PuppyWasTaken/JAI-Lorebook-Converter) and [LBconverter](https://github.com/dwenne/LBconverter) | PuppyWasTaken, dwenne | Janitor lorebook JSON to and from SillyTavern (listing only; they do not convert Advanced scripts) |
| Utility / debug | [Dev notes: janitorai_scripts.md](https://github.com/Tydorius/JanitorAI_Scripts) | Tydorius | A tested API sheet: allowed and blocked JavaScript, window scanning, zero-width persistence, two-pass activation |

**Five to start with:** (1) Tydorius's repository, for Hidden Persistent Memory and the Dice Controller; (2) the Icehellionx guide hub, for the sandbox rules and the appendix templates; (3) Flythos's Script-Bridge, for the user-tested API notes; (4) neolaw84's janitor_ai_engine, for the state-block pattern; (5) Janitorai-script-lab, for a test sandbox. Skipped on purpose: tools that bulk-export other creators' bots or chats.

**Conflicts to remember.** The Icehellionx guide says "fake memory by writing notes into the scenario", which conflicts with Janitor's own "sticky notes" wording (test 7 in 21.17 decides it). The guide also lists `try/catch` and arrows as not allowed, while Tydorius's scripts use both after `"use worker";`. Our rule stays ES5 with a guarded `try/catch`.

### 21.23 Swapping a lorebook, and sources

A lorebook can be replaced on Janitor **without** touching the published card. That makes it the one part of a live bot that can still be changed safely without a full re-import. Always replace it on Janitor when it changes (20.9), and when only adding entries, send them as standalone paste-ready text.

Sources for this chapter: Janitor Help Center ([What Are Scripts](https://help.janitorai.com/en/article/what-are-scripts-a-beginner-friendly-overview-1s89w2x/), [How to Use Scripts](https://help.janitorai.com/en/article/how-to-use-scripts-your-beginner-friendly-step-by-step-guide-1bdk5hc/), [In-Depth Guide to Script Creation](https://help.janitorai.com/en/article/in-depth-guide-to-script-creation-f8a0ol/) with Icehellionx's [PDF](https://files.catbox.moe/dccueu.pdf) and [GitHub hub](https://fcgod.github.io/JanitorAI-Scripts-Centralized-Repository/), [General Debugging Script](https://help.janitorai.com/en/article/general-debugging-script-by-arcanox-lo8xqc/) and [Basic Weighted Random Events](https://help.janitorai.com/en/article/basic-weighted-random-events-by-arcanox-1ai4r15/) by Arcanox, [Random Encounter](https://help.janitorai.com/en/article/random-encounter-by-icehellionx-arucex/) and [Advanced Lorebook](https://help.janitorai.com/en/article/advanced-lorebook-by-icehellionx-peps4q/) by Icehellionx); Arcanum RPGs ([scripts](https://arcanumrpgs.com/blog/janitor-ai-scripts/), [lorebooks](https://arcanumrpgs.com/blog/janitor-ai-lorebook/)); the [SillyTavern World Info docs](https://docs.sillytavern.app/usage/core-concepts/worldinfo/) for the concepts Janitor shares; public scripts by dezea ([Onomatopoeia](https://janitorai.com/scripts/a2623eda-3f2e-41d1-b2ff-1d296a590f40), [Kamii University](https://janitorai.com/scripts/9e345de7-1e25-4f1b-8aec-6ea0b10b8b6b), [NFS RPG Mechanics](https://janitorai.com/scripts/6bc7ec63-ed98-40ad-ba15-6ec2b42cbf99)), yhul ([lorebook](https://janitorai.com/scripts/ed8dba72-7d59-4508-856b-ac585f684395), [Advanced](https://janitorai.com/scripts/a6d34d62-a063-4a5a-8b9d-1095d5614379)), and [Wyverncon Advanced](https://janitorai.com/scripts/ce133475-0600-49de-a4ce-1fb69cd18499). A large public Janitor script collection (72 scripts; page through `?page=1` to `?page=4` of that profile's public script list) was read the same way, from Janitor's public script pages. Also used for 21.18 to 21.22: the GitHub repositories linked in the catalog table (Tydorius, FcGod, magicshortbow, neolaw84, Flythos, 10010011011, MellowFlloww, aceeenvw, jeremy-green), read on Nov 28, 2026.

---

## 22. Card Files: Fields, the Import PNG, the Zip, and copy_me

### 22.1 Which text goes in which field

| Card field | What goes in it |
|---|---|
| `name` | The card title, with **no vertical bar** in it (`Pomegranate Card - The Vixen`) |
| `description` | The **definition** (the model-facing personality text) |
| `personality` | The **bio HTML**, at the top level **and** in `data` |
| `creator_notes` | The same bio HTML |
| `scenario` | The scenario |
| `first_mes` | Intro 1 |
| `alternate_greetings` | Intros 2 to 10 |
| `mes_example` | Example dialogue |
| `tags` | Plain words. **No `#` at the start** of any tag |
| `extensions.janitor.chat_name` | The chat name. For multi-character cards, the names separated by vertical bars |

Janitor builds the bio from `personality`. The Gothic Card (Nov 20-21, 2026) went out with `personality` emptied, and the card arrived with **no HTML at all**. Janitor also reads the top-level V1 fields (`first_mes`, `description`, `mes_example`, `personality`, `creator_notes`), so after any change update **both** the top level and `data`.

### 22.2 The chat-name file

The **card name** cannot contain a vertical bar, but the **chat name** for a multi-character bot is exactly the cast with vertical bars between them, never the bot's title. It ships as its own file, `copy_me/00b_CHAT_NAME.txt`:

```text
The Pomegranate Card | the adopted sister | a side character | a side character | a side character | a side character
```

A chat-name fix is sent as text in chat, not as a new zip.

### 22.3 The import PNG: the Treasury writer

Every import PNG is written the same way as the shipped `Hero_Party_IMPORT_CARD_HD.png`:

- **RGB** (not palette, not RGBA), full colour, **full resolution**. Never resize, and never quantize to 256 colours. A palette/pngquant PNG broke an import before; the compact palette Treasury file is a leftover and is never shipped.
- Chunk order: `IHDR`, `IDAT`..., **one `tEXt` chunk named `chara`**, then `IEND`. The `chara` text is base64 of the Character Card V2 JSON.
- Any old `chara` chunk is removed first, so there is never more than one.

```python
import base64, json, struct, zlib
from PIL import Image

def ch(t, b):
    return struct.pack('>I', len(b)) + t + b + struct.pack('>I', zlib.crc32(t + b) & 0xffffffff)

def write_card(cover_path, card, out_png):
    Image.open(cover_path).convert('RGB').save(out_png, format='PNG', compress_level=9)
    raw = open(out_png, 'rb').read()
    payload = b'chara\0' + base64.b64encode(json.dumps(card, ensure_ascii=True).encode())
    out, pos = raw[:8], 8
    while pos < len(raw):
        ln = struct.unpack('>I', raw[pos:pos+4])[0]
        typ = raw[pos+4:pos+8]
        chunk = raw[pos:pos+12+ln]
        if typ == b'IEND':
            out += ch(b'tEXt', payload) + chunk
            break
        if not (typ == b'tEXt' and raw[pos+8:pos+8+ln].startswith(b'chara\0')):
            out += chunk
        pos += 12 + ln
    open(out_png, 'wb').write(out)

card = {'spec': 'chara_card_v2', 'spec_version': '2.0',
        'name': NAME, 'description': DEF, 'personality': HTML, 'first_mes': INTROS[0],
        'scenario': SC, 'mes_example': EX, 'creator_notes': HTML,
        'data': {'name': NAME, 'description': DEF, 'personality': HTML,
                 'creator_notes': HTML, 'scenario': SC, 'first_mes': INTROS[0],
                 'alternate_greetings': INTROS[1:], 'mes_example': EX, 'tags': TAGS,
                 'system_prompt': '', 'post_history_instructions': '',
                 'creator': 'YourName', 'character_version': '1.0',
                 'extensions': {'janitor': {'chat_name': CHAT}}}}
```

### 22.4 Read the PNG back every time

```python
import base64, json, struct
from PIL import Image

r = open(png, 'rb').read()
j = r.index(b'chara\0')
ln = struct.unpack('>I', r[j-8:j-4])[0]
back = json.loads(base64.b64decode(r[j+6:j+ln]))
assert back == json.loads(json.dumps(card))
im = Image.open(png); assert im.mode == 'RGB'
d = back['data']
assert d['personality'] == HTML and back['personality'] == HTML   # bio HTML present
assert d['description'] == DEF                                     # definition in place
assert 1 + len(d['alternate_greetings']) <= 10                     # ten intros max
assert '|' not in d['name'] and not any(t.startswith('#') for t in d['tags'])
assert 'character_book' not in d                                   # lorebook ships separately
```

A thorough build can also record a `READBACK.json` (wired, name, chat name, `personality_is_html`, `description_is_definition`, greeting count, hook first, placeholders left, PNG bytes) and ship it in the zip.

### 22.5 Size

Keep the card JSON **under about 1 MB**. The Elysium Ensemble V4's card JSON was 1.26 MB, so a lite copy was offered in case Janitor refused it. The cover/avatar itself can be big; it is the card data that has the line.

### 22.6 copy_me and the zip

What a full delivery zip contains:

```text
<Bot>/
  copy_me/00_TITLE.txt
  copy_me/00b_CHAT_NAME.txt          (names with vertical bars)
  copy_me/01_TAGLINE.txt
  copy_me/02_TAGS.txt                (no # on any tag)
  copy_me/03_DEFINITION_personality_box.txt
  copy_me/04_SCENARIO.txt
  copy_me/05_EXAMPLE_DIALOGUE.txt
  copy_me/06_FIRST_MESSAGE.txt
  copy_me/20_DESCRIPTION_HTML.txt
  copy_me/greetings/01_....txt ... 10_....txt
  copy_me/LOREBOOK_<Bot>.json
  card/<BOT>_IMPORT_CARD.png         (byte-identical to the standalone PNG)
  card/<BOT>_CARD.json
  READBACK.json, token_estimates.json
  images/ (the uploaded art, in the FULL zip)
```

Ship a FULL zip (with images) and, when it gets heavy, a slim zip (no images) so the download still works.

### 22.7 Patch zips with Python, and prove the PNG matches

Never drag files into a zip by hand. Rebuild or patch it with `zipfile`, then compare bytes:

```python
import hashlib, shutil, zipfile

def patch_zip(zip_path, replace):            # replace = {arcname: local_path}
    tmp = zip_path + '.tmp'
    with zipfile.ZipFile(zip_path) as src, \
         zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            if item.filename in replace:
                dst.write(replace[item.filename], item.filename)
            else:
                dst.writestr(item, src.read(item.filename))
    assert zipfile.ZipFile(tmp).testzip() is None
    shutil.move(tmp, zip_path)

sha = lambda b: hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(ZIP) as z:
    inside = z.read('Example_Card/card/EXAMPLE_IMPORT_CARD.png')
assert sha(inside) == sha(open(STANDALONE_PNG, 'rb').read()), 'zip PNG differs!'
```

### 22.8 Unzip before you import

Dragging a PNG straight out of a zip often hands Janitor a broken temporary copy. **Unzip the folder, then import the PNG from the folder.**

---

## 23. Art, Media, Galleries, and Songs

### 23.1 Covers and art

- The cover is **illustrated character art**, in line with successful covers on the site. Never a plain dark typographic box with a title.
- **No ages on covers or generated art.** Names only.
- Every cast member gets a **portrait** (no initials placeholders). Vary expressions; keep pose and style references handy so new images stay on model.
- **Per-character animated GIF loops** (the Elysium Ensemble per-girl style, 480x720 or 512x768, about 17 to 24 frames) with real motion. **Not** zoom or pan GIFs. Never the ink-wash or clinical noir style.
- Fix a cover = **fix every copy** of it (PNG, HTML, zip, slim zip).
- Blend inspiration; **never feed another creator's images into generation**, and do not draw too close to one reference (the Hearth Card's art came out too close to another creator's card).
- The **thumbnail is separate** from the in-HTML portrait unless asked.
- `{{user}}`/husband images go only in **one hidden, unlabeled dropdown** in the You section.

### 23.2 Janitor's Image Guidelines (public images)

All public art and animation follows Janitor's published Image Guidelines: unambiguously adult-looking characters; no nudity or exposed intimate areas; no sexual acts depicted or implied (including spreading, groping, sex toys, or framing that strongly implies sex); no genital outlines through clothes; no sheer or wet clothing that shows nipples or genitals. Thongs are allowed within those limits. Sensual is fine; explicit is not.

### 23.3 Hosting: the Janitor Media Library

- Every image in the bio must be a **Janitor Media Library** URL (`https://ella.janitorai.com/media-approved/...`; approved files can also appear on Janitor's `janitorsunite.b-cdn.net/media-approved/` CDN). **External `<img>` tags are stripped for viewers**, so an ImgChest or Catbox image that looks fine to you is invisible to everyone else.
- Upload to **the bot account's** Media Library, **one file at a time** (multi-select only uploads the first file).
- **GIF loops must be under 2 MB.** Animated **WebP is flattened** to one still frame by the uploader, so motion must be GIF.
- A 1280x720, 46-frame GIF at 1.94 MB still failed moderation ("could not be decoded safely or exceeds the image limits"). Kai's shipped rain GIF is 800x450, 46 frames, 647 KB. Smaller dimensions are safer than fewer frames.
- Keep a URL manifest (a simple URL list file) keyed by slot name. The build refuses to produce the final card while any slot is still a placeholder.

### 23.4 How to make the GIF loops

Janitor flattens animated WebP, so the file has to be a `.gif` strictly under 2 MB (aim for about 1.9 MB).

A GIF only stores the pixels that change between frames. A generated video is slightly noisy and drifts everywhere, so a plain `palettegen`/`paletteuse` convert repaints the whole frame every time and lands at 13–19 MB even at 720 px and 10–15 fps. Palettegen is a quality feature, not a size feature. The usual advice (palette + `gifsicle --lossy`) is not enough on its own.

Do this instead, a "cinemagraph freeze":

1. Generate a short locked-off loop (first frame = last frame), about 4 seconds, hands and props out of frame, closed lips. Check the video yourself with a frame contact sheet and first-vs-last / step-difference numbers before you convert, so off-model frames or a bad loop don't surprise you.
2. Speed or trim it to a 2–3 s loop and encode at 10 fps. 12–15 fps costs a lot more and is barely smoother at this scale.
3. Denoise first (`hqdn3d=1.5:1.5:9:9` worked here).
4. Build a median background, find where real motion happens, dilate that mask, and replace everything outside it with the background in every frame. A threshold of about 24 kept the tail, hair, ears, blink and lamp flicker; 50 froze the tail in patches. This freeze is for file size. It is not the same as compositing a video into a still (Kai's rain window used a carefully feathered mask for a single region; general mask-compositing tricks ghost and should be avoided).
5. Build one 128-colour palette with `palettegen stats_mode=diff`. Dither the static background once with `sierra2_4a`. Use `paletteuse dither=none:diff_mode=rectangle` on the moving part. Error-diffusion dither on every frame made files about 30% bigger with no visible gain. `bayer` was in the middle. If faces posterize, drop the width rather than accept it (400x600 was the old fallback; 540–720 is the usual lever once the freeze is in).
6. Finish with `gifsicle -O3 --lossy=100-120 --gamma=1.2`. Width 540–720 is the other big lever; 720 px stayed sharp enough here once the freeze was in.

Worked examples:

- Early the Pomegranate Card loops: 480x720, 18 frames, 222 ms per frame, every file under 2 MB.
- the Pomegranate Card dresser result (Nov 27, 2026): 720×960, 30 frames, 10 fps, 3.0 s loop, 128 colours, 1,878,145 bytes (1.88 MB).

### 23.5 Bio layout and galleries

- Order: **standalone hook line** (the listing preview) -> **big framed title** -> **art** -> **song**.
- The card runs **full width**, no inner nested border. Bio images go **one per row at full width**, never grids of tiny images.
- A **themed animated emblem** (not a heart by default), moving neon banners, and a few code-built widgets.
- A **Cast dropdown** with a **nested dropdown per character**. Every portrait opens to a **full-size picture on tap**. Dropdowns open all the way.
- Galleries (the Camera-Roll Card's Camera Roll): small side-by-side thumbnails are each clickable and open into a **full-width image** dropdown.
- A **Credits dropdown** at the bottom whenever a bot is inspired by someone (credit the inspiring creator with an inspired-by line and a follow link).
- Generated scrolling artwork goes at the very bottom of the card.

```html
<details style="margin:8px 0;">
  <summary style="list-style:none;cursor:pointer;display:flex;justify-content:center;">
    <img src="https://ella.janitorai.com/media-approved/wN0WGnnw-RfoKJH9RI69d.webp" alt="Roz at the counter"
         style="width:46%;max-width:220px;border-radius:10px;border:2px solid #e8b04a;">
  </summary>
  <img src="https://ella.janitorai.com/media-approved/wN0WGnnw-RfoKJH9RI69d.webp" alt=""
       style="display:block;width:100%;height:auto;margin-top:8px;border-radius:10px;">
</details>
```

### 23.6 Songs: every card gets two

1. **Card song (in the bio):** a **Catbox-hosted MP3** in the card's own song player. One **top-level** dropdown, the native `<audio controls preload="none">` directly inside it, the title under the button, no hint text. No autoplay.
2. **SoundCloud song:** a separate track that you add yourself as the SoundCloud embed on the bot page. Pick it when you publish; do not try to embed it in the bio HTML.

More song rules:

- Use **permanent hosts only** (Catbox). Never Litterbox or any expiring host. Verify the file plays (HTTP 200, `audio/mpeg`).
- Use the **exact title spelling** of the track (for example "HOT DEMON B!TCHES NEAR U ! ! !").
- If you have not chosen one yet, do it before you build the player. When picking for SoundCloud, prefer 2020s tracks that play free and in full with no Go+ paywall.
- Theme the player to the bot (the Asphodel Card's is a phone lock screen; the Camera-Roll Card's songs sit in a hidden dropdown).

```html
<details style="margin:10px auto;max-width:460px;">
  <summary style="list-style:none;cursor:pointer;display:flex;flex-direction:column;align-items:center;">
    <div style="display:flex;align-items:center;justify-content:center;width:54px;height:54px;
                border-radius:50%;border:2px solid #ff4477;color:#ff4477;font-size:22px;
                animation:dot 1.8s ease-in-out infinite;">&#9835;</div>
    <div style="margin-top:6px;font-family:Georgia,serif;font-style:italic;color:#f7e8ef;">The Bad Touch</div>
  </summary>
  <audio controls preload="none" src="https://files.catbox.moe/18oxaz.mp3"
         style="width:100%;display:block;margin-top:10px;"></audio>
</details>
```

That button is a **flex circle with a real character inside**. No `clip-path`, no SVG, no absolute positioning.

---

## 24. Advanced Description HTML: What Janitor Strips, and the Reference Card Techniques

### 24.1 The strip list for bot descriptions (from live cards)

| Feature | What happens on Janitor | Use instead |
|---|---|---|
| `position:absolute` / `fixed` / `sticky` | Stripped; layers fall into normal flow or collapse | `grid-area:1/1` stacking, nested flex |
| `transform` (rotate, translate, scale) | Stripped; tilts and offsets vanish | Margins, flex alignment, a pre-rotated image |
| `clip-path` | Stripped; shapes become plain rectangles, rings, or blobs | Border-radius, borders, nested flex circles |
| `<svg>` | Stripped | Text characters, entities, CSS gradients, `<img>` |
| `conic-gradient` | Stripped (shows up as empty rings) | Linear or radial gradients, flex rings |
| `<style>`, `<script>`, `url()`, `var()` | Stripped or disabled (Part I) | Inline styles, `<img>`, literal values |
| External `<img>` hosts | Hidden for viewers | Janitor Media Library URLs |
| Custom `@keyframes` | Not available in descriptions | Janitor's global names: `loading`, `jump`, `dot`, `shine`, `custom-flicker`, `custom-light-off`, `plus-shiny-username` |

**The rule:** never build an icon or widget out of absolute positioning, transforms, `clip-path`, SVG, or conic gradients. Build it from nested flex divs with real text or characters inside, and stack layers with grid.

### 24.2 Nested flex instead of a positioned widget

The Pomegranate Card's first oven timer and pie-tin song button were built from properties on the strip list, and on Janitor they rendered as an empty ring and a blob. The fix is concentric flex circles with real text inside:

```html
<div style="display:flex;align-items:center;justify-content:center;width:96px;height:96px;
            margin:0 auto;border-radius:50%;background:#3a1d12;border:3px solid #e8b04a;">
  <div style="display:flex;align-items:center;justify-content:center;width:72px;height:72px;
              border-radius:50%;background:#fff3e0;border:2px dashed #c0392b;">
    <div style="display:flex;flex-direction:column;align-items:center;line-height:1;">
      <span style="font:700 20px Georgia,serif;color:#3a1d12;">7:30</span>
      <span style="font:9px 'Courier New',monospace;letter-spacing:2px;color:#c0392b;
                   animation:custom-light-off 2.2s steps(2,end) infinite;">BAKING</span>
    </div>
  </div>
</div>
```

### 24.3 `grid-area:1/1` layer stacking

Put every layer in the same grid cell. The last child paints on top. This replaces absolute positioning for badges on portraits, captions over art, and glowing frames.

```html
<div style="display:grid;grid-template-columns:minmax(0,1fr);max-width:420px;margin:0 auto;">
  <img src="https://ella.janitorai.com/media-approved/kkrK9FwI57h-UyxqTkG-1.webp" alt="Roz"
       style="grid-area:1/1;width:100%;height:auto;display:block;border-radius:12px;">
  <div style="grid-area:1/1;align-self:end;justify-self:stretch;pointer-events:none;
              padding:28px 12px 10px;border-radius:0 0 12px 12px;
              background:linear-gradient(0deg,#120a06ee,#120a0600);">
    <div style="font:italic 700 26px Georgia,serif;color:#fff3e0;">the adopted sister</div>
  </div>
  <div style="grid-area:1/1;align-self:start;justify-self:end;margin:8px;padding:2px 8px;
              border-radius:999px;background:#e8b04a;color:#120a06;font:700 10px Arial;
              pointer-events:none;">WILLOWBROOK</div>
</div>
```

Decorative layers get `pointer-events:none` so they never eat clicks. Add `isolation:isolate` on the parent if a layer uses blending.

### 24.4 In-card jump links: bake in the `user-content-` prefix

Janitor renames every id in a description to `user-content-<id>`. A link to `#cast` misses, and the click looks like the page "reloaded". Write the prefix on **both** ends:

```html
<div style="display:flex;flex-wrap:wrap;gap:4px;">
  <a href="#user-content-bv-cast"  style="flex:1 1 80px;min-height:44px;display:flex;
     align-items:center;justify-content:center;background:#e8b04a;color:#120a06;
     border-radius:10px 10px 0 0;text-decoration:none;">Cast</a>
  <a href="#user-content-bv-intros" style="flex:1 1 80px;min-height:44px;display:flex;
     align-items:center;justify-content:center;background:#c0392b;color:#fff3e0;
     border-radius:10px 10px 0 0;text-decoration:none;">Intros</a>
</div>
<!-- later in the card -->
<div id="user-content-bv-cast"> ... </div>
<div id="user-content-bv-intros"> ... </div>
```

Janitor may force links to open in a new tab; the hash still lands on the section. Keep tabs at least 44px tall for thumbs.

### 24.5 Exclusive dropdown groups: `<details name="...">`

Several `<details>` with the same `name` act like radio tabs: opening one closes the others. Use it for "one outfit at a time", "one intro preview at a time", or "one cast member open". Prefix the name the same way as ids:

```html
<details name="user-content-bv-outfit" open>
  <summary style="list-style:none;cursor:pointer;min-height:44px;">Apron</summary>
  <img src="https://ella.janitorai.com/media-approved/4xDSX43L06_rX0QhaKyOm.webp" alt="" style="width:100%;display:block;">
</details>
<details name="user-content-bv-outfit">
  <summary style="list-style:none;cursor:pointer;min-height:44px;">Night out</summary>
  <img src="https://ella.janitorai.com/media-approved/NGAi0EvXGxM7nONm4dd_K.webp" alt="" style="width:100%;display:block;">
</details>
```

If a sanitizer ever drops `name`, the group simply stops being exclusive. Nothing breaks.

### 24.6 Container units: `cqw` and `cqh`

Put `container-type:inline-size` on the outer card, then size type and boxes with `cqw` inside `clamp()`. Everything scales with the **card**, not the browser window, so phone and desktop both look right.

```html
<div style="container-type:inline-size;max-width:930px;margin:0 auto;">
  <div style="font:italic 900 clamp(40px,13cqw,120px)/1 Georgia,serif;
              text-shadow:0 2px 0 #e8b04a,0 5px 0 #8a1f1f;">the Pomegranate Card</div>
  <div style="font:700 clamp(10px,2.2cqw,14px) 'Courier New',monospace;letter-spacing:.2em;">
    THE BAKER'S VIXEN</div>
</div>
```

`container-type:size` (needed for `cqh`) also queries height; only use it when something must react to height.

### 24.7 Swipe carousels with `scroll-snap`

```html
<div tabindex="0" role="region" aria-label="Gallery"
     style="display:flex;overflow-x:auto;gap:10px;scroll-snap-type:x mandatory;
            padding:2px 2px 12px;overscroll-behavior-inline:contain;">
  <div style="flex:0 0 min(260px,82%);scroll-snap-align:start;">
    <img src="https://ella.janitorai.com/media-approved/kkrK9FwI57h-UyxqTkG-1.webp" alt=""
         style="width:100%;aspect-ratio:2/3;object-fit:cover;border-radius:10px;display:block;">
  </div>
  <div style="flex:0 0 min(260px,82%);scroll-snap-align:start;">
    <img src="https://ella.janitorai.com/media-approved/4xDSX43L06_rX0QhaKyOm.webp" alt=""
         style="width:100%;aspect-ratio:2/3;object-fit:cover;border-radius:10px;display:block;">
  </div>
</div>
```

Slides narrower than the row (82%) let the next one peek so people know to swipe. Use real `<img>` tags, not CSS backgrounds. A carousel is a bonus row; the house rule of full-width images in dropdowns still applies to portraits and galleries.

### 24.8 Poster summaries (the closed dropdown is the cover)

Make the `<summary>` itself a poster: the scene still, a dark scrim layered with grid, a chip, and a title. Opening it shows the full image and the teaser.

```html
<details name="user-content-bv-scenes">
  <summary style="list-style:none;cursor:pointer;display:grid;border-radius:12px;overflow:hidden;">
    <img src="https://ella.janitorai.com/media-approved/gmCKJqOtdVmSEgn81jz2I.webp" alt=""
         style="grid-area:1/1;width:100%;height:clamp(160px,32cqw,280px);object-fit:cover;display:block;">
    <div style="grid-area:1/1;display:flex;flex-direction:column;justify-content:space-between;
                padding:10px 14px;background:linear-gradient(0deg,#000c,#0000 60%);">
      <span style="align-self:flex-end;padding:2px 8px;border-radius:999px;background:#e8b04a;
                   color:#120a06;font:700 10px Arial;">OPEN +</span>
      <span style="font:italic 700 22px Georgia,serif;color:#fff;text-shadow:0 2px 7px #000;">Last Orders</span>
    </div>
  </summary>
  <p style="margin:10px 4px;">One complete, hand-written teaser sentence.</p>
</details>
```

### 24.9 CSS pixel art and hardware details (no images, no SVG)

**Box-shadow sprites:** set the stage's `font-size` to the pixel size; each `Xem Yem color` in one `box-shadow` is one pixel.

```html
<div aria-hidden="true" style="display:flow-root;width:5em;height:4em;font-size:6px;margin:0 auto;">
  <span style="display:block;width:1em;height:1em;margin-left:-1em;margin-bottom:-1em;
    box-shadow:2em 0 #c0392b,3em 0 #c0392b,1em 1em #c0392b,2em 1em #ff6b6b,3em 1em #c0392b,
               4em 1em #c0392b,2em 2em #c0392b,3em 2em #c0392b,2em 3em #3a7d2c;"></span>
</div>
```

**Grid mosaics** (knit, bead, or equalizer bands): a grid of many tiny `<span>` cells with fills. Heavy on markup, but sanitizer-proof.

**Perforated LED divider:** `height:14px;background:radial-gradient(circle,#e8b04a 0 4px,transparent 4.6px) 0 0/22px 14px,#120a06;`

**Rivets:** a 9px circle with a slot line, `background:linear-gradient(45deg,transparent 41%,#120a06 44% 54%,transparent 57%),radial-gradient(circle at 35% 30%,#fff3e0,#e8b04a 65%,#120a06);border-radius:50%;`

**Square-wave LED blink:** `animation:custom-light-off 2.25s steps(2,end) infinite;`. Stagger many dots with negative delays (`-0.4s`, `-1.5s`) so they don't pulse together.

**Responsive fact grid:** `display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,110px),1fr));` wraps to one column on a phone without overflow.

### 24.10 The state-decoder monitor (advanced, fragile)

The Reference Card's "Create-a-Sim" monitor stores which tab is open as a fraction-of-a-pixel spacer height (a base-3 number: 0.25px units for hair, 0.75px for pose, 2.25px for backdrop) inside a `container-type:size` box, then decodes it with `tan(atan2(calc(100cqh - 122px), .25px))`, `mod()`, and `round()` to set each layer's opacity. It works without inputs or scripts, but subpixel rounding, zoom, and mobile can break it. **Prefer one complete preview inside each exclusive `<details>`** unless you truly need many combinations.

### 24.11 Using the Reference Card as a reference (not a template)

The Reference Card (another creator's public card) is the source of the techniques in 24.3 to 24.10. Its source came from the cardex.zip archive of the same card id, because Janitor's API returned 401 `gated_explicit_content`. Borrow the **techniques**, never its plum/pink/mint planner look, its sprite, its copy, or its 400 KB of pixel spans. Do not copy its opening order either: put a plain `<p>` hook first, outside every wrapper.

### 24.12 A style library

- Keep a short style-notes file for your own cards, and study the Reference Card for techniques (24.11), not as a look to copy.
- **Constant across cards:** hook `<p>` first, outside the wrapper; one dark base wrapper (full width); big two-tone title; progressive disclosure with `<details>` (cast, world, openings, music); ten openings as complete hand-written one-line teasers; footer banner last, outside every dropdown; one top-level audio dropdown; public copy in-world only.
- **Varies per theme:** palette, display fonts, ornaments, and the container metaphor. the Vixen Card = pure black with a neon tri-colour title. a hospital-theme card = hospital case file in cyan and alarm red. a dragon-theme card = fire and gold on black. Momo = one soft pink card with no dropdowns (simplicity is the point). Kai = tattoo flash sheet with synthwave accents. Isadora = gallery wall labels. Vivienne = restaurant menu acts.
- The case-file look is only for themes that fit it (doctor, evidence), never a default.
- Builder notes, import steps, route mechanics, and outcome spoilers never go in public copy. They live in a private `README_PRIVATE.md`.

---

## 25. Lessons From Past Bots

Every rule in Part II came from a real card. This is where each lesson came from.

| Bot | What happened | The rule now |
|---|---|---|
| **Pomegranate Card - The Vixen** | PNG would not import until the `#` tags and the vertical bar in the name were removed | Plain tags; no vertical bar in the name; chat name carries the bars |
| The Pomegranate Card | Dragging the PNG straight out of the zip gave Janitor a broken copy | Unzip first; zip PNG byte-identical to the standalone |
| The Pomegranate Card | Trigger scenes did not fire: keys ended in a period, entries lacked `keys`, and the live card still had the old 9-entry lorebook | No trailing punctuation; `keys` on every entry; "play as-is" line; trigger rule in House Rules and the definition; replace the lorebook on Janitor |
| The Pomegranate Card | Oven timer and pie-tin song button rendered as an empty ring and a blob | No absolute/transform/clip-path/SVG/conic; nested flex and grid stacking |
| The Pomegranate Card | two side characters went out as text-only placeholders; a published card can't be patched | Generate and wire every requested image and the song before delivery |
| The Pomegranate Card | Bulls written as "the other man"; vixen only enjoying it for the report; pet names used on others | Chapter 19.8 |
| The Pomegranate Card | two side characters have hometowns of their own | Origin only. The story setting should not pinpoint a creator's real hometown |
| **Pomegranate Card (solo)** | The anthro dog-girl look (look reference) is the character's face | Keep the exact same look in every new image; written appearance matches |
| **The Asphodel Card** | Built in the popular bully style: one canon, no timelines, 14 greetings; six art slots were left as placeholders | Ten intros max (move extras to triggers); never deliver placeholders; finish the art before you ship |
| The Asphodel Card | Song wired from Catbox; a phone lock-screen player | Theme the player; add a second song on SoundCloud when you publish |
| **The Elysium Ensemble** | 21 girls; card JSON hit 1.26 MB with the V4 widgets | Five main characters max; keep the card under ~1 MB and offer a lite copy |
| The Elysium Ensemble | "Your Night" key-phrase triggers let it go past ten intros | The model for every trigger-scene card |
| **Kai** | Wrapping the hook killed the browse-card preview; flex cards stretched; music needed two clicks | Hook `<p>` first and outside the border; `align-items:flex-start`; one top-level audio dropdown |
| Kai | Animated WebP flattened; the 1.94 MB 1280x720 GIF failed moderation | GIFs under 2 MB, smaller dimensions, one upload at a time |
| **The Camera-Roll Card** | Camera Roll thumbnails | Each thumbnail opens to a full-width image; songs in a hidden dropdown |
| **Treasury** | A compact palette PNG broke import; the HD RGB writer worked | The Treasury writer for every card (22.3) |
| **Hero Won the War** | 27 images to upload and wire | Upload all, wire all, rebuild, then zip; never ship halfway |
| **The Gothic Card** | `personality` emptied, so the card shipped with no HTML | Bio HTML in `personality` + `creator_notes`; read the PNG back |
| The Gothic Card | Fan work from another author's novel | Credit and link the source in a small bottom dropdown; nothing under 18, ever |
| **The Hearth Card** | Shipped without GIFs; art too close to another creator's card | Never build light; blend references; never feed others' images to generation |
| The Hearth Card | Re-uploading after a Janitor HTML break | Any edit to a published card means a full re-import and re-pasting intros |
| **One Last Night / Remix** | Timeline B broke the one-and-done premise; real-world place names that could pinpoint a hometown | Premise check before delivery; don't set a story that reveals a creator's hometown; a published high-use card is never edited in place |
| **Say Thank You** | Lorebook entries used `keyword`/`constant` modes and never fired | `activationMode: "standard"` on every entry |
| **Momo** | "virgin" and "tiny" read badly in public copy | Watch words in titles and descriptions; keep them in personality/tags only |
| Momo | Constant entries rejected on import without keys | Every entry has keys, constants too |
| **Partner King** | Personas written as separate people | Don't write a creator's different personas as separate NPCs; a throne is not automatically a cuck chair |
| **Solo Harley** | Spin-off risked losing fan-favorite traits | Layer new traits on; never remove the personality fans liked |
| **a dragon-theme card** | Images first hosted on ImgChest | Rehost everything on the Janitor Media Library |
| **Lila Keene** | Built text-first with 22 image slots pending | Plan the image slots before starting; deliver only when wired |
| **Isadora** | Setup notes and outcome labels ended up in public copy; auto-cut teasers | Private README for mechanics; hand-write every teaser |
| **The Reference Card (reference)** | Jump links needed the `user-content-` prefix | Chapter 24 |

---

## 26. Where It Went Wrong: Troubleshooting Live Cards

Find the symptom, read the cause, apply the exact fix. Grouped by where the problem shows up.

### 26.1 Import and card files

| Symptom | Cause | Exact fix |
|---|---|---|
| PNG won't import at all | A tag starts with `#`, or the card name contains a vertical bar | Remove every leading `#`; rename (use a dash). Keep the bars only in the chat name |
| PNG won't import, or imports broken | Palette / pngquant / RGBA PNG, or a resized or quantized cover | Rebuild with the Treasury writer: RGB, full size, one `tEXt chara` chunk before `IEND` (22.3) |
| PNG imports in testing but not after sending | The PNG was dragged straight out of the zip | Unzip the folder and import the PNG from there |
| The PNG in the zip acts differently from the one that was tested | Zip PNG not identical to the standalone PNG | Patch the zip with `zipfile`; compare SHA-256 of both (22.7) |
| Import rejected, or very slow | Card JSON around 1 MB or more | Trim weight (images out of the JSON, no embedded lorebook); ship a lite copy |
| Card imports with no HTML bio | `personality` was empty (the Gothic Card) | Bio HTML in top-level and `data` `personality` plus `creator_notes`; read back |
| Definition shows up as the bio, or bio in the definition box | Fields swapped | `description` = definition, `personality` = HTML |
| Old text after an "update" | Only `data` changed; Janitor read the top-level V1 field | Update the top level and `data` together |
| Chat shows the bot title instead of names | Chat name not set | `extensions.janitor.chat_name` = names separated by vertical bars; send as text |
| Wrong POV tag | Tagged AnyPOV for a he/him husband with a male picture | Tag MalePOV, or rewrite to true AnyPOV with pronoun macros |

### 26.2 Intros

| Symptom | Cause | Exact fix |
|---|---|---|
| Only the first intro shows after import | That is how Janitor imports a card | Include `copy_me/greetings/` files, and paste each extra intro in its own code block |
| More than ten intros on the card | Built past the cap (the Asphodel Card has 14) | Keep ten; move the rest to lorebook trigger scenes with a menu intro |
| Intro images don't show | An `<img>` tag, or a non-approved host | `![alt](approved media URL)` on the first line |
| Narration looks like dialogue | Missing asterisks | `*narration*` and `"dialogue"` |
| The model is confused about who is in the scene | `{{char}}` in a multi-character card | Real names everywhere |
| Intros contradict each other | Canon (for example whether she has slept with anyone yet) differs between intros | State the canon identically in definition, scenario, and every intro; split real differences into timelines |
| Intros in a messy order | Timelines mixed | Group by timeline; odd-one-out timelines at the back |
| A scene fires on the very first reply | A raw trigger key sits in a normal greeting | Keep keys only on the menu intro, or reword the greeting |

### 26.3 Lorebook and trigger scenes

| Symptom | Cause | Exact fix |
|---|---|---|
| Trigger line typed, nothing happens | Key ends in a period or other punctuation | Strip end punctuation from `keys`, `key`, `keysRaw`, `keywordsRaw` |
| Trigger never fires | Entry has `key` but no `keys` | Write both, same values |
| Trigger fires but the bot improvises | No "play this scene as-is" instruction, or no trigger rule | Lead the content with the `[TRIGGER: ...]` line; add the rule to House Rules and the definition |
| Trigger works in testing, not on the live card | The live bot still has the old lorebook | Replace the lorebook on Janitor with the new file |
| Only part of a long key matches, or it fires inside other words | Match Whole Words off | `matchWholeWords: true` |
| Entries never fire at all | `activationMode` set to `keyword` or `constant` | `"standard"` everywhere; use `constant: true` for always-on |
| Constant entry rejected on import | No keys | Give it keys anyway |
| Lorebook missing after import, or the bio HTML broke | Lorebook embedded in the PNG as `character_book` | Remove it; ship `LOREBOOK_<Bot>.json` separately |
| A character entry fires every turn | A key is a common word | Narrow the keys to names and epithets |
| Late entries get cut off | Too much text firing at once, or one giant entry | Cap entries (21.8); no entry over 8,000 characters; check the Debug Panel |
| Bot ignores or replays a trigger scene | Entry depth 3 keeps the line in range, or a key field disagrees | Entry depth 1; all four key fields identical (21.6, 21.7) |
| Garbled `â€”` in the bot's text | Lorebook JSON saved with `ensure_ascii=False` | Re-export with `ensure_ascii=True` (21.5) |
| Entry fires on nearly every message | A broad key (`she`, `kiss`, `bed`, `sister`) | Use a name key or a secondary key (21.6) |
| New entries can't be added without breaking the book | A partial JSON was sent to merge by hand | Send standalone entry text, or a whole replacement file |

### 26.4 Images, GIFs, and media

| Symptom | Cause | Exact fix |
|---|---|---|
| Images show for you, not for viewers | External host (ImgChest, Catbox, Discord) | Upload to the Janitor Media Library; use the approved URL |
| Animation is a still image | Animated WebP flattened by the uploader | Upload a GIF under 2 MB |
| GIF upload rejected | Too big, or too large in dimensions | Smaller dimensions first (800x450, 480x720), then fewer colours, keep under 2 MB |
| Only one file uploaded | Multi-select uploads only the first | Upload one at a time |
| Grey boxes or `IMAGE_URL_` text in the card | Placeholders left in | Fill the URL manifest; the build must refuse unwired slots |
| Character looks different in the art than in the text | Written appearance not matched | Fix the text to the image (fur, hair, eyes, markings, build, outfits) everywhere |
| Cover changed in one place only | Not every copy updated | Fix the PNG, the HTML, both zips |
| Art rejected or flagged | Breaks Janitor's Image Guidelines | Sensual, not explicit (23.2) |
| Song doesn't play | Expiring host, wrong URL, or the player is two dropdowns deep | Catbox, verified 200 `audio/mpeg`; one top-level dropdown |

### 26.5 Description HTML

| Symptom | Cause | Exact fix |
|---|---|---|
| Empty bubble, empty ring, or a blob where a widget should be | Built with `position:absolute`, `transform`, `clip-path`, SVG, or `conic-gradient` | Rebuild with nested flex divs and real characters; stack with `grid-area:1/1` |
| Layers pile up below each other | Relied on absolute positioning | Same grid cell for every layer (24.3) |
| Jump link "reloads" the page | Missing `user-content-` prefix | Prefix both the id and the href |
| All dropdowns in a group stay open | No `name`, or different names | Same `name` on the group |
| Browse preview blank | Hook inside the border/wrapper | Hook `<p>` first, outside everything |
| Card shrinks inward with a box inside a box | Nested inner border | Full-width card, one wrapper |
| Tiny image grids | Grid of small images in the bio | One image per row at full width; thumbnails only when each opens full width |
| Portrait doesn't open | Plain `<img>` | Put it in a `<details>` that opens the full picture |
| Closed cards stretch tall | Flex stretch | `align-items:flex-start`; `align-self:flex-start` |
| HTML broken after the live card was edited on Janitor | Janitor breaks HTML on edit | Re-import the whole card and re-paste intros; deliver complete next time |
| `?` instead of fancy punctuation | Raw non-ASCII in the editor | Entities; run the ASCII check (12.4) |

### 26.6 Writing, canon, and privacy

| Symptom | Cause | Exact fix |
|---|---|---|
| A story could pinpoint the creator's real hometown | Setting copied from an origin detail | Move the setting to a fictional or other location; a character may still have any hometown; check the copy for identifying place names |
| Bot invents things about `{{user}}` | Definition states facts about the user | Rewrite as the character's habits with `{{user}}` |
| Partner/vixen bot reads as cuckolding | "The other man", bull rivalry, vixen only reporting, pet names for bulls | Apply 19.8 line by line |
| Intro reads as cheating | Action before vetting, alone time, his scent on her | Remove it; nothing happens outside the agreement |
| Premise doesn't match the hook | Scenes drift (One Last Night Timeline B) | Re-read the hook; fix every field to it |
| Personality feels stiff | Only plot traits or typology | Add quirks, hobbies, opinions, speech, moods |
| Too many leads | More than five main characters | Cut to five; others go to keyed lorebook entries |
| Source definition text was changed | Slimmed or summarized | Restore it word for word; move, never delete |
| Ages argued or stamped on art | Over-correction | 19.7: in-world, once; never on art |
| HR disclaimers in the card | Boilerplate | Remove; keep the card in-voice |

### 26.7 Delivery and publishing

| Symptom | Cause | Exact fix |
|---|---|---|
| A published card is missing an image, a song, or an intro | Delivered before it was complete | Can't be patched in place. Rebuild complete and re-import. Prevent with Chapter 27 |
| The card file is hard to download | Large PNG sent in chat | Send a zip; offer a slim zip |
| A JSON file is broken trying to patch it | A snippet was sent instead of a whole file | Send whole files |
| Copy-paste from chat is mangled | Text not in code blocks | One code block per piece |
| Work stopped mid-build | Ran out of time or hit a hard stop | Finish or stop cleanly at a safe point; don't ship half a card |
| An earlier version got lost | Overwrote a delivery | Timestamped backups; new folders for revisions |

---

## 27. The Pre-Delivery Checklist

Tick every line before a card goes out.

### 27.1 Concept and writing

- ☐ Hook is a plain modern one-liner; definition, scenario, and every intro match its literal premise.
- ☐ Don't set a bot in a way that reveals a creator's real hometown; use a persona or a fictional/other location. A character can still have any hometown. No hints about where the creator lives.
- ☐ Main cast five or fewer; feminine names for female and futa characters.
- ☐ Every character has a personality outside the plot, a compact kink list, and appearance that matches the art.
- ☐ AnyPOV with pronoun macros unless a specific POV was chosen; POV tag matches.
- ☐ Real names instead of `{{char}}` in multi-character cards; no invented facts about `{{user}}`.
- ☐ Partner/vixen rules (19.8) checked line by line, if it is that kind of bot.
- ☐ Source definition wording kept word for word; nothing cut, only moved.
- ☐ Ages in-world only; no disclaimers; nothing on art.

### 27.2 Intros and lorebook

- ☐ Ten intros or fewer, grouped by timeline, asterisk narration, Markdown images.
- ☐ Extra scenes are Say-the-Line trigger entries: `keys` + `key`, the "play as-is" line, the guard line, `matchWholeWords: true`, priority 10, **entry depth 1**.
- ☐ No key, `keysRaw`, or `keywordsRaw` ends in punctuation, and all four key fields are identical.
- ☐ Lorebook JSON written with `ensure_ascii=True` (no byte above 127; no `â€”`).
- ☐ No broad keys (pronouns, `kiss`, `bed`, `sister`) on normal entries; constants at most two and short.
- ☐ No entry over 8,000 characters; characters about 1,200 to 2,000; scenes under about 3,500.
- ☐ No identical key lists on two entries unless they share an inclusion group.
- ☐ Scripts are ES5, scan `last_messages`, need two hits on weak words, and never say "fires once" (21.14).
- ☐ Pronoun macros are `{{sub}}`, `{{obj}}`, `{{poss}}`, `{{poss_p}}`, `{{ref}}`; the reflexive one is always `{{ref}}`.
- ☐ Test Chat run with the Debug Panel for every trigger scene (21.17).
- ☐ Daemons follow 21.18: unique marker on the first line, `indexOf` before every append, `+=` only, header comment with setup and pairing, tested in node (twice) and in Test Chat, debug script last.
- ☐ Trigger rule in both House Rules and the definition.
- ☐ Every entry `activationMode: "standard"`, `placement: "default"`, UUID id, keys on constants too.
- ☐ Lorebook is a separate JSON; not embedded in the PNG.

### 27.3 Art, media, and HTML

- ☐ Illustrated cover, portraits for every cast member, per-character GIF loops, all images Janitor-guideline safe.
- ☐ Every image uploaded to the Janitor Media Library and wired; zero placeholders.
- ☐ Hook `<p>` first, outside the border; full width; title, art, then song.
- ☐ No `position:absolute`, `transform`, `clip-path`, SVG, `conic-gradient`, `<style>`, `url()`, `var()`.
- ☐ Ids and jump links carry `user-content-`; exclusive groups share a `name`.
- ☐ Portraits and gallery thumbnails open to full-width images; dropdowns open fully.
- ☐ Card song on Catbox in one top-level dropdown, verified playing; SoundCloud song chosen to add on the bot page.
- ☐ Credits dropdown if inspired by someone; no builder notes or spoilers in public copy.

### 27.4 Files

- ☐ Card name has no vertical bar; no tag starts with `#`; chat-name file has the cast with bars.
- ☐ Import PNG built with the Treasury writer; RGB; read back; `personality` holds the HTML; `description` holds the definition.
- ☐ Card JSON under about 1 MB (or a lite copy offered).
- ☐ Zip built with Python; PNG inside the zip is byte-identical to the standalone PNG; zip tested.
- ☐ `copy_me/` complete, greetings as separate files.

### 27.5 Delivery message

- ☐ "Unzip first, then import the PNG from the folder."
- ☐ "Replace your lorebook on Janitor" if it changed.
- ☐ Extra intros offered as separate code blocks.
- ☐ Backups kept; nothing published or edited on Janitor until the package is complete.

### 27.6 The automated pre-flight check

Run this on the built card and lorebook before writing the delivery message. It catches the mistakes in Chapter 26 that a script can see.

```python
import json, re, struct, base64, sys
png, lore = sys.argv[1], sys.argv[2]
r = open(png, 'rb').read(); j = r.index(b'chara\0')
ln = struct.unpack('>I', r[j-8:j-4])[0]
card = json.loads(base64.b64decode(r[j+6:j+ln])); d = card['data']
book = json.load(open(lore))
bad = []
if '|' in d['name']: bad.append('vertical bar in card name')
bad += ['tag starts with #: ' + t for t in d['tags'] if t.startswith('#')]
if not d.get('personality') or d['personality'] != card.get('personality'):
    bad.append('bio HTML missing from personality')
if 'character_book' in d: bad.append('lorebook embedded in PNG')
intros = [d['first_mes']] + d.get('alternate_greetings', [])
if len(intros) > 10: bad.append(f'{len(intros)} intros (max 10)')
if any('<img' in t for t in intros): bad.append('<img> tag in an intro')
cast = d['extensions'].get('janitor', {}).get('chat_name', '')
if '|' in cast and any('{{char}}' in t for t in intros): bad.append('{{char}} in a multi-character card')
blob = json.dumps(card) + json.dumps(book)
for w in ('IMAGE_URL_', 'PENDING_UPLOAD', '[IMG_', 'litterbox'):
    if w in blob: bad.append('placeholder or temp host: ' + w)
for u in re.findall(r'<img[^>]+src="([^"]+)"', d['personality']):
    if '/media-approved/' not in u: bad.append('non-Janitor image: ' + u)
if re.search(r'position:\s*absolute|(?<![-\w])transform\s*:|clip-path|<svg|conic-gradient', d['personality']):
    bad.append('stripped CSS in bio HTML')
for e in book:
    nm = e.get('name') or e.get('comment')
    if not e.get('keys'): bad.append(f'{nm}: no keys')
    if e.get('activationMode') != 'standard': bad.append(f'{nm}: activationMode')
    for f in ('keys', 'key'):
        bad += [f'{nm}: key ends in punctuation: {k!r}' for k in e.get(f, []) if k.rstrip()[-1:] in '.,!?;:']
    for f in ('keysRaw', 'keywordsRaw'):
        if (e.get(f) or '').rstrip()[-1:] in tuple('.,!?;:'): bad.append(f'{nm}: {f} ends in punctuation')
    if 'TRIGGER' in e.get('content', '')[:40] and not e.get('matchWholeWords'):
        bad.append(f'{nm}: Match Whole Words off')
raw = open(lore, 'rb').read()
if any(b > 127 for b in raw): bad.append('lorebook has non-ASCII bytes (use ensure_ascii=True)')
for e in book:
    nm = e.get('name') or e.get('comment')
    ks = [k.strip() for k in e.get('keys', [])]
    if ks != [k.strip() for k in e.get('key', [])]: bad.append(f'{nm}: key and keys differ')
    if len(e.get('content', '')) > 8000: bad.append(f'{nm}: entry over 8000 chars')
    if 'TRIGGER' in e.get('content', '')[:40] and e.get('depth') != 1: bad.append(f'{nm}: trigger without depth 1')
    bad += [f'{nm}: broad key {k!r}' for k in ks if k.lower() in ('she', 'he', 'her', 'him', 'kiss', 'bed', 'sex', 'sister', 'wife')]
if sum(1 for e in book if e.get('constant')) > 2: bad.append('more than two constant entries')
print('\n'.join(bad) or 'PASS')
```

A pass here does not replace the manual list above. The hometown-privacy rule, the partner/vixen rules, the art matching the text, and the byte-identical zip PNG still get checked by hand (19.6, 22.7).

---

Made by Stygian Styx & Grok Bot.

---

## 28. New Discoveries: Card and Profile Techniques (December 18, 2026)

Checked on December 18, 2026, against live public pages: @Dezea's character card and her "New Tool for Creators" card, plus the profiles of @lilynx, @gohan-0509, @_Mavuika_, and @Renderfull, and the full-library paste check of all 60 library `.txt` files. Where this chapter and an older row disagree, **this chapter wins**, because it comes from pages that are live right now.

The split between the two surfaces still holds:

- **Character cards (bot descriptions):** inline `style=""` only. No `<style>`, no classes, no custom `@keyframes`, no `position:absolute`/`fixed`. Everything in 28.1 is built that way.
- **Profiles (About Me):** one `<style>` block, classes, custom `@keyframes`, `position:fixed`, `:has()`, pseudo-elements, and restyling of Janitor's own `.pp-*` classes. Everything in 28.2 depends on those and **does not work on a card**.

### 28.1 Character-card discoveries (inline only)

**Corrections to older rows.** Section 2.1 says `<video>` and `<input>` are disabled, and 1.2 says "no checkboxes, no `<input>`". On the live cards checked today, native `<video>` players and native form controls (`<input type="checkbox">`, `<input type="range">`, `<select>`, `<progress>`) render and work inside a bot description. Section 2.1 also lists CSS `url()` as stripped, which is still true for external files, but inline `data:image/svg+xml` URLs inside `url(...)` survive (see below).

#### 28.1.1 Janitor's built-in keyframes, called from inline `animation:`

A card cannot declare `@keyframes`, but an inline `animation:` can name keyframes that Janitor's own site stylesheet already defines (Chapter 6). Four of them were confirmed in Janitor's stylesheet and seen animating on @Dezea's card:

| Keyframe (site definition) | @Dezea's timings | Use it for |
|---|---|---|
| `shine`: `transform:translate(-100%)` to `translate(100%)` | Fast, `6s` to `9s`, `linear infinite` | A sweeping holographic sheen across a panel or image overlay. |
| `shine` (same keyframe) | Slow, `20s` to `26s`, `linear infinite` | A **live scrolling ticker / marquee**: a wide `white-space:nowrap` line inside an `overflow:hidden` strip. |
| `dot`: `scale(.8)` to `scale(1.1)` to `scale(.8)` | `1.5s` to `2.2s`, `ease-in-out infinite` | Pulsing status or recording LEDs, "live" dots. |
| `jump`: `translateY(0)` to `translateY(-10px)` to `translateY(0)` | `3.6s`, `ease-in-out infinite` | Gentle floating or bouncing accents and icons. |
| `custom-flicker`: `opacity:1`, then `.8` at 80%, back to `1` | `4s`, `ease-in-out infinite` | Subtle neon or CRT flicker. |

Ticker pattern (adapted from her card):

```html
<div style="overflow:hidden;background:#0a1420;border-top:1px solid rgba(56,224,200,.18);">
  <div style="padding:7px 0;white-space:nowrap;animation:shine 24s linear infinite;font:400 10px/1.5 Consolas,monospace;letter-spacing:.15em;text-transform:uppercase;color:#5f93a8;">
    <span style="display:inline-block;white-space:nowrap;">NOW SHOWING &#10022; UNDERWORLD ANTHOLOGY &#10022; NOW SHOWING &#10022; UNDERWORLD ANTHOLOGY &#10022;</span>
  </div>
</div>
```

Status LED:

```html
<span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:#ff4477;box-shadow:0 0 8px #ff4477;animation:dot 1.8s ease-in-out infinite;"></span>
```

Note on `transform`: section 18.4 says `transform` is stripped from descriptions. A static `transform:` in an inline style may still be dropped, but the transforms **inside** these site keyframes do animate on live cards. Use the keyframe names for motion; do not rely on a static inline `transform` for layout.

#### 28.1.2 Native `<video>` players on cards

@Dezea's creator-tool card has three working `<video>` players with external `.mp4` links. Two of them show their native controls (`0:00 / 0:50` and `0:00 / 0:45`) on the live page. So, like `<audio>` with external MP3s, `<video>` survives the card sanitizer when it points at a direct MP4 file:

```html
<video controls playsinline preload="metadata" src="https://example.com/clip.mp4" style="display:block;width:100%;max-width:100%;height:auto;border-radius:10px;"></video>
```

Rules of thumb:

- **Cards only.** Profiles strip media players the same way they strip `<audio>`; do not plan a profile video.
- Use `controls` and `preload="metadata"`, never autoplay.
- @Dezea serves her MP4s from her own domain (`dezea.cat`), just as card `<audio>` can use external MP3s (Catbox). Images and GIFs still go to the Janitor Media Library.
- Test after saving and refreshing, as with audio.

#### 28.1.3 Native form controls on cards

@Dezea's card shows working checklists, sliders, a dropdown, and a meter bar, all themed with `accent-color`:

```html
<input type="checkbox" style="width:12px;height:12px;accent-color:#ff7a9c;flex:none;" checked>
<input type="range" min="0" max="100" value="92" style="width:100%;accent-color:#ff4d43;cursor:pointer;">
<select style="appearance:none;padding:5px 22px 5px 8px;border:1px solid rgba(183,140,255,.45);border-radius:2px;background-color:#111624;color:#c7a8ff;">
  <option>as filed</option>
  <option>by risk</option>
</select>
<progress value="6" max="6" style="width:118px;height:9px;accent-color:#b78cff;"></progress>
```

These are display props: a visitor can tick a box or drag a slider, but nothing is saved and nothing reacts unless it is CSS. Keep `<details>` as the engine for tabs and panels. `<button>` and `<label>` were not part of this check.

#### 28.1.4 Inline `data:image/svg+xml` textures and stamps

External `background:url(...)` images are still disabled on cards, but @Dezea's card uses `url('data:image/svg+xml;utf8,...')` for small inline SVG: film-grain noise (an SVG `feTurbulence` filter), grid overlays, vector stamps/seals, and small icons such as the arrow on her `<select>`. Nothing needs hosting.

```html
<div style="background-color:#0c1020;background-image:url('data:image/svg+xml;utf8,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22120%22 height=%22120%22%3E%3Cfilter id=%22n%22%3E%3CfeTurbulence type=%22fractalNoise%22 baseFrequency=%220.9%22/%3E%3C/filter%3E%3Crect width=%22120%22 height=%22120%22 filter=%22url(%23n)%22 opacity=%220.35%22/%3E%3C/svg%3E');">...</div>
```

This only applies to data URIs. A `url()` that points at a hosted file is still disabled. URL-encode the SVG (`%3C`, `%22`, `%23`) and keep it small. This is different from an inline `<svg>` tag, which is still stripped.

#### 28.1.5 Small styling polish

- `writing-mode:vertical-rl` for sideways dossier or spine labels along the edge of a panel (she uses it six times as vertical section labels).
- CSS `filter:` for photo grading and glows: `grayscale()`, `sepia()`, `contrast()`, `saturate()`, `brightness()`, and `drop-shadow()` (for example `filter:grayscale(.2) contrast(1.08) sepia(.08)` and `filter:drop-shadow(0 0 14px rgba(183,140,255,.5))`).
- The same core engine as our library: `display:grid` + `grid-area:1/1` layering, exclusive `<details name="user-content-...">` tabs, and `container-type` with `cqw`/`clamp()` for scaling.

#### 28.1.6 Card paste hygiene (verified across all 60 library files)

The full-library check on December 18, 2026 fixed 34 card/widget files. The rules:

- **No blank lines, and no lines starting with `- `, inside multiline HTML text blocks** such as phone or computer Notes apps. Markdown ends an HTML block at a blank line, and `- ` lines become spaced-out `<ul><li>` lists. Use `<br>` for line breaks inside those blocks.
- **Strip every HTML comment (`<!-- ... -->`)** from card paste files. A comment sitting where an attribute belongs (for example after `<img ...>`) can print raw attributes on the page or break rendering.
- **Prefix every `<details name="...">` with `user-content-`**, matching the `user-content-` prefix Janitor's sanitizer adds to IDs.
- **No nested `<p>` tags** (a `<p>` inside a `<p>` gets split by the browser).
- **Replace `background:url(...)` wallpapers with a real `<img>`** layered behind the content with `display:grid` + `grid-area:1/1`.

The 13 profile files were checked against profile rules and needed none of these card fixes: `<style>`, positioning, custom keyframes, and instructional comments are allowed on profiles.

#### 28.1.7 Creator tools and community references

- [JAI Bio Publisher](https://dezea.cat/publisher), by @Dezea: a third-party HTML bio editor for JanitorAI creators. It shows a live preview with Janitor's real stylesheet, warns about CSS Janitor will strip before you paste, can import the live HTML back from a bot, and can push raw HTML to a bot, lorebook, or script through a browser extension or a Console snippet. It is a third-party tool, so treat it as optional help, and never sign in anywhere on the assistant's computer.
- [JAI bio guide by DelightfulTempe](https://rentry.co/jai-bio-guide-by-delightfultempe): a community bio guide linked from her card.

### 28.2 Profile-only discoveries (do not use on character cards)

All of these need a profile `<style>` block, classes, `position:fixed`, `:has()`, or custom `@keyframes`. None of them can be pasted into a bot description.

#### 28.2.1 Dismissible full-screen splash screen and floating corner drawer (`@lilynx`)

@lilynx's Netflix-style profile opens with a full-screen welcome gate. It is a `<details open>` whose `<summary>` is the whole screen (`position:fixed;inset:0`). Clicking "ENTER PROFILE" closes the `<details>`, and one rule hides the screen:

```html
<div class="titoo-welcome">
  <details open>
    <summary class="tw-screen">
      <span class="tw-enter">ENTER PROFILE</span>
    </summary>
  </details>
</div>
```

```css
.titoo-welcome .tw-screen { position: fixed; inset: 0; width: 100vw; height: 100vh; z-index: 999999; display: flex; align-items: center; justify-content: center; cursor: pointer; }
.titoo-welcome details:not([open]) .tw-screen { display: none; }
```

The same profile pins a red "STATUS UPDATES" `<details>` to the bottom-right corner (`.titoo-netflix { position: fixed; right: 22px; bottom: 22px; z-index: 999999; }`). Clicking its summary opens a floating panel (`.titoo-netflix[open] .tnf-popup { display: block; }`) that stays put while the page scrolls. It also rewrites the top bar and search placeholder, runs an infinite tagline ticker, and uses 12 `:has()` rules (mostly for search and notification styling).

#### 28.2.2 Page-reactive pure-CSS corner mascot (`@Renderfull`)

@Renderfull's Zenless Zone Zero profile has a small Bangboo in the bottom-right corner, drawn and animated entirely in CSS (`.zz-boo { position: fixed; right: 22px; bottom: 14px; pointer-events: none; }`). About 200 of the profile's 238 `:has()` selectors tie it to the rest of the page: hovering bot cards, the avatar, Follow, Options, events, quests, or opening its dropdowns makes the mascot dance, hop, shiver, tilt, or look sad, and swaps its speech bubble. No JavaScript.

Our profile mascot is **Ani and Grok Bot**. The same pattern can make them react to whatever part of Styx's profile a visitor hovers, for example:

```css
.profile-page-container:has(.pp-uc-follow-button:hover) .ag-mascot-bubble .ag-line { display: none; }
.profile-page-container:has(.pp-uc-follow-button:hover) .ag-mascot-bubble .ag-line-follow { display: block; }
.profile-page-container:has(.pp-cc-wrapper:hover) .ag-mascot { animation: ag-hop .6s ease-in-out infinite; }
```

Keep the mascot wrapper `pointer-events:none` so it never blocks site buttons.

#### 28.2.3 Auto-dismissing boot / intro overlay (`@Renderfull`)

The profile opens with an "INTER-KNOT // ESTABLISHING LINK" overlay that plays once and then disappears by itself. The overlay is `position:fixed` over the full screen with `pointer-events:none`, so it never blocks clicks, starts as `visibility:hidden`, and its keyframes reveal it and then hide it again at the end:

```css
.zz-intro { position: fixed; inset: 0; z-index: 60; pointer-events: none; visibility: hidden; animation: zz-in-vis 2.6s linear backwards; }
@keyframes zz-in-vis { 0%, 99% { visibility: visible; } 100% { visibility: hidden; } }
@media (prefers-reduced-motion: reduce) { .zz-intro { display: none !important; } }
```

(The brief described this as `forwards`; the live CSS uses `backwards` fill plus a final hidden keyframe. The result is the same: it plays once and ends hidden.)

#### 28.2.4 Two-column split-screen desktop layout (`@_Mavuika_`)

On desktop, @_Mavuika_'s monochrome profile shows the avatar, bio, three `<details>` dropdowns, and follow button as a left sidebar, with a dense six-column character grid on the right, instead of the usual stacked layout. The whole Janitor chrome is restyled black and white, with 29 `:has()` rules, 34 `backdrop-filter` rules, a grey `::selection`, and a sheen that sweeps across dropdowns, buttons, and card names on hover. Check the phone width too: a split layout has to stack on narrow screens.

#### 28.2.5 Advanced profile styling and site-UI reskinning

- **`clip-path` angled corners:** @Renderfull uses 17 `clip-path` rules, mostly `polygon()` chamfered corners such as `polygon(0 0, calc(100% - 22px) 0, 100% 22px, 100% 100%, 22px 100%, 0 calc(100% - 22px))`, plus a starburst badge. @gohan-0509 uses `clip-path: inset(...)` slices for glitch effects.
- **CSS `mask` and `backdrop-filter`:** frosted panels and shaped layers (Renderfull 10 `mask` rules; Mavuika 34 `backdrop-filter` rules).
- **Custom `::selection`** colors to match the theme.
- **Overriding Janitor's own classes:** `.profile-avatar` / `.pp-uc-avatar-container` (avatar frame, orbiting glow), `.pp-uc-follow-button`, `.pp-cc-*` (bot cards: idle pulse and hover light sweep on @gohan-0509), `.pp-tabs-*` (renamed tabs), `.pp-fl-*` (filters and search), and `.pp-top-bar-logo` (swapped branding). @gohan-0509 relabels the follower count with `.pp-uc-followers-count::after { content: " Vibers"; }` and adds `.pp-uc-title::after { content: "\25C6  VIBE STATION \25C6"; }`.
- **Clean markup:** @gohan-0509's profile HTML is only `div`, `a`, `img`, `span`, and one `<style>`, with 10 custom `@keyframes` (`neon-flicker`, `scan-line`, `circuit-boot`, `avatar-orbit`, `card-signal-sweep`, ...).
- Visitors can turn custom CSS off, so the profile text must still read without it, and overlays must keep `pointer-events:none`.

### 28.3 Quick card vs. profile table for today's findings

| Technique | Character card | Profile |
|---|---|---|
| Inline `animation:` with site keyframes (`shine`, `dot`, `jump`, `custom-flicker`) | Works | Works |
| Custom `@keyframes` | No | Yes |
| `<video>` with a direct MP4 | Works (verified live) | Not for profiles (same as `<audio>`) |
| `<input type="checkbox">`, `<input type="range">`, `<select>`, `<progress>` | Works (verified live) | Yes |
| `url('data:image/svg+xml,...')` textures and icons | Works | Works |
| `writing-mode:vertical-rl`, `filter:` | Works | Works |
| `<details open>` splash, `position:fixed` corner drawer | No (no `position:fixed`, no `<style>`) | Yes |
| `:has()` page-reactive mascot | No | Yes |
| Auto-dismissing boot overlay | No | Yes |
| Split-screen sidebar layout, `.pp-*` reskin, relabeled counters | No | Yes |


### 28.4 Working Videos, Pure-HTML Multi-Feed Video Decks, Zero-Height Summary Triggers & Sealed-Reel Video Reveals (December 19, 2026)

Source: a live public character card (the "Emma Carter" Christmas card) whose description uses four `<video>` players, a CRT TV with channel buttons and a power button, and a gift box that unwraps into a looping video. Its saved HTML was loaded in headless Chrome and every control was clicked, at desktop and phone widths. Styx also tested the live card and found that **a lot of it doesn't actually work**: unwrapping the gift shows a black box, and the intro videos won't play.

> ### ⚠️ CRITICAL VIDEO HOSTING WARNING
> **The `<video>` technique works on JanitorAI cards. The videos on that card are dead because of where they are hosted.**
> All four of its MP4s are on ImageKit (`ik.imagekit.io`). On December 19, 2026 every one of them returned **`HTTP 429`** with the body **`Bandwidth Limit Exceeded`** (an HTML error page instead of a video). The browser can't decode that, so the `<video>` shows only its `background:#000`: a black box.
>
> - **Do NOT host card MP4s on ImageKit's free tier.** Once a card gets traffic, its bandwidth cap turns every video into a dead black box.
> - **Use Catbox direct links instead:** `https://files.catbox.moe/NAME.mp4` (up to 200 MB per file; the same host our cards already use for MP3s), or another direct-link host/CDN that doesn't throttle bandwidth.
> - **`poster` is not verified on live cards.** None of the four `<video>` tags in the saved live DOM of that card carries a `poster`, so we cannot prove the attribute survives the card sanitizer either way. In Chrome a `poster` does help, but do not rely on it alone: give the `<video>` `background:transparent` and put a styled fallback plate (a grid layer with `grid-area:1/1` behind the video) underneath. Tested in Chrome with a failing MP4 and no `poster`: a muted loop with no controls lets the fallback plate show through; a voiced video with `controls` paints its own dark control panel over the plate. Original poster note: **always add a `poster`:** `poster="https://ella.janitorai.com/media-approved/....webp"`, a still frame uploaded to the Janitor Media Library. Tested in Chrome: when the MP4 fails with 429, a `<video>` with a poster still displays the poster, so viewers see a picture instead of a black box, both before playback and if the video fails.
> - Check a link before delivery: `curl -sI https://files.catbox.moe/NAME.mp4` must show `200` and `content-type: video/mp4`. Check again after the card is public.

#### 28.4.1 The two `<video>` patterns that work on cards

Both use a direct `.mp4` URL in `src`. No `<source>`, no `<iframe>`, no YouTube or Vimeo embeds. Cards only; profiles strip players.

**Silent autoplaying loop** (background or reveal video):

```html
<video autoplay muted loop playsinline preload="auto" poster="https://ella.janitorai.com/media-approved/POSTER.webp" src="https://files.catbox.moe/LOOP.mp4" style="display:block;width:100%;height:100%;object-fit:cover;background:#000;"></video>
```

- Autoplay is only allowed by browsers when the video is **muted**, so loops must keep `muted`.
- `playsinline` keeps iPhones from opening the video fullscreen.
- `object-fit:cover` fills the frame and crops the edges. A muted loop with these attributes was verified autoplaying in headless Chrome.

**Voiced video the viewer starts:**

```html
<video controls playsinline preload="metadata" poster="https://ella.janitorai.com/media-approved/POSTER.webp" src="https://files.catbox.moe/CLIP.mp4" style="display:block;width:100%;height:100%;object-fit:contain;background:#000;pointer-events:auto;"></video>
```

- `controls` shows the native play, seek, volume and fullscreen bar. `preload="metadata"` loads only the header until the viewer presses play.
- `object-fit:contain` shows the whole picture, letterboxed on black.
- This updates 28.1.2's "never autoplay": **muted** autoplay loops work; autoplay with sound is blocked by browsers.

#### 28.4.2 The zero-height `<summary>` button (`height:0;overflow:visible`)

A `<summary>` with `height:0` takes up no space, but with `overflow:visible` a child can stick out of it and still be clicked, and clicking it still opens or closes the `<details>`. That lets a button drawn in one part of a stacked layout control a `<details>` whose content sits somewhere else.

```html
<details name="user-content-tv-ch" style="grid-area:1/1;align-self:start;margin:0;">
  <summary style="list-style:none;display:block;height:0;overflow:visible;padding:0;margin:0;border:0;pointer-events:none;">
    <span style="display:block;height:0;overflow:visible;pointer-events:none;">
      <span style="pointer-events:auto;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;width:110px;height:26px;margin-left:calc(100% + 10px);margin-top:60px;opacity:0;">CH 01</span>
    </span>
  </summary>
  <!-- this channel's screen + caption -->
</details>
```

How to build it so it doesn't break:

1. Give the `<summary>` and its wrapper `pointer-events:none`, and only the button `pointer-events:auto`, so the invisible summary never blocks clicks.
2. Make the button `display:inline-flex` (or `inline-block`). A `display:block` button inside a `height:0` summary collapses its top margin through the summary and pushes the summary, and everything after it, down the page.
3. Don't `float` the button. A floated button shortens the content below it and breaks the layout.
4. Move the button with `margin-top` / `margin-left`, never `position:absolute` (stripped on cards). `opacity:0` makes the hit area invisible so the drawn button underneath shows through.
5. If several `<details>` each carry a button, stack those `<details>` in the **same grid cell** (`grid-area:1/1`). Otherwise later `<details>` start below the earlier one's open content and their buttons drift down.

#### 28.4.3 Letting other layers react to a `<details>` opening (container-query state sensor)

Cards can't use selectors, so the Emma card passes "open or closed" to neighbouring layers with container query units:

```html
<div style="display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:auto auto;isolation:isolate;">
  <div style="grid-area:1/1;container-type:size;overflow:visible;pointer-events:none;">
    <div style="height:calc(100cqw * 3 / 4);display:grid;grid-template-columns:minmax(0,1fr);">
      <!-- a layer that appears when opened -->
      <div style="grid-area:1/1;opacity:clamp(0,2 * tan(atan2(100cqh,2px)),1);transition:opacity .8s ease;">...</div>
      <!-- a layer that disappears when opened -->
      <div style="grid-area:1/1;pointer-events:none;opacity:clamp(0,1 - clamp(0,2 * tan(atan2(100cqh,2px)),1),1);transition:opacity .45s ease;">...</div>
    </div>
  </div>
  <details style="grid-area:1/1;align-self:start;margin:0;pointer-events:none;">
    <summary style="display:block;list-style:none;height:0;overflow:visible;cursor:pointer;padding:0;margin:0;border:0;">
      <div style="width:100%;height:calc(100cqw * 3 / 4);pointer-events:auto;font-size:0;line-height:0;">&nbsp;</div>
    </summary>
    <div style="height:2px;overflow:hidden;font-size:0;line-height:0;">&nbsp;</div>
  </details>
  <div style="grid-area:2/1;height:calc(100cqw * 3 / 4);pointer-events:none;font-size:0;line-height:0;">&nbsp;</div>
</div>
```

- Row 1 is only as tall as the `<details>`. Closed, the summary is 0 high, so the size container is 0 px tall. Open, the 2 px sensor `<div>` shows, so it is 2 px tall.
- `clamp(0, 2 * tan(atan2(100cqh, 2px)), 1)` is **0 when closed and 1 when open**. The inverse form is 1 when closed and 0 when open. Use the value as `opacity`, or inside `calc()` for `scale`, `translate` or `rotate`.
- The row-2 spacer is what gives the widget its visible height, because row 1 is 0 to 2 px tall and the layers overflow it visibly.
- Verified in Chrome on the Emma card's gift and postcard. It needs `container-type:size` and `tan()`/`atan2()` (Chrome 111+, Safari 15.4+, Firefox 108+).

#### 28.4.4 Sealed reveal → autoplaying video (technique seen on that card as a gift unwrap)

The gift stacks a looping video layer, a CSS-built 3D gift box, ribbon bow, tag and "tap to unwrap" pill in one grid cell. One `<details>` has a zero-height summary whose child is a transparent sheet covering the whole box, so tapping anywhere on the box toggles it. Opening flips the sensor from 0 to 1: the box, bow and tag fade out, and the video layer fades in showing `<video autoplay muted loop>`. Tapping again re-wraps it.

In Chrome the original gift **does open and close correctly** (video layer opacity 0 → 1 → 0). What the viewer sees after unwrapping is black only because the MP4 host returns 429. **Fix: host the loop on Catbox, and keep a styled fallback layer behind the video (see the `poster` note above).**

Our own ready-made template, with an original design (an obsidian archive plate with film-sprocket rails and a crimson wax seal, **BREAK SEAL &#183; PLAY REEL**, then **RESEAL** / **REEL LIVE** over the loop): [`widgets/video-players/32-sealed-reel-video-reveal/`](../widgets/video-players/32-sealed-reel-video-reveal). Click-tested in headless Chrome at 900 px and 400 px.

#### 28.4.5 Pure-HTML multi-feed video switcher (technique seen on that card as a TV with channel buttons)

How the Emma card's TV is built (no JavaScript, no `<style>`):

- Four channel `<details name="user-content-tv-ch">`: a DVD idle screen plus CH 01 to CH 03, each holding a voiced `<video controls>`. They share one `name`, so they act as an exclusive accordion: opening one closes the others. They are stacked in the same grid cell, so each channel's screen lands in the same spot.
- Each channel's `<summary>` is a zero-height summary whose button is pushed onto the TV's right-hand button panel with `margin-top`.
- Each channel's content holds the screen and a caption card under the TV.
- A separate **POWER** `<details open>` (no `name`, so it is independent) feeds the state sensor in 28.4.3, which dims and collapses the screen when power is off.

In Chrome, the original TV's channel buttons, channel switching and power button **all respond correctly**, and the video is the element under the pointer, so its controls are reachable. The videos themselves fail only because of the 429 host.

Traps found on that TV and while rebuilding it:

| Trap | What happens | Do this instead |
|---|---|---|
| ImageKit MP4 links | `429 Bandwidth Limit Exceeded`, black screen, Play does nothing | Catbox MP4 + fallback plate behind the video |
| No `poster` | A failed or not-yet-played video can be a black box, and `poster` itself is unverified on live cards | Set `poster` if you like, and put a styled fallback plate behind a `background:transparent` video |
| `pointer-events:none` on a parent `<details>` | It is **inherited**: videos and buttons inside stop receiving clicks | Put `pointer-events:auto` on every `<video>` and button. Check with `document.elementFromPoint()` over the play button: it must return the `VIDEO` |
| Fixed-pixel `margin-top` on buttons | Buttons only line up while everything above them keeps the same height | Use offsets relative to the panel, and test at phone width |
| Power effect built on the container sensor | More moving parts; depends on `tan()`/`atan2()` support | Put the channels **inside** the power `<details open>`. Closing power hides them natively and shows the standby screen behind |
| Switching channels or powering off | A hidden video **keeps playing**, so its sound continues until the clip ends | Keep voiced clips short; cards have no JavaScript to pause them |

Our own ready-made template, with an original design (a smoked-obsidian monitor console: top status strip `FEED MONITOR // 03 CHANNELS` with POWER on the right, a full-width 16:9 screen, a horizontal control deck **below** the screen with STANDBY, FEED 01, FEED 02, FEED 03, and a dark-glass caption bar): [`widgets/video-players/33-multi-feed-video-deck/`](../widgets/video-players/33-multi-feed-video-deck). It was click-tested in headless Chrome at 900 px and 400 px: STANDBY, FEED 01, FEED 02, FEED 03, POWER off and POWER on all land on their pills and switch correctly, and the video is clickable and plays.

#### 28.4.6 Other techniques on that card (all responded in Chrome)

- **Voice mood tabs** (three `<details name="user-content-emma-voice">` with zero-height summaries; buttons placed side by side with `margin-left`).
- **Postcard flip**: the same state sensor drives `rotateY(180deg)` on a `preserve-3d` card with `backface-visibility:hidden` faces; the handwritten words fade in one by one (about 3 s).
- **Polaroid snapshots**: a horizontal swipe strip (`overflow-x:auto; scroll-snap-type:x mandatory`), each polaroid a `<details>` that opens a handwritten note under the photo.
- **Checklists**: `<label>` + `<input type="checkbox" style="accent-color:...">`; **`<meter>`** score bar.
- **Dropdowns**: courier note, fears, after hours, playlist (`<details>` + styled `<summary>`).
- **Decoration**: `<ruby>`/`<rt>` subtitles under quotes, `<fieldset>`/`<legend>` case file, `<marquee>` quote ticker, `column-count` TV-guide columns, receipt with zigzag torn edges (`mask` + `conic-gradient`), `corner-shape`, plaid and stripe backgrounds, `writing-mode:vertical-rl` side labels, and **SMIL-animated SVG inside `data:image/svg+xml` backgrounds** (falling snow, pulsing glow, swinging ornaments, moving dashed border lights) which animate without CSS keyframes.

#### 28.4.7 Video checklist before delivery

1. Every MP4 URL returns `200` and `video/mp4` (Catbox or another non-throttled direct host; never ImageKit free tier).
2. Every `<video>` has a styled fallback plate behind it (`background:transparent` on the video); add a `poster` from the Janitor Media Library as an optional extra, since `poster` is not verified on live cards.
3. Loops: `autoplay muted loop playsinline`. Voiced clips: `controls playsinline preload="metadata"`.
4. Every `<video>` under a `pointer-events:none` ancestor has `pointer-events:auto`.
5. Click every feed, power, seal and reseal control, at desktop and phone width, after saving and refreshing.

---

## Appendix: Where an animated GIF fits (library examples)

| Slot | Library file | Use it for |
|---|---|---|
| Banner / hero | `example-13-gif-banner.gif` -> `https://ella.janitorai.com/media-approved/HKJ9FfVoSiWkXg26huSGc.webp` | Top banner of a card or profile; the drifting gold-dust loop reads as alive without stealing focus. |
| Helper sprite | `example-14-gif-helper-blink.gif` -> `https://ella.janitorai.com/media-approved/o_LrsDKhEztA-Vg-1xJGB.webp` | One-image blinking helper on cards (no CSS needed) or profiles. |
| Divider | `example-15-gif-divider.gif` -> `https://ella.janitorai.com/media-approved/gmCKJqOtdVmSEgn81jz2I.webp` | Section breaks between dropdowns, above the footer. |

GIF tips: keep each file under about 2 MB, use a short seamless loop (12-24 frames) with 64-128 colours, and upload it to the Janitor Media Library like any image. A plain `<img>` tag animates on cards with no CSS at all.

---

📄 **Download this guide as a PDF: [AniGroks_Guide.pdf](AniGroks_Guide.pdf)**
