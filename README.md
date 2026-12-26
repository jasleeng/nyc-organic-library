# NYC Organic Library

> A neighborhood library for healthy eating and everyday habits — in New York City.

**Status: Coming Soon** · **Live site:** https://jasleeng.github.io/nyc-organic-library/

The site deploys automatically to GitHub Pages via GitHub Actions
(`.github/workflows/deploy-pages.yml`) on every push to `main`.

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
| `.github/workflows/deploy-pages.yml` | GitHub Actions workflow that publishes the site to GitHub Pages |
| `DESIGN_BRIEF.md` | Brand direction, palette, typography, and copy notes |

## Preview locally

No build step required. Open `index.html` directly in a browser, or serve it:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

To rebuild the raster icons after changing the logo geometry:

```bash
python3 scripts/make_icons.py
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

- [ ] Launch public Coming Soon page
- [ ] Connect the launch-list form to a mailing-list provider
- [ ] Publish the first daily tips series
- [ ] Opening date, hours, and location announcement
- [ ] Full library site with recipes, habit guides, and tip archive

## Contributing

This project is in its earliest stage. Please open an issue to start a
conversation before sending a pull request.

## License

All rights reserved unless a license is added at launch.
