#!/usr/bin/env python3
"""Rasterise the NYC Organic Library mark into favicon assets.

The logo lives as vector SVG in assets/. This script redraws the same
geometry (viewBox 0 0 64 64) with Pillow for browsers and devices that
need raster icons: favicon.ico, favicon-32.png, apple-touch-icon.png.

Usage: python3 scripts/make_icons.py
"""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

PAPER = "#F7F0DF"
EVERGREEN = "#22301F"
TERRACOTTA = "#C05F3C"

SUPERSAMPLE = 8


def draw_icon(size: int, tile_radius: float = 14.0) -> Image.Image:
    """Draw the mark at `size` px. tile_radius is in 64-grid units."""
    s = size * SUPERSAMPLE
    f = s / 64.0
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    def px(v: float) -> float:
        return v * f

    # Paper tile (radius 0 gives an opaque square for Apple touch icons).
    d.rounded_rectangle(
        [px(0), px(0), px(64), px(64)],
        radius=px(tile_radius),
        fill=PAPER,
    )

    # Side blocks with arched brownstone windows cut out to the tile colour.
    for x0, x1 in ((10, 24), (40, 54)):
        d.rectangle([px(x0), px(25), px(x1), px(51)], fill=EVERGREEN)
        cx = (x0 + x1) / 2
        d.ellipse([px(cx - 3), px(32), px(cx + 3), px(38)], fill=PAPER)
        d.rectangle([px(cx - 3), px(35), px(cx + 3), px(43)], fill=PAPER)

    # Centre spine: terracotta book that rises into a spire / seed tip.
    d.polygon(
        [(px(28), px(51)), (px(28), px(19)), (px(32), px(9)), (px(36), px(19)), (px(36), px(51))],
        fill=TERRACOTTA,
    )
    d.ellipse([px(29.6), px(24.6), px(34.4), px(29.4)], fill=PAPER)

    # Plinth / shelf.
    d.rounded_rectangle([px(8), px(51), px(56), px(56)], radius=px(1), fill=EVERGREEN)

    return img.resize((size, size), Image.LANCZOS)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # Rounded paper tile version.
    draw_icon(32).save(OUT / "favicon-32.png", "PNG")
    draw_icon(256).save(OUT / "favicon.ico", "ICO", sizes=[(16, 16), (32, 32), (48, 48)])

    # Apple touch icon: full-bleed square, the OS applies its own mask.
    draw_icon(180, tile_radius=0.0).save(OUT / "apple-touch-icon.png", "PNG")

    print("Wrote favicon.ico, favicon-32.png, apple-touch-icon.png to", OUT)


if __name__ == "__main__":
    main()
