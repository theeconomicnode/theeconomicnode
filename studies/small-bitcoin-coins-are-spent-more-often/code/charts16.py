#!/usr/bin/env python3
"""charts16.py: series and charts of study #16, computed with the frozen P016c functions (study016c.py, same folder).

    python3 code/charts16.py <output folder>

Reads data/quarter_age_size.csv (quarter x age class x size group aggregates of the EXACT quarter-start full-chain cohort files, blocks 0-979,718; agg16.py) and data/results016c-q.json
(frozen P016c code run unchanged on them: correction record of Dec 13, 2026; v1 output kept in data/v1-proxy/). Yearly series = mean of the year's quarters, exactly as P016c defines its windows (2026: Q1-Q4 to Dec 11,
last quarter scaled to the same end as its spends: see LAST_TS; descriptive). Writes series.json, yearly.csv and five charts (file theme). The page uses
page_svg() for the same charts with the site's colour variables. Standard library only; reproducible.
"""
import csv, importlib.util, json, math, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
spec = importlib.util.spec_from_file_location('s16', os.path.join(HERE, 'study016c.py')); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
sys.path.insert(0, HERE); import agg16  # noqa: E402  quarter-level aggregate loader (the published data)
# Version 2.1 (Dec 13, 2026): the frozen END_TS (Dec 6, start of the last 1,000-block bin) scaled the last quarter's spends,
# which run to block 979,718, by too short an exposure. The descriptive series here use the time of block 979,624
# (2026-12-11T01:44:32Z, the latest block at or before 979,718 whose time we verified on two explorers); block 979,718 itself
# was mined between then and 20:05Z the same day, so this overstates the last quarter's rate by at most about 1%.
# The frozen test output (data/results016c-q.json) is not affected: its test windows end in 2025.
LAST_TS = 1796953472
S.END_TS = LAST_TS
# Colours from tools/chart_palette.py (December 20, 2026): `a` is the one highlighted series (orange, a Bitcoin-side
# quantity); `g1` and `g2` are grey context series; `e0`..`e2` are three periods in one orange from light to dark, because
# they are ordered (on the page the same orange at three strengths, `op`). Black is for text only; blue is kept for
# outside currencies, and this study has none.
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', line='#d0d7de', a='#c2571a', g1='#59636e', g2='#9aa3ad',
                       e0='#f0c9ae', e1='#dc8a55', e2='#8a3a0e', op={}),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', line='var(--line)', a='var(--btc)', g1='var(--ink2)', g2='var(--ink3)',
                       e0='var(--btc)', e1='var(--btc)', e2='var(--btc)', op={'e0': 0.3, 'e1': 0.6, 'g2': 0.7})}
F = 'font-family="Inter, system-ui, sans-serif"'
FOOT = 'Existing coins only; coins, not people. Source: The Economic Node.'
YEARS = list(range(2012, 2027))
AGE_LAB = {'<1q': 'under 3 months', '2-3q': '3–12 months', '1-2y': '1–2 years', '2-4y': '2–4 years', '4-8y': '4–8 years', '8y+': '8+ years'}


def series():
    rows = agg16.load_agg(os.path.join(DATA, 'quarter_age_size.csv')); allq = sorted(rows)
    base = [q for q in allq if 2013 <= q[0] <= 2016]
    out = {}
    for w, wn in ((1, 'value'), (0, 'count')):
        for sizes, sn in ((None, 'all'), ({'small'}, 'small'), ({'mid'}, 'mid'), ({'large'}, 'large')):
            T = S.tabulate(rows, S.BANDS['primary6'], 3, sizes); H, MIX = S.base_params(T, S.BANDS['primary6'], base, w)
            yr = {}
            for y in YEARS:
                qs = [q for q in allq if q[0] == y and S.qfrac(*q) > 0]
                v = S.window(S.quarter_vals(T, S.BANDS['primary6'], w, H, MIX, qs)); yr[y] = dict(zip('AMFR', v))
            out[f'{wn}_{sn}'] = yr
    # age mix of the value stock (share of sats by age band, mean over the year's quarters) and hazards by era
    T = S.tabulate(rows, S.BANDS['primary6'], 3); labs = [b[0] for b in S.BANDS['primary6']]
    mix = {}
    for y in YEARS:
        qs = [q for q in allq if q[0] == y]
        mix[y] = {b: statistics.fmean(T[q][b][1] / sum(T[q][x][1] for x in labs) for q in qs) for b in labs}
    out['value_mix'] = mix
    haz = {}
    for era, (a, z) in (('2013–16', (2013, 2016)), ('2017–21', (2017, 2021)), ('2022–25', (2022, 2025))):
        qs = [q for q in allq if a <= q[0] <= z]
        haz[era] = {b: (4 * sum(T[q][b][3] for q in qs) / st if (st := sum(T[q][b][1] for q in qs)) else 0.0) for b in labs}
    out['value_hazard_by_era'] = haz
    return out


def frame(W, H, th, title, sub, bare):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"' + ('' if bare else ' aria-labelledby="t d"') + '>']
    if not bare: s.append(f'<title id="t">{title}</title><desc id="d">%%DESC%%</desc>')
    if th['bg']: s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="34" {F} font-size="22" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="60" {F} font-size="16" fill="{th["muted"]}">{sub}</text>')
    return s


def close(s, W, H, th, bare, desc):
    if not bare: s.append(f'<text x="16" y="{H - 10}" {F} font-size="12" fill="{th["muted"]}">{FOOT}</text>')
    s.append('</svg>'); return '\n'.join(s).replace('%%DESC%%', desc) + '\n'


def legend(s, th, x, y, items, dash=()):
    for i, (col, lab) in enumerate(items):
        d = ' stroke-dasharray="6 4"' if i in dash else ''
        s.append(f'<line x1="{x}" y1="{y - 5}" x2="{x + 22}" y2="{y - 5}" stroke="{th[col]}" stroke-opacity="{th["op"].get(col, 1)}" stroke-width="3"{d}/><text x="{x + 28}" y="{y}" {F} font-size="14" fill="{th["ink"]}">{lab}</text>')
        x += 40 + 7.6 * len(lab)


def xaxis(s, th, x, bot, W, years=(2012, 2014, 2016, 2018, 2020, 2022, 2024, 2026)):
    for y in years:
        s.append(f'<text x="{x(y):.1f}" y="{bot + 20}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{y}</text>')


def lines_svg(d, th, W=600, bare=False, desc=''):
    """C1 line chart: actual value velocity, what ageing alone predicts, and velocity at a fixed age mix."""
    T = 0 if bare else 76; H = T + 360 + (0 if bare else 26)
    s = frame(W, H, th, 'Coins are spent less, partly because they got older', 'Times a year the value of existing coins is spent', bare)
    v = d['value_all']; top, bot, L, R = T + 50, T + 300, 46, W - 20
    x = lambda y: L + (R - L) * (y - 2012) / 15; yv = lambda z: bot - (bot - top) * z / 2.6
    legend(s, th, 16, T + 22, [('a', 'Actual'), ('g1', 'Ages only'), ('g2', 'Ages as in 2013–16')], dash=(1,))
    for g in (0, 0.5, 1, 1.5, 2, 2.5):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}" stroke-width="{1 if g else 1.5}"/>')
        s.append(f'<text x="{L - 8}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g:g}</text>')
    for a, z, lab in ((2016, 2017.99, '2016–17'), (2023, 2025.99, '2023–25')):
        s.append(f'<rect x="{x(a):.1f}" y="{top}" width="{x(z) - x(a):.1f}" height="{bot - top}" fill="{th["muted"]}" fill-opacity="0.09"/>')
        s.append(f'<text x="{(x(a) + x(z)) / 2:.1f}" y="{top - 6}" {F} font-size="12" text-anchor="middle" fill="{th["muted"]}">{lab}</text>')
    for k, col, dash, sw in (('F', 'g2', '', 2), ('M', 'g1', ' stroke-dasharray="6 4"', 3), ('A', 'a', '', 3.5)):
        pts = ' '.join(f'{x(y + .5):.1f},{yv(v[y][k]):.1f}' for y in YEARS if y < 2026)
        s.append(f'<polyline points="{pts}" fill="none" stroke="{th[col]}" stroke-opacity="{th["op"].get(col, 1)}" stroke-width="{sw}"{dash}/>')
        s.append(f'<circle cx="{x(2026.5):.1f}" cy="{yv(v[2026][k]):.1f}" r="4.5" fill="{th["bg"] or "var(--bg)"}" stroke="{th[col]}" stroke-width="2"/>')
    xaxis(s, th, lambda y: x(y + .5), bot, W)
    s.append(f'<text x="16" y="{bot + 44}" {F} font-size="13" fill="{th["muted"]}">{'Hollow dots: 2026 to December 11, a part year. Shaded: the years the test compared.' if W >= 560 else 'Hollow: 2026, a part year. Shaded: years compared.'}</text>')
    return close(s, W, H, th, bare, desc)


def mix_svg(d, th, W=600, bare=False, desc=''):
    """C2 stacked area: share of the existing coins' value by age."""
    T = 0 if bare else 76; H = T + 360 + (0 if bare else 26)
    s = frame(W, H, th, 'The coins got older', 'Share of all coin value, by how long the coins have sat unspent', bare)
    m = d['value_mix']; labs = list(AGE_LAB); top, bot, L, R = T + 40, T + 300, 46, W - (130 if W >= 500 else 96)
    x = lambda y: L + (R - L) * (y - 2012) / 14; yv = lambda z: bot - (bot - top) * z
    # six ages in one orange, youngest lightest (chart_palette.ordered(6)); on the page the same orange at six strengths
    cols = ['#f0c9ae', '#e6a67c', '#dc8a55', '#c2571a', '#a2470f', '#8a3a0e'] if th['bg'] else ['var(--btc)'] * 6
    ops = [0.18, 0.34, 0.5, 0.66, 0.83, 1] if not th['bg'] else [1] * 6
    cum = {y: 0.0 for y in YEARS}; mids = []
    for i, b in enumerate(labs):
        lo = [(y, cum[y]) for y in YEARS]; hi = [(y, cum[y] + m[y][b]) for y in YEARS]
        pts = ' '.join(f'{x(y):.1f},{yv(z):.1f}' for y, z in hi) + ' ' + ' '.join(f'{x(y):.1f},{yv(z):.1f}' for y, z in reversed(lo))
        s.append(f'<polygon points="{pts}" fill="{cols[i]}" fill-opacity="{ops[i]}" stroke="{th["bg"] or "var(--bg)"}" stroke-width="0.8"/>')
        mids.append([yv(cum[2026] + m[2026][b] / 2), f'{AGE_LAB[b]} {m[2026][b] * 100:.0f}%'])
        for y in YEARS: cum[y] += m[y][b]
    mids.sort(); last = top - 20
    for it in mids:
        it[0] = max(it[0], last + 15); last = it[0]
    over = last - (bot - 4)
    if over > 0:
        for it in mids: it[0] -= over
    for yy, t in mids:
        if W < 500: t = t.replace(' months', 'm').replace(' years', 'y')
        s.append(f'<text x="{R + 6}" y="{yy + 4:.1f}" {F} font-size="12" fill="{th["ink"]}">{t}</text>')
    for g in (0, .25, .5, .75, 1):
        s.append(f'<text x="{L - 8}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g * 100:.0f}%</text>')
    xaxis(s, th, x, bot, W)
    old = lambda y: (m[y]['4-8y'] + m[y]['8y+']) * 100
    s.append(f'<text x="16" y="{bot + 44}" {F} font-size="13" fill="{th["muted"]}">{f'Coins 4+ years old: {old(2016):.0f}% of value in 2016, {old(2025):.0f}% in 2025. Labels: 2026.' if W >= 560 else f'4+ years old: {old(2016):.0f}% (2016), {old(2025):.0f}% (2025).'}</text>')
    return close(s, W, H, th, bare, desc)


def spec_svg(d, r, th, W=600, bare=False, desc=''):
    """C3 range/dot chart: share of the fall explained by ageing, by age-band definition (3 base periods each)."""
    T = 0 if bare else 76; H = T + 300 + (0 if bare else 26)
    s = frame(W, H, th, 'How you group coins by age changes the answer', 'Share of the 2016–17 to 2023–25 fall that older coins alone explain', bare)
    sp = r['sensitivity']['specs']; L, R = (200 if W >= 500 else 16), W - 30
    x = lambda v: L + (R - L) * v / 1.0
    rows = [('primary6', 'First 3 months separate'), ('alt6', 'First 6 months separate'), ('coarse5', 'Under 1 year combined')]
    y0 = T + 50
    for g in (0, .25, .5, .75, 1):
        s.append(f'<line x1="{x(g):.1f}" y1="{y0 - 12}" x2="{x(g):.1f}" y2="{y0 + 3 * 62 - 20}" stroke="{th["line"]}" stroke-width="{2 if g == .5 else 1}"' + (' stroke-dasharray="5 4"' if g == .5 else '') + '/>')
        s.append(f'<text x="{x(g):.1f}" y="{y0 + 3 * 62}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{g * 100:.0f}%</text>')
    s.append(f'<text x="{x(.5) + 6:.1f}" y="{y0 - 18}" {F} font-size="12" fill="{th["muted"]}">half</text>')
    for i, (k, lab) in enumerate(rows):
        yy = y0 + i * 62 + (0 if W >= 500 else 18)
        vals = [g['share_accounted'] for g in sp if g['bands'] == k]
        col = th['a'] if k == 'primary6' else th['g1']
        if W >= 500: s.append(f'<text x="16" y="{yy + 5}" {F} font-size="14" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        else: s.append(f'<text x="16" y="{yy - 14}" {F} font-size="13" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        if k == 'primary6':
            lo, hi = r['H1']['ci95']
            s.append(f'<line x1="{x(lo):.1f}" y1="{yy}" x2="{x(hi):.1f}" y2="{yy}" stroke="{col}" stroke-width="8" stroke-opacity="0.3" stroke-linecap="round"/>')
        s.append(f'<line x1="{x(min(vals)):.1f}" y1="{yy}" x2="{x(max(vals)):.1f}" y2="{yy}" stroke="{col}" stroke-width="3"/>')
        for v in vals: s.append(f'<circle cx="{x(v):.1f}" cy="{yy}" r="5" fill="{col}"/>')
        s.append(f'<text x="{x(max(vals)) + 10:.1f}" y="{yy + 5}" {F} font-size="13" fill="{th["ink"]}">{min(vals) * 100:.0f}–{max(vals) * 100:.0f}%</text>')
    s.append(f'<text x="16" y="{y0 + 3 * 62 + 26}" {F} font-size="13" fill="{th["muted"]}">Dots: three starting periods. Shaded: 95% interval, main grouping.</text>')
    return close(s, W, H, th, bare, desc)


def count_svg(d, th, W=600, bare=False, desc=''):
    """C4 line chart around zero: count residual (actual minus ageing alone) by coin size, by year."""
    T = 0 if bare else 76; H = T + 360 + (0 if bare else 26)
    s = frame(W, H, th, 'Small coins are spent more often than they used to be', 'Coins spent per year per coin held, against coins of the same age in 2013–16', bare)
    top, bot, L, R = T + 50, T + 300, 50, W - 20
    x = lambda y: L + (R - L) * (y - 2014) / 13; yv = lambda z: top + (bot - top) * (0.5 - z) / 0.9
    legend(s, th, 16, T + 22, [('a', 'Under 0.01 BTC'), ('g1', '0.01–1 BTC'), ('g2', '1 BTC or more')])
    for g in (-0.4, -0.2, 0, 0.2, 0.4):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}" stroke-width="{2 if g == 0 else 1}"/>')
        s.append(f'<text x="{L - 8}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g:+.1f}' .replace('+0.0', '0') + '</text>')
    for k, col, sw in (('count_large', 'g2', 2), ('count_mid', 'g1', 2.5), ('count_small', 'a', 3.5)):
        v = d[k]; pts = ' '.join(f'{x(y + .5):.1f},{yv(max(-.4, min(.5, v[y]["R"]))):.1f}' for y in YEARS if 2014 <= y < 2026)
        s.append(f'<polyline points="{pts}" fill="none" stroke="{th[col]}" stroke-opacity="{th["op"].get(col, 1)}" stroke-width="{sw}"/>')
        s.append(f'<circle cx="{x(2026.5):.1f}" cy="{yv(max(-.4, min(.5, v[2026]["R"]))):.1f}" r="4.5" fill="{th["bg"] or "var(--bg)"}" stroke="{th[col]}" stroke-width="2"/>')
    xaxis(s, th, lambda y: x(y + .5), bot, W, (2014, 2016, 2018, 2020, 2022, 2024, 2026))
    s.append(f'<text x="16" y="{bot + 44}" {F} font-size="13" fill="{th["muted"]}">{'Above zero: coins of that size and age spent more often than in 2013–16. Hollow: 2026.' if W >= 560 else 'Above zero: spent more often than in 2013–16.'}</text>')
    return close(s, W, H, th, bare, desc)


def hazard_svg(d, th, W=600, bare=False, desc=''):
    """C5 slope-by-age chart (log y): yearly spending rate by coin age, three eras."""
    T = 0 if bare else 76; H = T + 360 + (0 if bare else 26)
    s = frame(W, H, th, 'Old coins are spent more than before, but far less than young ones', 'Share of bitcoin spent each year, by the age of its coin, in three periods', bare)
    hz = d['value_hazard_by_era']; labs = list(AGE_LAB); top, bot, L, R = T + 50, T + 290, 100, W - 50
    a, b = math.log10(0.005), math.log10(5)
    yv = lambda z: bot - (bot - top) * (math.log10(max(z, 0.005)) - a) / (b - a); x = lambda i: L + (R - L) * i / 5
    legend(s, th, 16, T + 22, [('e0', '2013–16'), ('e1', '2017–21'), ('e2', '2022–25')])
    for g in (0.01, 0.1, 1):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}"/>')
        s.append(f'<text x="{L - 8}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g * 100:g}%</text>')
    for era, col in (('2013–16', 'e0'), ('2017–21', 'e1'), ('2022–25', 'e2')):
        pts = [(i, hz[era][bb]) for i, bb in enumerate(labs) if hz[era][bb] > 0 and not (era == '2013–16' and bb == '8y+')]
        s.append(f'<polyline points="{" ".join(f"{x(i):.1f},{yv(z):.1f}" for i, z in pts)}" fill="none" stroke="{th[col]}" stroke-opacity="{th["op"].get(col, 1)}" stroke-width="3"/>')
        for i, z in pts: s.append(f'<circle cx="{x(i):.1f}" cy="{yv(z):.1f}" r="4" fill="{th["bg"] or "var(--bg)"}"/><circle cx="{x(i):.1f}" cy="{yv(z):.1f}" r="4" fill="{th[col]}" fill-opacity="{th["op"].get(col, 1)}"/>')
    for i, bb in enumerate(labs):
        t = AGE_LAB[bb] if W >= 560 else AGE_LAB[bb].replace(' months', 'm').replace(' years', 'y')
        s.append(f'<text x="{x(i):.1f}" y="{bot + 20}" {F} font-size="12" text-anchor="middle" fill="{th["muted"]}">{t}</text>')
    s.append(f'<text x="16" y="{bot + 44}" {F} font-size="13" fill="{th["muted"]}">{f'Coins 4–8 years old: {hz["2013–16"]["4-8y"] * 100:.0f}% of their value spent a year in 2013–16, {hz["2022–25"]["4-8y"] * 100:.0f}% in 2022–25.' if W >= 560 else f'4–8 years old: {hz["2013–16"]["4-8y"] * 100:.0f}% a year (2013–16), {hz["2022–25"]["4-8y"] * 100:.0f}% (2022–25).'}</text>')
    return close(s, W, H, th, bare, desc)


def descs(d, r):
    v = d['value_all']; c = d
    return {
        'lines': f'Line chart, 2012 to 2026, of bitcoin spent in a year for every bitcoin that already existed. It fell from {statistics.fmean(v[y]["A"] for y in (2016, 2017)):.2f} a year in 2016-17 to {statistics.fmean(v[y]["A"] for y in (2023, 2024, 2025)):.2f} in 2023-25. The dashed line, what the aging of coins alone predicts from 2013-16 spending rates by age, falls to {statistics.fmean(v[y]["M"] for y in (2023, 2024, 2025)):.2f}. With coin ages held at their 2013-16 mix, it ranges from {min(v[y]["F"] for y in range(2014, 2026)):.2f} to {max(v[y]["F"] for y in range(2014, 2026)):.2f} over 2014-25. Window figures are averages of quarterly rates scaled to a year; 2026 to December 11 is a part year.',
        'mix': f'Stacked area chart of the share of all bitcoin that already existed, by how long its coins had gone unspent, 2012 to 2026. Coins unspent for 4 or more years held {(d["value_mix"][2016]["4-8y"] + d["value_mix"][2016]["8y+"]) * 100:.0f}% of the bitcoin in 2016 and {(d["value_mix"][2025]["4-8y"] + d["value_mix"][2025]["8y+"]) * 100:.0f}% in 2025.',
        'spec': 'Dot chart of how much of the fall in bitcoin spent each year (as a share of the bitcoin that already existed) older coins alone explain, in 27 runs with three ways of grouping coins by age and three starting periods: ' + '; '.join(f"{min(g['share_accounted'] for g in r['sensitivity']['specs'] if g['bands'] == k) * 100:.0f} to {max(g['share_accounted'] for g in r['sensitivity']['specs'] if g['bands'] == k) * 100:.0f}% {lab}" for k, lab in (('primary6', 'with the first three months separate'), ('alt6', 'with the first six months separate (other age boundaries also moved)'), ('coarse5', 'with all coins under a year together'))) + '. The dashed line marks half.',
        'count': f'Line chart, 2014 to 2026, of how many more times a year each coin was spent than coins of the same age in 2013-16, by coin size: coins under 0.01 bitcoin sit above zero from 2018 (+{r["H3"]["by_size"]["small"]["late_R"]:.2f} a year per coin in 2023-25); coins of 0.01 to 1 bitcoin and of 1 bitcoin or more peak in 2017 and sit near or below zero from 2022.',
        'hazard': f'Line chart, on a scale that jumps by ten at each gridline, of the share of value spent in a year, by how long coins had gone unspent, in three periods. Young coins are spent about as often in each period; coins unspent for 4 to 8 years rose from {d["value_hazard_by_era"]["2013–16"]["4-8y"] * 100:.0f}% a year in 2013-16 to {d["value_hazard_by_era"]["2022–25"]["4-8y"] * 100:.0f}% in 2022-25.'}


CHARTS = {'lines': lines_svg, 'mix': mix_svg, 'spec': spec_svg, 'count': count_svg, 'hazard': hazard_svg}
_cache = {}
SERIES_PATH = [os.path.join(HERE, '..', 'outputs', 'series.json')]   # main() points this at the series it just wrote


def get():
    if not _cache:
        p = SERIES_PATH[0]
        _cache['d'] = {k: ({int(y): v for y, v in val.items()} if k not in ('value_hazard_by_era',) else val) for k, val in json.load(open(p)).items()}
        _cache['r'] = json.load(open(os.path.join(DATA, 'results016c-q.json')))
    return _cache['d'], _cache['r']


def draw(name, th, W, bare):
    d, r = get(); fn = CHARTS[name]; ds = descs(d, r)[name]
    return fn(d, r, th, W=W, bare=bare, desc=ds) if name == 'spec' else fn(d, th, W=W, bare=bare, desc=ds)


def page_svg(name, W, cls):
    return draw(name, THEMES['page'], W, True).replace('<svg ', f'<svg class="{cls}" ', 1)


def main(out):
    os.makedirs(out, exist_ok=True)
    d = series()
    json.dump({k: ({str(y): v for y, v in val.items()}) for k, val in d.items()}, open(os.path.join(out, 'series.json'), 'w'), indent=1, sort_keys=True)
    with open(os.path.join(out, 'yearly.csv'), 'w', newline='') as f:
        c = csv.writer(f, lineterminator='\n'); c.writerow(['series', 'year', 'actual', 'ageing_alone', 'fixed_age_mix', 'residual'])
        for k in ('value_all', 'count_all', 'count_small', 'count_mid', 'count_large', 'value_small', 'value_mid', 'value_large'):
            for y in YEARS: c.writerow([k, y] + [f'{d[k][y][z]:.4f}' for z in 'AMFR'])
    _cache.clear(); SERIES_PATH[0] = os.path.join(out, 'series.json')
    for name in CHARTS:
        open(os.path.join(out, name + '.svg'), 'w').write(draw(name, THEMES['file'], 600, False))


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
