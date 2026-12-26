# NYC Organic Library — Design Brief (Coming Soon)

Warm, grounded, local, literary, modern. No leaf cliché.

## 1. Logo concept: "Rowhouses on a Shelf"

**One mark, three readings.** Three upright blocks are simultaneously books on a shelf and NYC rowhouses/skyline. The taller terracotta centre spine ends in a point: a building spire, an abstract seed tip, and — in its tapering, carrot-orange form — a root vegetable / carrot, a quiet cue for healthy eating. A horizontal plinth grounds it as a shelf / stoop. Arched negative-space windows cue brownstones; at favicon size the silhouette alone (3 bars + pointed centre) still reads instantly.

### Exact geometry — `viewBox="0 0 64 64"`, no container

Canvas is a 64-unit grid. Mark spans x 8–56, y 9–56. Clear space: 8 units on all sides.

- **Left block (evergreen):** rectangle x 10–24, y 25–51. **Arch window hole:** x 14–20, y 32–43 (straight sides to y 35, semicircle r 3 on top).
- **Right block (evergreen):** rectangle x 40–54, y 25–51. **Arch window hole:** x 44–50, y 32–43.
- **Centre spine (terracotta):** polygon (28,51) → (28,19) → (32,9) → (36,19) → (36,51). 4-unit gaps between blocks read as streets/book spines. **Circular window/seed hole:** centre (32,27), r 2.4.
- **Plinth/shelf (evergreen):** rectangle x 8–56, y 51–56, `rx="1"` — overhangs blocks by 2 units each side.

Holes must be true transparency (`fill-rule="evenodd"` subpaths), not painted cream, so the mark works on any background. Monochrome version: set all fills to one colour; holes stay open. `assets/logo.svg` uses this no-container form; `assets/favicon.svg` and the raster icons add a Paper Cream rounded tile (`rx="14"`), full-bleed for Apple touch icons.

### Hand-codeable SVG

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="NYC Organic Library">
  <path fill="#22301F" fill-rule="evenodd" d="M10 51V25h14v26H10Z M14 43V35a3 3 0 0 1 6 0v8h-6Z"/>
  <path fill="#22301F" fill-rule="evenodd" d="M40 51V25h14v26H40Z M44 43V35a3 3 0 0 1 6 0v8h-6Z"/>
  <path fill="#C05F3C" fill-rule="evenodd" d="M28 51V19l4-10 4 10v32H28Z M29.6 27a2.4 2.4 0 1 0 4.8 0a2.4 2.4 0 1 0-4.8 0Z"/>
  <rect x="8" y="51" width="48" height="5" rx="1" fill="#22301F"/>
</svg>
```

Favicon notes: export at 16/32/180px from this SVG. Below ~24px the window/dot holes fade — acceptable; silhouette carries it. Minimum size 16px.

**Lockup (Coming Soon page, centred stack):** mark at 72–84px, then a single `h1` — "NYC Organic" in Fraunces 600, "LIBRARY" as a block beneath it in Inter 500 uppercase, letter-spaced 0.42em, smaller, evergreen.

## 2. Colour palette

| Hex | Name | Use |
|---|---|---|
| `#F7F0DF` | Paper Cream | Page background |
| `#22301F` | Deep Evergreen | Text, side blocks, plinth, primary button |
| `#C05F3C` | Brick Terracotta | Centre spine / seed dot accent, decorative only |
| `#9A4526` | Terracotta Ink | AA-safe terracotta for small text, tip numbers, focus ring |
| `#7C8A6A` | Moss Sage | Dividers, secondary illustration, soft borders |
| `#586347` | Sage Ink | AA-safe sage for input borders and focus states |
| `#E7DCC3` | Warm Stone | Cards, input fields, subtle panels |

Button pattern: evergreen background `#22301F` with cream text (high contrast), hover `#2D4029`. Terracotta is reserved for the carrot/spire centre spine, seed dot, tip numbers, tagline emphasis, and focus ring. Page background is a subtle radial wash: `#FBF6EA` → Paper Cream `#F7F0DF` → `#F1E8D3`.

## 3. Fonts (self-hosted, latin subsets, SIL OFL)

- **Display: Fraunces** (500/600 + italic 500) — warm, bookish serif with modern softness; evokes print without feeling old-fashioned.
- **Body/UI: Inter** (400/500/600 variable) — clean, highly legible; fallback stack `Inter, system-ui, -apple-system, "Segoe UI", sans-serif`.

```css
font-family: "Fraunces", Georgia, serif;        /* headings */
font-family: "Inter", system-ui, sans-serif;    /* body    */
```

## 4. Coming Soon copy

**Tagline:** Small habits. Nourishing food. Every day.

**Launch copy (as implemented):** NYC Organic Library is your everyday guide to healthy eating and habits that actually stick — simple, seasonal meals, mindful routines, and one practical tip each morning. No fads, no guilt: just small, doable choices inspired by books, real food, and New York City life. Join the launch list to get your first daily tip before we open.

**Example daily tips (teasers for the Coming Soon page):**

- Add one extra handful of greens to lunch — no recipe change required.
- Keep a glass of water at your desk and refill it before each meal.
- End the evening with a 10-minute kitchen reset for a calmer morning.

**Email CTA label:** Get My Daily Tip

**Page spec:** Soft Paper Cream radial wash; centred logo lockup; tagline in Fraunces; short copy in Inter; the 3 teaser tips as a simple numbered list; single email capture with the CTA above (evergreen button, Warm Stone input); footer line "New York City · Opening soon" (rendered with `&middot;`). Keep one idea per screen — no navigation, no stock-leaf imagery.
