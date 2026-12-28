#!/usr/bin/env python3
"""Rebuild every published table and chart of the study "The six-block habit faded to a seventh of its size".

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/resultsf17.json, the output of the frozen analysis code/studyf17.py exactly as the confirmation run
   wrote it (every coin spend outside the 1-in-100 discovery sample, January 2015 to November 2026).
2. Writes years.csv (excess at ages 6-7 by year under the three baselines, with placebo depths), monthly.csv (the
   monthly series under the deciding baseline) and tests.csv (H1, H2, H2b, H3).
3. Draws bars.svg (key chart since version 1.1: the yearly extra as plain bars, with the 2015-18 and 2022-25
   averages of the same yearly values), years.svg (page-only: the yearly excess with its intervals, the second baseline
   and the +-5 point line), monthly.svg (the month-by-month series) and bands.svg (largest coins against mid-size
   coins, 2015-18). page_svg() draws the versions the article shows, from the same functions.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node.'
m = lambda s: s.replace('-', '\u2212')


def load():
    return json.load(open(os.path.join(DATA, 'resultsf17.json'), encoding='utf-8'))


def head(s, W, H, title, desc, th, bare, ids):
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
             + ('' if bare else f' aria-labelledby="{ids[0]} {ids[1]}"') + '>'
             + ('' if bare else f'<title id="{ids[0]}">{title}</title><desc id="{ids[1]}">{desc}</desc>'))
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')


def titles(s, title, sub, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {FONT} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(60)}" {FONT} font-size="{z(14)}" fill="{th["muted"]}">{sub}</text>')


def foot(s, H, note, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{note}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def interval_svg(title, sub, panels, W=600, desc='', theme='file', scale=1.0, bare=False, note='', vmin=-20, vmax=10, unit='%'):
    """Dot-and-interval panels: panels [(panel title, band or None, line or None, rows)], rows [(label, est, lo, hi, text, highlight)].
    band = (a, b) shades the zone counted as 'small'; line = a dashed decision line."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    RH = z(56); PT = z(34)
    T = (0 if bare else z(84)) + z(6)
    H = T + sum(PT + len(p[3]) * RH for p in panels) + z(36) + (0 if bare else z(26))
    L, R = 16, z(24)
    x = lambda v: L + (W - L - R) * (min(max(v, vmin), vmax) - vmin) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('ti', 'di')); titles(s, title, sub, th, z, bare)
    y0 = T
    step = 10 if vmax - vmin > 20 else 1
    for ptitle, band, line, rows in panels:
        s.append(f'<text x="{L}" y="{y0 + z(20)}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{ptitle}</text>')
        top, bot = y0 + PT, y0 + PT + len(rows) * RH
        if band:
            s.append(f'<rect x="{x(band[0]):.1f}" y="{top}" width="{x(band[1]) - x(band[0]):.1f}" height="{bot - top}" fill="{th["grid"]}" fill-opacity="0.12"/>')
        g = math.ceil(vmin / step) * step
        while g <= vmax:
            s.append(f'<line x1="{x(g):.1f}" x2="{x(g):.1f}" y1="{top}" y2="{bot}" stroke="{th["grid"]}" stroke-opacity="{0.9 if g == 0 else 0.3}" stroke-width="1"/>')
            g += step
        if line is not None:
            s.append(f'<line x1="{x(line):.1f}" x2="{x(line):.1f}" y1="{top}" y2="{bot}" stroke="{th["grid"]}" stroke-opacity="0.9" stroke-width="1.5" stroke-dasharray="4 3"/>')
        for i, (lab, p, lo, hi, txt, hiv) in enumerate(rows):
            ty = top + i * RH + z(16); cy = ty + z(22)
            s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(14)}" fill="{th["ink"]}"><tspan font-weight="650">{lab}:</tspan> {txt}</text>')
            col = th['c0' if hiv else 'c1']; op = '' if hiv else ' opacity="0.75"'
            s.append(f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{cy}" y2="{cy}" stroke="{col}" stroke-width="{max(2, z(3))}" stroke-linecap="round"{op}/>')
            s.append(f'<circle cx="{x(p):.1f}" cy="{cy}" r="{z(6)}" fill="{col}" stroke="{th["bg"] or "none"}" stroke-width="2"{op}/>')
        y0 = bot
    g = math.ceil(vmin / step) * step
    while g <= vmax:
        anc = 'start' if g == vmin else 'end' if g == vmax else 'middle'
        s.append(f'<text x="{x(g):.1f}" y="{y0 + z(20)}" text-anchor="{anc}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{m(f"{g:+d}{unit}").replace("+0", "0")}</text>')
        g += step
    return foot(s, H, note or '2015 to December 13, 2026. Lines: 95% intervals. ' + SRC, th, z, bare)




def years_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', S=5):
    """Vertical dot-and-interval by year: rows [(year, b1, lo, hi, b2, tested_role)]; shaded band +-S."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(16); PH = z(230); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(40), z(16); n = len(rows); slot = (W - L - R) / n; vmin, vmax = -5, 35
    y = lambda v: T + PH * (vmax - max(min(v, vmax), vmin)) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('ty', 'dy')); titles(s, title, sub, th, z, bare)
    s.append(f'<rect x="{L}" y="{y(S):.1f}" width="{W - L - R}" height="{y(-S) - y(S):.1f}" fill="{th["grid"]}" fill-opacity="0.08"/>')
    for gv in (0, 10, 20, 30):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.7 if gv == 0 else 0.25}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:+d}</text>'.replace('+0<', '0<'))
    s.append(f'<text x="{W - R - 4}" y="{y(S) - z(5):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">shaded: within \u00b1{S} points</text>')
    for i, (yr, v, lo, hi, v2, role) in enumerate(rows):
        cx = L + slot * (i + 0.5)
        col = th['c0'] if role else th['c1']
        if lo is not None:
            s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{y(hi):.1f}" y2="{y(lo):.1f}" stroke="{col}" stroke-width="{max(2, z(2.5))}" stroke-linecap="round"/>')
        s.append(f'<circle cx="{cx:.1f}" cy="{y(v):.1f}" r="{z(5)}" fill="{col}"/>')
        s.append(f'<circle cx="{cx:.1f}" cy="{y(v2):.1f}" r="{z(4)}" fill="none" stroke="{th["ink"]}" stroke-width="1.2" stroke-opacity="0.7"/>')
        if n <= 8 or i % 2 == 1:
            s.append(f'<text x="{cx:.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{yr}</text>')
    return foot(s, H, note or 'Dots: W (bunching vs the average comparison age; decides the fading tests), 95% interval; rings: second baseline. The existence test uses D, in the results table. ' + SRC, th, z, bare)


def line_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', mark=None, S=5):
    """Monthly series: rows [(month 'YYYY-MM', value)]."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(16); PH = z(200); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(40), z(10); n = len(rows); vmin, vmax = -10, 45
    x = lambda i: L + (W - L - R) * i / (n - 1)
    y = lambda v: T + PH * (vmax - max(min(v, vmax), vmin)) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('tl', 'dl')); titles(s, title, sub, th, z, bare)
    if S: s.append(f'<rect x="{L}" y="{y(S):.1f}" width="{W - L - R}" height="{y(-S) - y(S):.1f}" fill="{th["grid"]}" fill-opacity="0.08"/>')
    for gv in (0, 20, 40):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.7 if gv == 0 else 0.25}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:+d}</text>'.replace('+0<', '0<'))
    s.append('<polyline points="' + ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, (_, v) in enumerate(rows)) + f'" fill="none" stroke="{th["c0"]}" stroke-width="{max(1.5, z(1.8))}"/>')
    for i, (mo, _) in enumerate(rows):
        if mo.endswith('-01') and int(mo[:4]) % 2 == 1:
            s.append(f'<text x="{x(i):.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{mo[:4]}</text>')
        if mo == mark:
            s.append(f'<line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{T}" y2="{T + PH}" stroke="{th["ink"]}" stroke-opacity="0.6" stroke-dasharray="4 3"/>')
            s.append(f'<text x="{x(i) + 5:.1f}" y="{T + z(12)}" {FONT} font-size="{z(12)}" fill="{th["ink"]}">best single break: {mo}</text>')
    return foot(s, H, note or 'Points above the placebo depths, deciding baseline. Descriptive. ' + SRC, th, z, bare)

GREY = '#9aa3ad'   # tools/chart_palette.py GREY: years shown for context, not compared
BARS_T = ('By 2025, Bitcoin spending hardly rose at the one-hour mark, unlike in 2015',
          'How much coin spending stood out about an hour after arriving, compared with a little sooner or later, by year')
BARS_READ = ('How to read: taller bars mean spending stood out more about an hour after coins arrived. '
             'At 0, it stood out no more than at other nearby ages. Bars: percentage points. Orange: the years compared.')
BARS_NOTE = 'Bitcoin, 2015 to 2025. This counts coins, not people or waits. Source: theeconomicnode.com'


def wrap(text, n):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + ([cur] if cur else [])


def bars_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, read=BARS_READ, note=BARS_NOTE):
    """Plain yearly bars (key chart, version 1.1): rows [(year, value, compared)]. Compared years are orange, the years
    between them grey. Under the first and the last run of compared years, a rule and the average of those yearly
    values. No intervals and no second baseline here: years.svg carries them."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    tl, sl = ([], []) if bare else (wrap(title, 43), wrap(sub, 71))
    T = (0 if bare else 34 + 27 * (len(tl) - 1) + 26 + 18 * (len(sl) - 1) + 14) + z(24)
    PH = z(200); L, R = z(40), z(16); n = len(rows); slot = (W - L - R) / n; bw = slot * 0.62; vmax = 35
    y = lambda v: T + PH * (vmax - v) / vmax
    rl, nl = ([], []) if bare else (wrap(read, 80), wrap(note, 92))
    H = T + PH + z(62) + (0 if bare else 26 + 18 * len(rl) + 17 * len(nl))
    s = []; head(s, W, H, title, desc, th, bare, ('tb', 'db'))
    for i, l in enumerate(tl):
        s.append(f'<text x="16" y="{34 + 27 * i}" {FONT} font-size="22" font-weight="650" fill="{th["ink"]}">{l}</text>')
    for i, l in enumerate(sl):
        s.append(f'<text x="16" y="{34 + 27 * (len(tl) - 1) + 26 + 18 * i}" {FONT} font-size="14" fill="{th["muted"]}">{l}</text>')
    for gv in (0, 10, 20, 30):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.7 if gv == 0 else 0.25}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:+d}</text>'.replace('+0<', '0<'))
    grey = f'fill="{GREY}"' if th['bg'] else 'fill="currentColor" fill-opacity="0.35"'
    for i, (yr, v, cmp_) in enumerate(rows):
        x0 = L + slot * i + (slot - bw) / 2; cx = L + slot * (i + 0.5)
        s.append(f'<rect x="{x0:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{y(0) - y(v):.1f}" ' + (f'fill="{th["c0"]}"' if cmp_ else grey) + '/>')
        s.append(f'<text x="{cx:.1f}" y="{y(v) - z(6):.1f}" text-anchor="middle" {FONT} font-size="{z(13)}" font-weight="600" fill="{th["ink"]}">{m(f"{v:+.0f}")}</text>')
        if slot >= 40 or i % 2 == 0:
            s.append(f'<text x="{cx:.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{yr}</text>')
    runs, cur = [], []
    for i, (yr, v, cmp_) in enumerate(rows):
        if cmp_: cur.append((i, yr, v))
        elif cur: runs.append(cur); cur = []
    if cur: runs.append(cur)
    for run in (runs[0], runs[-1]) if len(runs) > 1 else runs:
        a, b = L + slot * run[0][0] + 4, L + slot * (run[-1][0] + 1) - 4
        avg = sum(v for _, _, v in run) / len(run)
        s.append(f'<line x1="{a:.1f}" x2="{b:.1f}" y1="{T + PH + z(30)}" y2="{T + PH + z(30)}" stroke="{th["ink"]}" stroke-opacity="0.8" stroke-width="1.5"/>')
        s.append(f'<text x="{(a + b) / 2:.1f}" y="{T + PH + z(48)}" text-anchor="middle" {FONT} font-size="{z(13)}" font-weight="600" fill="{th["ink"]}">'
                 f'{run[0][1]}–{str(run[-1][1])[2:]} average: {m(f"{avg:+.0f}")}</text>')
    y0 = T + PH + z(62) + 20
    for i, l in enumerate(rl):
        s.append(f'<text x="16" y="{y0 + 18 * i}" {FONT} font-size="14" fill="{th["ink"]}">{l}</text>')
    for i, l in enumerate(nl):
        s.append(f'<text x="16" y="{y0 + 18 * len(rl) + 4 + 17 * i}" {FONT} font-size="13" fill="{th["muted"]}">{l}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def bar_rows(r):
    """(year, W on the deciding baseline, compared?) for the full years 2015 to 2025; 2026 (January to November, not tested) stays on years.svg."""
    return [(y, v, role) for y, v, lo, hi, v2, role in year_rows(r) if y <= 2025]


def bars_desc(rows):
    e = [v for y, v, c in rows if c and y <= 2018]; l = [v for y, v, c in rows if c and y >= 2022]
    return ('How far spending of coins at about one hour old stood above the number expected, minus the average of the same figure for four other nearby ages, in percentage points, by year: '
            + '; '.join(f'{y} {v:+.1f}' for y, v, _ in rows) + f'. Average of the yearly values 2015 to 2018 {sum(e) / len(e):+.1f}; 2022 to 2025 {sum(l) / len(l):+.1f}.')


def page_svg(name, W, cls):
    """The chart as the article shows it: no title or footer (the page prints them), colours from the site's variables,
    larger lettering at phone width. page_svg('bars', 420, 'narrow')."""
    r = load()
    if name != 'bars':
        raise SystemExit('page_svg: only bars is drawn here')
    return bars_svg(*BARS_T, bar_rows(r), W=W, theme='page', scale=1.0 if W >= 500 else 1.15, bare=True).replace('<svg ', f'<svg class="{cls}" ', 1)


YEARS_T = ('Six-block bunching shrank to a seventh', 'Extra coin spends at six to seven blocks old, points above neighboring ages, by year')
MONTHLY_T = ('The monthly measure fell over several years', 'The same excess month by month, January 2015 to November 2026')
BANDS_T = ('Largest coins: less six-block bunching', 'Six-block excess, 1 BTC+ coins minus 100,000 to 10 million sat coins, 2015 to 2018')


def year_rows(r):
    out = []
    for y, d in sorted(r['years'].items()):
        b1, b2 = d['b1'], d['b2']; ci = b1.get('six_net_ci')
        role = y in ('2015', '2016', '2017', '2018', '2022', '2023', '2024', '2025')
        out.append((int(y), b1['six_net'], ci and ci['lo'], ci and ci['hi'], b2['six_net'], role))
    return out


def month_rows(r):
    return sorted(r['timing']['monthly_b1_six_net'].items())


def band_panels(r):
    h = r['H3']
    return [('Points (dashed: zero, no difference)', None, 0,
             [('Deciding baseline', h['diff_top_minus_mid'], h['ci']['lo'], h['ci']['hi'], m(f"{h['diff_top_minus_mid']:+.1f} points ({h['ci']['lo']:+.1f} to {h['ci']['hi']:+.1f})"), True),
              ('Second baseline (point only)', h['under_b2_reported']['diff_top_minus_mid'], h['under_b2_reported']['diff_top_minus_mid'], h['under_b2_reported']['diff_top_minus_mid'],
               m(f"{h['under_b2_reported']['diff_top_minus_mid']:+.1f} points"), False)])]


def main(out):
    os.makedirs(out, exist_ok=True)
    r = load()
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    t = w('years.csv'); t.writerow(['year', 'baseline', 'E67', 'E6', 'E7', 'P4', 'P9', 'P10', 'P11', 'W_six_net', 'W_ci_low', 'W_ci_high', 'D_six_minus_max_ci_low', 'D_six_minus_max_ci_high'])
    for y, d in sorted(r['years'].items()):
        for b in ('b1', 'b2', 'b3'):
            v = d.get(b, {}); pl = v.get('placebo', {}); ci = v.get('six_net_ci') or {}; mx = v.get('six_minus_max_ci') or {}
            f = lambda q: '' if q is None else f'{q:.4f}'
            t.writerow([y, b, f(v.get('E67')), f(v.get('E6')), f(v.get('E7'))] + [f(pl.get(k)) for k in ('4', '9', '10', '11')]
                       + [f(v.get('six_net')), f(ci.get('lo')), f(ci.get('hi')), f(mx.get('lo')), f(mx.get('hi'))])
    t = w('monthly.csv'); t.writerow(['month', 'W_six_net_b1'])
    for mo, v in month_rows(r):
        t.writerow([mo, f'{v:.4f}'])
    t = w('tests.csv'); t.writerow(['test', 'outcome', 'detail'])
    t.writerow(['H1', r['H1']['outcome'], 'years pass 2015-2018: ' + ','.join(str(x) for x in r['H1']['years_pass'])])
    t.writerow(['H2', r['H2']['outcome'], f"S={r['H2']['S']}; years inside 2022-2025: " + ','.join(str(x) for x in r['H2']['years_inside']) + f"; under B2: {r['H2']['under_b2_reported']['outcome']}"])
    h = r['H2b']; t.writerow(['H2b', h['outcome'], f"ratio {h['ratio']:.4f} ({h['ci']['lo']:.4f} to {h['ci']['hi']:.4f}); line {h['line']}; denominator {h['denominator_point']:.2f}, min replicate {h['denominator_min_replicate']:.2f}; under B2 ratio {r['H2b_under_b2_reported']['ratio']:.4f}"])
    h = r['H3']; t.writerow(['H3', h['outcome'], f"1 BTC+ minus 100k-10M sats {h['diff_top_minus_mid']:.3f} ({h['ci']['lo']:.3f} to {h['ci']['hi']:.3f}); inside S: {h['inside_S']}; under B2 {h['under_b2_reported']['diff_top_minus_mid']:.3f}"])
    t.writerow(['timing', 'descriptive', f"break month {r['timing']['break_month']}; Jan->Feb 2019 step {r['timing']['step_jan_feb_2019']:.3f}"])
    del t
    yr = year_rows(r)
    open(os.path.join(out, 'years.svg'), 'w', encoding='utf-8').write(years_svg(*YEARS_T, yr,
        desc='Points above the placebo depths by year (W on the deciding baseline, second baseline): ' + '; '.join(f'{y} {v:+.1f} ({v2:+.1f})' for y, v, lo, hi, v2, _ in yr) + '.'))
    br = bar_rows(r)
    open(os.path.join(out, 'bars.svg'), 'w', encoding='utf-8').write(bars_svg(*BARS_T, br, desc=bars_desc(br)))
    mr = month_rows(r)
    open(os.path.join(out, 'monthly.svg'), 'w', encoding='utf-8').write(line_svg(*MONTHLY_T, mr, mark=r['timing']['break_month'], S=0,
        desc=f"Monthly excess, deciding baseline, from {mr[0][1]:+.1f} in {mr[0][0]} to {mr[-1][1]:+.1f} in {mr[-1][0]}; best split into two levels at {r['timing']['break_month']}."))
    bp = band_panels(r)
    open(os.path.join(out, 'bands.svg'), 'w', encoding='utf-8').write(interval_svg(*BANDS_T, bp, vmin=-20, vmax=5, unit='', note='2015 to 2018 pooled. Line: 95% interval. ' + SRC,
        desc='; '.join(f'{lab} {txt}' for lab, _, _, _, txt, _ in bp[0][3]) + '.'))
    sys.path.insert(0, HERE)
    import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
    standalone.apply(out)
    print('outcomes:', r['H1']['outcome'], r['H2']['outcome'], r['H2b']['outcome'], r['H3']['outcome'])


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
