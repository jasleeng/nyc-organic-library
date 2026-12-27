# NYC Organic Library

> A neighborhood library for healthy eating and everyday habits — in New York City.

**Status: Coming Soon** · **Live site:** https://jasleeng.github.io/nyc-organic-library/ ·
**Working library (pre-launch, noindex):** https://jasleeng.github.io/nyc-organic-library/library/

The site deploys automatically to GitHub Pages via GitHub Actions
(`.github/workflows/deploy-pages.yml`) on every push to `main`. The workflow audits
the content banks, builds the `/library/` catalog from the canonical files, and
publishes both alongside the landing page.

NYC Organic Library is a new community project built around healthy eating,
doable daily habits, and practical tips you can actually use. We're preparing
our first location and this site while we get ready to open our doors.

## What's here

| Path | Purpose |
| --- | --- |
| `index.html` | Coming Soon landing page with daily-tip preview and email signup |
| `styles.css` | Page styles and self-hosted font declarations |
| `assets/logo.svg` | Primary logo mark ("Rowhouses on a Shelf") |
| `assets/favicon.svg` | Scalable favicon |
| `assets/favicon.ico`, `assets/favicon-32.png`, `assets/apple-touch-icon.png` | Raster/browser favicons |
| `assets/fonts/` | Self-hosted Fraunces + Inter (latin subsets, OFL) |
| `scripts/make_icons.py` | Regenerates raster favicons from the logo geometry |
| `scripts/audit_content.py` | Validates the content banks (IDs, tiers, cross-refs, freshness) and prints coverage |
| `scripts/build_library.py` | Generates the browsable `/library/` catalog (`library/index.html`, `data.json`) from the YAML banks and docs |
| `library-src/` | Source stylesheet and JavaScript copied into the generated `library/` directory |
| `.github/workflows/deploy-pages.yml` | GitHub Actions workflow that publishes the site to GitHub Pages |
| `DESIGN_BRIEF.md` | Brand direction, palette, typography, and copy notes |
| `INCORPORATION_DOCTRINE.md` | How sources become facts and ideas, and how the banks grow without drifting |
| `sources/` | Raw dated inbox captures + canonical source registry (`sources.yaml`) |
| `fact-bank/` | Canonical fact cards (`facts.yaml`), controlled vocabulary and coverage map (`TAGS.md`) |
| `ideas/` | Canonical idea cards (`ideas.yaml`) — editorial angles tied to facts and places |
| `starter-pack/` | Launch kit: welcome sequence, issue template, sample issue, voice/safety, placeholder calendar, subject/CTA bank, pre-send checklist |
| `_templates/` | Copy-paste capture, source, fact, and idea templates |
| `CHANGES.md` | Append-only log of incorporation batches |

## Preview locally

The landing page has no build step. Open `index.html` directly in a browser, or
serve the repo root and open the library too:

```bash
python3 scripts/build_library.py     # writes the generated library/ directory
python3 -m http.server 8000
# landing page: http://localhost:8000
# library:      http://localhost:8000/library/
```

`library/` is generated output (gitignored) — edit `library-src/` and
`scripts/build_library.py`, not the built files. The build needs PyYAML and
Markdown (`python3 -m pip install pyyaml markdown`).

To rebuild the raster icons after changing the logo geometry:

```bash
python3 scripts/make_icons.py
```

## Content system (fact bank & starter pack)

The editorial side of NYC Organic Library lives at the repo root, beside the site. It
is designed to expand every week: capture widely in `sources/inbox/`, publish narrowly
from vetted facts, and trace every published line back to a source.

```
issue draft (starter-pack/)
  -> idea I-####   (ideas/ideas.yaml)
    -> fact F-#### (fact-bank/facts.yaml)
      -> source S-#### (sources/sources.yaml)
```

- **Rules:** read `INCORPORATION_DOCTRINE.md` before adding anything. IDs are
  permanent and append-only (`S-####`, `F-####`, `I-####`).
- **Evidence tiers:** A primary/official/peer-reviewed, B reputable secondary/expert
  consensus, C individual/advocacy (attributed only), D social (discovery only, never
  fact evidence). TikTok and social leads stay Tier D.
- **Freshness clocks:** events = event date (re-verify 7 days before send); spots =
  90 days; markets = season change/max 90 days; labels/how-to = 12 months; nutrition/
  habits = 24 months; benefit programs = program year/max 12 months. The audit script
  flags records due for review.
- **Current state (after batch `2026-12-26-02`):** 71 sources, 55 facts, 44 ideas. The
  second batch audited the existing library/build and added intermediate and advanced
  facts on organic exemptions and <70% labels, cold/dry storage, blanching, sprout
  safety, winter produce, citywide Health Bucks, and plant-based B12/iron; basic facts
  F-0001–F-0045 were preserved. The starter pack includes a full sample issue and a
  placeholder 10-issue calendar (Mon Jan 4–Fri Jan 15, 2027); all dates are placeholders
  until a launch date and mailing backend are confirmed.
- **Audit:** run `python3 scripts/audit_content.py --check --as-of 2026-12-26`
  (requires PyYAML). Use `--as-of 2027-03-01` or `--strict` as time passes.
- **Library view:** `python3 scripts/build_library.py` renders every source, fact,
  and idea as a searchable card plus the starter pack and method docs as browsable
  pages. It honors `--as-of YYYY-MM-DD` for the review clock, and `--out DIR` for a
  preview elsewhere. The page is marked `noindex` while pre-launch; internal traces
  and editor notes are shown on purpose.

```bash
python3 scripts/audit_content.py            # counts + warnings
python3 scripts/audit_content.py --check    # fail on errors (use before send)
python3 scripts/audit_content.py --strict   # treat warnings as errors
python3 scripts/build_library.py --as-of 2026-12-26   # rebuild library/ (review clock date)
```

## Notes

- The launch-list form is front-end only for now: on submit it opens the
  visitor's email app addressed to `hello@nycorganiclibrary.org` (placeholder
  address — update it in `index.html` in both the form `action` and
  `data-email` attributes once the real inbox exists). Swap the form for a
  mailing-list backend before launch.
- Fonts are bundled locally in `assets/fonts/` (Fraunces + Inter, SIL OFL 1.1;
  see `assets/fonts/OFL.txt`) so the page works offline and without third-party
  requests.
- Rebuilding icons with `scripts/make_icons.py` requires Pillow
  (`python3 -m pip install pillow`).

## Roadmap

- [x] Build fact bank, idea bank, source registry, and starter pack
- [x] Publish the working `/library/` catalog view (pre-launch, noindex)
- [ ] Launch public Coming Soon page
- [ ] Confirm launch date and connect the launch-list form to a mailing-list provider
- [ ] Re-verify events (7 days before send) and market pages (send morning)
- [ ] Publish the first daily tips series (placeholder calendar: Jan 4–15, 2027)
- [ ] Opening date, hours, and location announcement
- [ ] Full library site with recipes, habit guides, and tip archive

## Contributing

This project is in its earliest stage. Please open an issue to start a
conversation before sending a pull request.

## License

All rights reserved unless a license is added at launch.
