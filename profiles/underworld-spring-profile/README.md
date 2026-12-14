# Underworld & Spring Profile (PROFILE-PAGE ONLY)

![Preview](./preview.png)

> ⚠️ For your JanitorAI **profile page** only. It uses a `<style>` block, classes, CSS animations and a fixed corner helper, which profile pages allow and character cards strip.

Drifting gold dust and petals, a glowing header with an arched portrait, a Relic Shelf of bot links, Vine Links, a Sovereign Letter, Music Ribbons, six Vault Doors, an animated banner, a blinking corner helper and a footer.

- Whole page: [`profile.txt`](profile.txt)
- One section at a time: paste [`sections/00-style-and-wrapper.txt`](sections/00-style-and-wrapper.txt) once, then any of the numbered section files inside the wrapper.

| Section | File |
|---|---|
| Header | [`01-header.txt`](sections/01-header.txt) |
| Relic Shelf | [`02-relic-shelf.txt`](sections/02-relic-shelf.txt) |
| Vine Links | [`03-vine-links.txt`](sections/03-vine-links.txt) |
| Sovereign Letter | [`04-sovereign-letter.txt`](sections/04-sovereign-letter.txt) |
| Music Ribbons | [`05-music-ribbons.txt`](sections/05-music-ribbons.txt) |
| Vault Doors | [`06-vault-doors.txt`](sections/06-vault-doors.txt) |
| Banner | [`07-banner.txt`](sections/07-banner.txt) |
| Helper Bubble | [`08-helper-bubble.txt`](sections/08-helper-bubble.txt) |
| Footer | [`09-footer.txt`](sections/09-footer.txt) |

Image slots: EXAMPLE 1, 2, 5, 9, 10 (stills), 11 + 12 (helper blink pair), 13 (GIF banner), 15 (GIF divider). The Music Ribbons use plain `▶ Listen` links (profile pages don't play `<audio>`); swap the two mp3 links for your own.

> 📌 **Profile vs. card reminder:** profile pages allow `<style>`, classes, keyframes, `position`, `z-index` and `transform`, but they **do not play `<audio>`** (use plain links). Character cards play audio but strip all of that CSS. Full table: [`profiles/README.md`](../README.md).
