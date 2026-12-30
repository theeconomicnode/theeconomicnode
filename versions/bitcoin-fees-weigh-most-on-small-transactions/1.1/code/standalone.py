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
    tl, sl, nl = wrap(title, int(avail / 13.2)), wrap(subtitle, int(avail / (ssz * 0.57))), wrap(note, int(avail / (fsz * 0.58)))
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


# What each chart says inside the image (founder, December 19, 2026; distribution/WRITING-STANDARD.md section 3b):
# short and plain, enough to stand alone; the article carries the detail. Text only: no number, mark or colour changes.
# file: (title, subtitle, note, [(label as drawn, plain label)])
# burden.svg also has its gridlines moved to the palette's line grey (tools/chart_palette.py LINE), December 21, 2026.
SPEC = {'burden.svg': ('Fees often took a cent or more of each dollar in small Bitcoin transactions', 'For small, middle and large Bitcoin transactions, how many paid at least a cent in fees per dollar recorded, by year', 'Bitcoin, 2014–2025. Transactions by recorded value. Source: theeconomicnode.com', [('#d8dee4', '#d0d7de')]), 'feerate.svg': ('Fees took a smaller share of larger Bitcoin transactions', 'Fees as a share of recorded value, by transaction size', 'Bitcoin, 2014–2025. Each gridline is ten times the one below. Source: theeconomicnode.com', []), 'spikes.svg': ('In three costly months, fees hit small Bitcoin transactions even harder', 'How much more often small transactions than large ones paid at least 1% of value in fees', 'Bitcoin. In percentage points. Three comparisons, not a rule. Source: theeconomicnode.com', []), 'elasticity.svg': ('Bitcoin transactions worth more tended to pay higher fees, but not by as much', 'How much higher the fee tended to be when a Bitcoin transaction was worth more, each year from 2017 to 2026', 'Bitcoin, 2017 to December 6, 2026. Percent more fee for each 1% more value, with 95% intervals. Source: theeconomicnode.com', [('0.5 = the bar set in advance', '0.5 = the line set in advance')]), 'mechanism.svg': ('On average, Bitcoin fees rose with value mostly through higher offers for space', "Did Bitcoin transactions worth more pay a higher price for the same space, or fill more space? The split for each year", 'Bitcoin, all transactions, 2017 to December 6, 2026. Source: theeconomicnode.com', []), 'composition.svg': ("Small Bitcoin transactions look rarer without those that seem to store data", 'Share of Bitcoin transactions under $100 each year, before and after removing those that seem to hold pictures or text', 'Bitcoin, 2017 to December 6, 2026. Data-storing ones are found by pattern. Source: theeconomicnode.com', []), 'gaps.svg': ('Bitcoin fees jumped twice. A year on, small transactions were below expectations', 'The number of Bitcoin transactions under $20, compared with what we would guess from earlier years, then with large ones', 'Bitcoin, surges of 2020–21 and 2023–24. Lines are 95% intervals; past +60% drawn at the edge. Source: theeconomicnode.com', []), 'annual.svg': ('By one count, small Bitcoin transactions peaked in 2016, then stayed lower', 'Millions of simple ones a year whose smallest amount was under $20 in 2024 dollars, January to November weeks', 'Bitcoin, 2015 to 2026, 47 or 48 weeks a year. Shaded: years containing a fee surge. Source: theeconomicnode.com', []), 'pricecheck.svg': ('Did small Bitcoin transactions lose ground? It depends how you measure small', 'Small Bitcoin transactions a year after fees jumped, where small means a low dollar value or a low bitcoin amount', 'Bitcoin. Lines are 95% intervals. Dashed 10% line: dollar comparison only. Source: theeconomicnode.com', [])}

def apply(out):
    import os
    for name, (t, sub, note, labels) in SPEC.items():
        p = os.path.join(out, name)
        svg = open(p, encoding='utf-8').read()
        for old, new in labels:
            if old not in svg: raise SystemExit(f'{name}: label not found: {old}')
            svg = svg.replace(old, new)
        open(p, 'w', encoding='utf-8').write(restate(svg, t, sub, note))
