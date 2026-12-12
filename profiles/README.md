# Profile-page templates (PROFILE-PAGE ONLY)

Paste these into your **JanitorAI profile editor**, not into a character card.

| Preview | Template | Folder |
|---|---|---|
| <a href="underworld-spring-profile"><img src="underworld-spring-profile/preview.png" width="120"></a> | Underworld & Spring Profile | [`underworld-spring-profile/`](underworld-spring-profile) |
| <a href="helper-bubble-profile"><img src="helper-bubble-profile/preview.png" width="120"></a> | Blinking Corner Helper | [`helper-bubble-profile/`](helper-bubble-profile) |
| <a href="nightmare-before-christmas"><img src="nightmare-before-christmas/preview.png" width="120"></a> | Nightmare Before Christmas Profile | [`nightmare-before-christmas/`](nightmare-before-christmas) |

## Profiles vs. Character Cards: what JanitorAI allows & strips

| | Profile pages | Character cards (Description) |
|---|---|---|
| **Allowed** | `<style>` blocks, CSS classes, `@keyframes` animations, `position: fixed/absolute/relative`, `z-index`, `transform`, page-wide CSS theming | playable `<audio>` tags (direct mp3 links), exclusive `<details name="...">` tabs, inline CSS with `display:grid` + `grid-area:1/1` layering, Janitor's built-in keyframe names (`loading`, `dot`, `custom-flicker`...) |
| **Stripped / blocked** | playable `<audio>` players (music won't play inline on a profile: use plain links there and put real players on your cards), `<script>` | `<style>` blocks, `class=`, `@keyframes`, `position: absolute/relative/fixed/sticky`, `z-index`, `top/left/right/bottom`, `transform`, `clip-path`, `<svg>`, `conic-gradient`, `object-fit`, `overflow:visible`, `<script>` |

**Rule of thumb:** profile templates (`profiles/`) are for looks; card widgets (`widgets/` and `cards/` (including `cards/nightmare-before-christmas/01-06/`)) are for music and interactive pieces. None of the profile templates here contain `<audio>` tags; where a profile shows music, it uses plain links.

CC0: use, edit, remix and paste without credit.
