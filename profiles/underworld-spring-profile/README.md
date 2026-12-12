# Underworld & Spring Profile (PROFILE-PAGE ONLY)

<p align="center"><img src="https://ella.janitorai.com/media-approved/gmCKJqOtdVmSEgn81jz2I.webp" width="380"></p>

> ⚠️ For your JanitorAI **profile page** only. It uses a `<style>` block, classes, CSS animations and a fixed corner helper, which profile pages allow and character cards strip.

Drifting gold dust and petals, a glowing header with an arched portrait, a Relic Shelf of bot links, Vine Links, a Sovereign Letter, Music Ribbons, six Vault Doors, an animated banner, a blinking corner helper and a footer.

- Whole page: [`profile.html`](profile.html)
- One section at a time: paste [`sections/00-style-and-wrapper.html`](sections/00-style-and-wrapper.html) once, then any of the numbered section files inside the wrapper.

| Section | File |
|---|---|
| Header | [`01-header.html`](sections/01-header.html) |
| Relic Shelf | [`02-relic-shelf.html`](sections/02-relic-shelf.html) |
| Vine Links | [`03-vine-links.html`](sections/03-vine-links.html) |
| Sovereign Letter | [`04-sovereign-letter.html`](sections/04-sovereign-letter.html) |
| Music Ribbons | [`05-music-ribbons.html`](sections/05-music-ribbons.html) |
| Vault Doors | [`06-vault-doors.html`](sections/06-vault-doors.html) |
| Banner | [`07-banner.html`](sections/07-banner.html) |
| Helper Bubble | [`08-helper-bubble.html`](sections/08-helper-bubble.html) |
| Footer | [`09-footer.html`](sections/09-footer.html) |

Image slots: EXAMPLE 1, 2, 5, 9, 10 (stills), 11 + 12 (helper blink pair), 13 (GIF banner), 15 (GIF divider). The Music Ribbons use plain `▶ Listen` links (profile pages don't play `<audio>`); swap the two mp3 links for your own.

> 📌 **Profile vs. card reminder:** profile pages allow `<style>`, classes, keyframes, `position`, `z-index` and `transform`, but they **do not play `<audio>`** (use plain links). Character cards play audio but strip all of that CSS. Full table: [`profiles/README.md`](../README.md).
