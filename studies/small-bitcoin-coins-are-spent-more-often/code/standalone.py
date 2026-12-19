"""
standalone.py: makes a chart SVG stand alone (founder, December 19, 2026; distribution/WRITING-STANDARD.md section 3b).

A chart is embedded, copied and shown in the chart gallery with no article around it. This rewrites the title,
subtitle and footer of a chart drawn by the study's own code so that the image says, by itself, what the finding is,
what is measured (and that it is about Bitcoin), for which period and sample, what any study-specific term means,
and where it comes from, all fully visible. It changes only text and the room it needs: no number, mark or colour.

    restate(svg, title, subtitle, note) -> svg

`title` states the finding in plain words; `subtitle` says what is measured, in what unit, for what period; `note`
is the scope and definitions line(s) ending in the source credit. Long text wraps. The first two text elements are the
title and subtitle and the last is the old footer, as every chart in this study draws them.
"""
import html, re


def wrap(text, n):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + ([cur] if cur else [])


_TEXT = re.compile(r'<text\b[^>]*>[^<]*</text>\n?')


def _attr(el, name, cast=float):
    m = re.search(r'\b' + name + r'="([^"]*)"', el)
    return cast(m.group(1)) if m else None


def restate(svg, title, subtitle, note):
    """Header = the leading run of <text> elements (title, then subtitle lines); footer = the trailing run of small
    <text> elements at the same left edge. Everything between is the plot and is only moved, never changed."""
    vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    W, H = int(vb.group(1)), int(vb.group(2))
    first = _TEXT.search(svg)
    pos, head_els = first.start(), []
    ty0 = _attr(first.group(0), 'y')
    while True:
        m = _TEXT.match(svg, pos)
        if not m or _attr(m.group(0), 'y') - ty0 > 55: break   # row labels and column heads sit lower: they are the plot
        head_els.append(m); pos = m.end()
    h_end = pos
    t_els = [m for m in head_els if _attr(m.group(0), 'font-size') >= 20]
    s_els = [m for m in head_els if _attr(m.group(0), 'font-size') < 20]
    x = _attr(t_els[0].group(0), 'x'); font = re.search(r'font-family="([^"]*)"', t_els[0].group(0)).group(1)
    fill_t = re.search(r'fill="([^"]*)"', t_els[0].group(0)).group(1)
    ty = _attr(t_els[0].group(0), 'y'); ssz = _attr(s_els[0].group(0), 'font-size'); fill_s = re.search(r'fill="([^"]*)"', s_els[0].group(0)).group(1)
    sy0 = _attr(s_els[0].group(0), 'y'); old_last = _attr(s_els[-1].group(0), 'y')
    sgap = (_attr(s_els[1].group(0), 'y') - sy0) if len(s_els) > 1 else ssz + 4
    # trailing footer run
    tail = svg.rindex('</svg>'); f_start = tail; f_els = []
    for m in reversed(list(re.finditer(_TEXT, svg[h_end:tail]))):
        el = m.group(0)
        if m.end() + h_end != f_start or _attr(el, 'x') != x or _attr(el, 'font-size') > 13: break
        f_els.insert(0, m); f_start = m.start() + h_end
    fsz = _attr(f_els[0].group(0), 'font-size'); f0 = _attr(f_els[0].group(0), 'y'); f_last = _attr(f_els[-1].group(0), 'y')
    fill_f = re.search(r'fill="([^"]*)"', f_els[0].group(0)).group(1)
    avail = W - 2 * x
    tl, sl, nl = wrap(title, int(avail / 12.6)), wrap(subtitle, int(avail / (ssz * 0.52))), wrap(note, int(avail / (fsz * 0.52)))
    esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
    head = ''.join(f'<text x="{x:g}" y="{ty + 27 * i:g}" font-family="{font}" font-size="22" font-weight="650" fill="{fill_t}">{esc(l)}</text>\n' for i, l in enumerate(tl))
    ny0 = ty + 27 * (len(tl) - 1) + (sy0 - ty)
    head += ''.join(f'<text x="{x:g}" y="{ny0 + sgap * i:g}" font-family="{font}" font-size="{ssz:g}" fill="{fill_s}">{esc(l)}</text>\n' for i, l in enumerate(sl))
    dy = (ny0 + sgap * (len(sl) - 1)) - old_last
    gap = fsz + 4
    foot = ''.join(f'<text x="{x:g}" y="{f0 + dy + gap * i:g}" font-family="{font}" font-size="{fsz:g}" fill="{fill_f}">{esc(l)}</text>\n' for i, l in enumerate(nl))
    newH = int(f0 + dy + gap * (len(nl) - 1) + (H - f_last))
    body = svg[h_end:f_start]
    out = svg[:first.start()] + head + (f'<g transform="translate(0,{dy:g})">' + body + '</g>\n' if dy else body) + foot + svg[tail:]
    out = re.sub(r'viewBox="0 0 \d+ \d+" width="\d+" height="\d+"', f'viewBox="0 0 {W} {newH}" width="{W}" height="{newH}"', out, 1)
    out = re.sub(r'(<rect width="\d+" height=")\d+(")', lambda m: f'{m.group(1)}{newH}{m.group(2)}', out, 1)
    out = re.sub(r'(<title id="[^"]*">)[^<]*(</title>)', lambda m: m.group(1) + esc(title) + m.group(2), out, 1)
    return out


# What each chart says inside the image (founder, December 19, 2026). Text only; no number, mark or colour changes.
SPEC = {'count.svg': ('Small bitcoin coins were spent more often than coins of their age used to be', "Bitcoin coins spent per year, actual minus what the coins' age alone predicts, by coin size, 2014 to 2026", 'Above zero: coins of that size and age were spent more often than in 2013–16. Hollow dots: 2026. Existing coins only: coins already on the blockchain at the start of each year. A coin is one separate piece of bitcoin; these are coins, not people. Source: The Economic Node.'),
 'mix.svg': ('The bitcoin coin stock got older: coins over 4 years old went from 21% to 39% of its value', 'Share of the value of existing bitcoin coins held in each age group, 2012 to 2026', 'Coins 4+ years old: 21% of value in 2016, 39% in 2025. Labels: 2026. Existing coins only: coins already on the blockchain at the start of each year. A coin is one separate piece of bitcoin; these are coins, not people. Source: The Economic Node.'),
 'lines.svg': ('Bitcoin coin spending fell, and the ageing of the coins explains part of the fall', 'Value spent per year from existing bitcoin coins ÷ their value: actual, what ageing alone predicts, and with the age mix held fixed', 'Hollow dots: 2026 to December 11, descriptive only. Shaded: the two windows the test compared (2016–17 and 2023–25). Existing coins only: coins already on the blockchain at the start of each year. A coin is one separate piece of bitcoin; these are coins, not people. Source: The Economic Node.'),
 'spec.svg': ('How much of the fall ageing explains depends on how finely young bitcoin coins are split by age', 'Share of the fall in bitcoin coin spending from 2016–17 to 2023–25 that ageing alone explains, under three ways of grouping young coins', 'Dots: three base periods. Shaded: 95% interval, main definition. Dashed line: the bar set before the run, half. Existing coins only: coins already on the blockchain at the start of each year. A coin is one separate piece of bitcoin; these are coins, not people. Source: The Economic Node.'),
 'hazard.svg': ('Old bitcoin coins are spent more often than they were, though far less than young coins', "Value spent per year ÷ value held, by the coin's age (log scale), in three periods", 'Coins 4–8 years old: 2% of their value spent a year in 2013–16, 22% in 2022–25. Existing coins only: coins already on the blockchain at the start of each year. A coin is one separate piece of bitcoin; these are coins, not people. Source: The Economic Node.')}


def apply(out):
    import os
    for name, (t, sub, note) in SPEC.items():
        p = os.path.join(out, name)
        svg = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(restate(svg, t, sub, note))
