# Pure Template Phones: Character Cards vs. Profile Pages

The pure-template cards ([male/](male), [female/](female)) and every phone in [standalone-phones/](standalone-phones) are **character-card widgets**. Paste them into a bot's **Description** field.

JanitorAI does not treat character cards and profile pages the same way. Some things work in one and are stripped in the other.

| Feature | Character card (Description) | Profile page |
|---|---|---|
| Playable `<audio>` (the phones' Spotify-style music apps, the PC Spotify window) | Works with direct mp3 links | **Stripped.** Music will not play inline on a profile. Use a plain link there instead. |
| Exclusive `<details name="...">` groups (phone apps, tabs, photo viewers, PC windows) | Works. Keep the `user-content-` prefix on every `name`. | Works |
| Inline `style=""` with `display:grid` + `grid-area:1/1` layering | Works | Works |
| Janitor's built-in animation names (`custom-flicker`, `custom-light-off`, `plus-shiny-username`, ...) | Works | Works |
| `<style>` blocks, `class=`, your own `@keyframes` | **Stripped** | Allowed |
| `position: absolute/relative/fixed/sticky`, `z-index`, `top/left/right/bottom`, `transform` | **Stripped / breaks layout** | Allowed |

## What broke in these phones

The male and female cards showed raw code in the HTML viewer and on Janitor. None of it came from `position:absolute`: these files never used it, or any other positioning CSS.

1. **A comment placed where a tag's attributes belong (the raw code).** The GIF slot had `<img ... alt="Example GIF"><!-- EXAMPLE_GIF_PENDING --> style="...">`. The `<img>` tag had already closed, so everything after the comment (`style="...">`) was printed on the page as plain text under the intro. All `<!-- ... -->` marker comments were removed from the male and female cards.
2. **The Spotify app ran wider than the phone screen.** Its panel used `margin:0 -4cqw`, which pushed it past the screen edges. It now uses `margin:0`.
3. **The Spotify now-playing screen had no working close target at the top.** A small close control was added over the down-chevron, stacked with `display:grid` + `grid-area:1/1` (no positioning CSS).
4. **A bare `&`** in the Weather app is now written `&amp;`.

In the standalone-phones folder, the Mina-style phone had blank lines between its HTML lines (removed, so the widget stays one continuous HTML block), and the modular phone had a nested `<p>` inside a `<p>`, a wallpaper set with `background:url(...)` (`url()` is on Janitor's disabled list, so the wallpaper is now a real `<img>` layered with grid), and `<details name="uw-...">` groups without the `user-content-` prefix (now prefixed).

## Quick checklist before pasting

- No `<!-- ... -->` comments in the paste file.
- No blank lines, and no lines starting with four spaces or a tab.
- Every `&` written as `&amp;`.
- No `url()` in styles; use an `<img>` instead.
- Every `<details name="...">` uses the `user-content-` prefix.
- Card widgets with audio go on cards, not profiles.

The full profiles-vs-cards table for the whole library is in [../../profiles/README.md](../../profiles/README.md).

CC0: use, edit, remix and paste without credit.
