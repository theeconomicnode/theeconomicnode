"""
chart_palette.py: the one colour system for The Economic Node's charts, cards and share images (chart design audit,
founder approval December 20, 2026, item 15). Standard library only, no imports, so a study's frozen chart code can copy
the constants it needs and still rebuild byte for byte.

Four rules:

1. One orange and one blue for marks (lines, bars, dots). BRAND_ORANGE is the wordmark and the brand line only: it is
   below 3:1 against white, so it is never a mark colour.
2. Fixed meanings. Bitcoin-side quantities (amounts in bitcoin, coins, fees, blocks) are ORANGE. Dollar and other
   outside-currency quantities are BLUE. Everything else is grey. The meaning follows the thing, never its rank, so the
   dollar is the same colour in every study.
3. Ordered things (periods, sizes, ages) use one colour from light to dark, the newest or biggest darkest:
   ordered(n). Never unrelated colours for an ordered set.
4. At most one highlighted series. The rest are GREY or GREY_DARK and labelled at the line end. Black is text, never a
   series colour.

Checked with the dataviz palette validator on white (lightness band, chroma, colour-vision separation, 3:1 contrast):
SERIES passes all five checks; the ordered ramps are single-hue and rise evenly in darkness.
"""

# Marks
ORANGE = '#c2571a'        # bitcoin-side quantities; the default single series and the one highlight
BLUE = '#2f6fb3'          # dollar and other outside-currency quantities; the second series
GREEN, PURPLE = '#2a9d6f', '#8a5cc2'   # third and fourth series, only when a chart truly has unordered groups
SERIES = [ORANGE, BLUE, GREEN, PURPLE]  # fixed order, never cycled; a fifth group folds into "Other" or a second chart

# Context
GREY, GREY_DARK = '#9aa3ad', '#59636e'  # series that are not the point of the chart
ORANGE_SOFT, BLUE_SOFT = '#e9b594', '#a9c4e3'   # ranges, bands and a secondary measure of the same thing

# Ink and surface for images (the page charts use the site's own --ink variables, which follow dark mode)
INK, INK2, LINE, SURFACE = '#1f2328', '#59636e', '#d0d7de', '#ffffff'

# Brand line and wordmark only
BRAND_ORANGE = '#f7931a'

_RAMPS = {
    'orange': ['#f6dcc9', '#f0c9ae', '#e6a67c', '#dc8a55', '#c2571a', '#a2470f', '#8a3a0e', '#6b2c0a'],
    'blue': ['#d6e4f3', '#bcd2ea', '#94b7dc', '#6a98cb', '#2f6fb3', '#265b94', '#1f4e79', '#173a5a'],
}


def ordered(n, hue='orange'):
    """n colours of one hue from light to dark, for an ordered set (oldest to newest, smallest to biggest). 2 to 8."""
    ramp = _RAMPS[hue]
    if not 2 <= n <= len(ramp):
        raise ValueError(f'ordered() takes 2 to {len(ramp)} steps; group the rest or use small multiples')
    pool = ramp if n == len(ramp) else ramp[1:] if n == len(ramp) - 1 else ramp[1:-1]   # skip the palest and darkest when there is room
    out = [pool[round((len(pool) - 1) * i / (n - 1))] for i in range(n)]
    assert len(set(out)) == n
    return out


ALL = set(c.lower() for c in SERIES + [GREY, GREY_DARK, ORANGE_SOFT, BLUE_SOFT, INK, INK2, LINE, SURFACE, BRAND_ORANGE]
          + _RAMPS['orange'] + _RAMPS['blue'])
