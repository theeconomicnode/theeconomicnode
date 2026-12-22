#!/usr/bin/env python3
"""Rebuild every published table and chart of the study "When Bitcoin fees rose, fewer coins were combined at a time".

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results154.json, the output of the frozen analysis code/study154.py exactly as the confirmation run
   wrote it (every transaction outside the 1-in-100 discovery sample, January 1, 2015 to December 13, 2026).
2. Writes tests.csv (the three tests set in advance, per era and pooled), robustness.csv (every robustness estimate),
   shares.csv (housekeeping shares of block space and fees by era) and breakeven.csv (descriptive break-even bands: input counts and shares within year x fee tercile x input type, with denominators).
3. Draws bars.svg (key chart: the change in coins gathered per merge and in the number of merges that went with twice
   the fee rate, 2020-22 and 2023-26, as plain bars), margins.svg (page-only: the same estimates for all three eras
   with their 95% intervals and the lines set in advance), shares.svg (merge-shaped transactions' share of room used and fees,
   narrow to wide count) and smallcoins.svg (page-only: the share of small coins in merges, per era and pooled).
   page_svg() draws the versions the article shows, from the same functions.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node.'
ERAS = (('2015_19', '2015–19'), ('2020_22', '2020–22'), ('2023_end', '2023–26'))
LN2 = math.log(2)

dbl = lambda e: 100 * (2 ** e - 1)            # elasticity -> percent change when fees double
ppd = lambda b: b * LN2                       # pp per log-fee unit -> pp per doubling of fees
m = lambda s: s.replace('-', '−')


def load():
    return json.load(open(os.path.join(DATA, 'results154.json'), encoding='utf-8'))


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


def range_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Range bars from lower to upper bound with a central tick: rows [(group, label, lower, central, upper)] in percent."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    RH = z(44); T = (0 if bare else z(84)) + z(10)
    groups = []
    for g, *_ in rows:
        if g not in groups:
            groups.append(g)
    H = T + len(groups) * z(30) + len(rows) * RH + z(36) + (0 if bare else z(26))
    L, R = z(96), z(30); vmax = 60
    x = lambda v: L + (W - L - R) * v / vmax
    s = []; head(s, W, H, title, desc, th, bare, ('tr', 'dr')); titles(s, title, sub, th, z, bare)
    y = T
    for g in groups:
        s.append(f'<text x="16" y="{y + z(20)}" {FONT} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{g}</text>')
        y += z(30)
        top = y
        sub_rows = [r for r in rows if r[0] == g]
        for v in range(0, vmax + 1, 10):
            s.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{top}" y2="{top + len(sub_rows) * RH}" stroke="{th["grid"]}" stroke-opacity="{0.6 if v == 0 else 0.25}" stroke-width="1"/>')
        for i, (_, lab, lo, mid, hi) in enumerate(sub_rows):
            cy = top + i * RH + RH / 2
            s.append(f'<text x="16" y="{cy + z(5):.1f}" {FONT} font-size="{z(14)}" fill="{th["ink"]}">{lab}</text>')
            s.append(f'<rect x="{x(lo):.1f}" y="{cy - z(9):.1f}" width="{x(hi) - x(lo):.1f}" height="{z(18)}" rx="3" fill="{th["c0" if g.startswith("Room") else "c1"]}" fill-opacity="0.55"/>')
            s.append(f'<line x1="{x(mid):.1f}" x2="{x(mid):.1f}" y1="{cy - z(12):.1f}" y2="{cy + z(12):.1f}" stroke="{th["ink"]}" stroke-width="2"/>')
            s.append(f'<text x="{x(hi) + 6:.1f}" y="{cy + z(5):.1f}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{lo:.0f}–{hi:.0f}%</text>')
        y = top + len(sub_rows) * RH
    for v in range(0, vmax + 1, 10):
        s.append(f'<text x="{x(v):.1f}" y="{y + z(20)}" text-anchor="middle" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{v}%</text>')
    return foot(s, H, note or 'Bar: narrow to wide count; line: a count in between. ' + SRC, th, z, bare)


GREY = '#9aa3ad'   # tools/chart_palette.py GREY: shown for comparison, not the point of the chart
BARS_T = ('Groups of coins combined into one were smaller on days with high Bitcoin fees',
          "How many coins were combined at a time, and how often, on days when Bitcoin's usual fee was double, since 2020")
BARS_READ = ('How to read: a merge is a transaction with three or more coins in and one coin out. '
             'Orange: coins gathered per merge. Gray: number of merges, only slightly lower.')
BARS_NOTE = 'Bitcoin, 2020 to December 13, 2026. This counts transactions, not people. Source: theeconomicnode.com'
BAR_ERAS = (('2020_22', '2020–22'), ('2023_end', '2023–26'))


def wrap(text, n):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + ([cur] if cur else [])


def bar_rows(r):
    """[(group, [(era label, percent change when the fee rate doubles)])] for the two eras from 2020: coins gathered
    per strict merge (H2, both eras tested) and number of strict merges (H1). 2015-19 and the intervals are on margins.svg."""
    E = r['estimates']
    return [('Coins gathered per merge', [(lab, dbl(E[k]['inputs_per_merge']['est'])) for k, lab in BAR_ERAS]),
            ('Number of merges', [(lab, dbl(E[k]['count']['est'])) for k, lab in BAR_ERAS])]


def bars_svg(title, sub, groups, W=600, desc='', theme='file', scale=1.0, bare=False, read=BARS_READ, note=BARS_NOTE):
    """Plain bars (key chart): groups [(group label, [(era label, percent)])]. Bars hang down from the zero line, so
    'fewer' reads downward, as the title says. The first group is orange, the second grey. No intervals and no decision
    lines here: margins.svg carries them."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    tl, sl = ([], []) if bare else (wrap(title, 43), wrap(sub, 71))
    PH = z(190); L, R = z(52), z(16); vmin = -12
    gw = (W - L - R) / len(groups)
    gl = [wrap(g, int(gw / (z(14) * 0.62))) for g, _ in groups]          # a group label wraps at phone width
    T = (0 if bare else 34 + 27 * (len(tl) - 1) + 26 + 18 * (len(sl) - 1) + 14) + z(58) + z(18) * (max(len(x) for x in gl) - 1)
    y = lambda v: T + PH * v / vmin
    rl, nl = ([], []) if bare else (wrap(read, 80), wrap(note, 92))
    H = T + PH + z(14) + (0 if bare else 26 + 18 * len(rl) + 17 * len(nl))
    s = []; head(s, W, H, title, desc, th, bare, ('tb', 'db'))
    for i, l in enumerate(tl):
        s.append(f'<text x="16" y="{34 + 27 * i}" {FONT} font-size="22" font-weight="650" fill="{th["ink"]}">{l}</text>')
    for i, l in enumerate(sl):
        s.append(f'<text x="16" y="{34 + 27 * (len(tl) - 1) + 26 + 18 * i}" {FONT} font-size="14" fill="{th["muted"]}">{l}</text>')
    for gv in (0, -5, -10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.7 if gv == 0 else 0.25}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{m(f"{gv}%")}</text>')
    grey = f'fill="{GREY}"' if th['bg'] else 'fill="currentColor" fill-opacity="0.35"'
    for gi, (glab, bars) in enumerate(groups):
        gx = L + gw * gi; slot = gw / (len(bars) + 0.6); bw = slot * 0.62
        for li, l in enumerate(gl[gi]):
            s.append(f'<text x="{gx + gw / 2:.1f}" y="{T - z(34) - z(18) * (len(gl[gi]) - 1 - li)}" text-anchor="middle" {FONT} font-size="{z(14)}" font-weight="650" fill="{th["ink"]}">{l}</text>')
        for i, (lab, v) in enumerate(bars):
            cx = gx + slot * (i + 0.8)
            s.append(f'<text x="{cx:.1f}" y="{T - z(10)}" text-anchor="middle" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{lab}</text>')
            s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(0):.1f}" width="{bw:.1f}" height="{y(v) - y(0):.1f}" ' + (f'fill="{th["c0"]}"' if gi == 0 else grey) + '/>')
            s.append(f'<text x="{cx:.1f}" y="{y(v) + z(18):.1f}" text-anchor="middle" {FONT} font-size="{z(14)}" font-weight="600" fill="{th["ink"]}">{m(f"{v:+.1f}%")}</text>')
    y0 = T + PH + z(14) + 20
    for i, l in enumerate(rl):
        s.append(f'<text x="16" y="{y0 + 18 * i}" {FONT} font-size="14" fill="{th["ink"]}">{l}</text>')
    for i, l in enumerate(nl):
        s.append(f'<text x="16" y="{y0 + 18 * len(rl) + 4 + 17 * i}" {FONT} font-size="13" fill="{th["muted"]}">{l}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def bars_desc(groups):
    return ('Change on days with twice the usual fee. '
            + '; '.join(f'{g}: ' + ', '.join(m(f'{lab} {v:+.1f}%') for lab, v in bars) for g, bars in groups) + '.')


def page_svg(name, W, cls):
    """A chart as the article shows it: no title or footer (the page prints them), colours from the site's variables,
    larger lettering at phone width. page_svg('bars', 420, 'narrow')."""
    r = load()
    if name != 'bars':
        raise SystemExit('page_svg: only bars is drawn here')
    return bars_svg(*BARS_T, bar_rows(r), W=W, theme='page', scale=1.0 if W >= 500 else 1.15, bare=True).replace('<svg ', f'<svg class="{cls}" ', 1)


MARGINS_T = ('Clean-ups got smaller, not clearly fewer', 'Change when fees double, other things held fixed, by era')
SHARES_T = ('Combining pieces of bitcoin took about a fifth of the space used on Bitcoin', 'Share of space and fees that went to transactions combining coins, from a strict count to a loose one, 2015 to 2026')
SMALL_T = ('Small coins: the test fell short', 'Change in the share of merged coins under 10,000 sats when fees double')


def fmt_pct(e, lo, hi, f=dbl):
    return m(f'{f(e):+.1f}% ({f(lo):+.1f}% to {f(hi):+.1f}%)')


def margins_panels(r):
    E = r['estimates']
    cnt = [(lab, dbl(E[k]['count']['est']), dbl(E[k]['count']['lo']), dbl(E[k]['count']['hi']),
            fmt_pct(E[k]['count']['est'], E[k]['count']['lo'], E[k]['count']['hi']), True) for k, lab in ERAS]
    ipm = [(lab, dbl(E[k]['inputs_per_merge']['est']), dbl(E[k]['inputs_per_merge']['lo']), dbl(E[k]['inputs_per_merge']['hi']),
            fmt_pct(E[k]['inputs_per_merge']['est'], E[k]['inputs_per_merge']['lo'], E[k]['inputs_per_merge']['hi'])
            + (' (reported, not tested)' if k == '2015_19' else ''), k != '2015_19') for k, lab in ERAS]
    L = r['H1']['line']
    return [('How many merges (shaded: the zone we set as "small")', (dbl(-L), dbl(L)), None, cnt),
            ('Coins gathered per merge (dashed: the bar set in advance)', None, dbl(r['H2']['line']), ipm)]


def small_panels(r):
    E = r['estimates']; P = r['H3']['pooled']
    rows = [(lab, ppd(E[k]['under10k_share_pp']['est']), ppd(E[k]['under10k_share_pp']['lo']), ppd(E[k]['under10k_share_pp']['hi']),
             m(f"{ppd(E[k]['under10k_share_pp']['est']):+.2f} pts ({ppd(E[k]['under10k_share_pp']['lo']):+.2f} to {ppd(E[k]['under10k_share_pp']['hi']):+.2f})"), False)
            for k, lab in ERAS]
    rows.append(('2020–26 pooled (the test)', ppd(P['est']), ppd(P['lo']), ppd(P['hi']),
                 m(f"{ppd(P['est']):+.2f} pts ({ppd(P['lo']):+.2f} to {ppd(P['hi']):+.2f})"), True))
    return [('Percentage points, per doubling of fees (dashed: the bar set in advance)', None, ppd(r['H3']['line_pp_per_log_fee']), rows)]


def share_rows(r):
    D = r['descriptive']; out = []
    for g, key in (('Room used', 'space_share_lower_central_upper'), ('Fees paid', 'fee_share_lower_central_upper')):
        for k, lab in ERAS:
            lo, mid, hi = (100 * v for v in D[k][key])
            out.append((g, lab, lo, mid, hi))
    return out


def main(out):
    os.makedirs(out, exist_ok=True)
    r = load(); E = r['estimates']
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    t = w('tests.csv')
    t.writerow(['test', 'era', 'measure', 'estimate', 'ci95_low', 'ci95_high', 'days', 'unit', 'pct_or_pts_when_fees_double', 'era_outcome_or_role'])
    meas = (('H1', 'count', 'elasticity of daily strict-merge count to day median fee rate'),
            ('H2', 'inputs_per_merge', 'elasticity of inputs per strict merge'),
            ('H3', 'under10k_share_pp', 'pp of strict-merge inputs under 10,000 sats per log-fee unit'))
    L = r['H1']['line']
    for h, key, unit in meas:
        for k, _ in ERAS:
            v = E[k][key]
            if h == 'H1':
                role = 'INSIDE' if (-L < v['lo'] and v['hi'] < L) else 'OUTSIDE' if (v['lo'] >= L or v['hi'] <= -L) else 'UNDETERMINED'
            elif h == 'H2':
                role = 'reported only' if k == '2015_19' else ('MET' if v['est'] <= r['H2']['line'] and v['hi'] < 0 else 'NOT MET')
            else:
                role = 'reported beside the pooled test'
            conv = ppd(v['est']) if h == 'H3' else dbl(v['est'])
            t.writerow([h, k, key, f"{v['est']:.6f}", f"{v['lo']:.6f}", f"{v['hi']:.6f}", v['days'], unit, f'{conv:.3f}', role])
    P = r['H3']['pooled']
    t.writerow(['H3', '2020_end_pooled', 'under10k_share_pp', f"{P['est']:.6f}", f"{P['lo']:.6f}", f"{P['hi']:.6f}", P['days'], 'pp per log-fee unit', f"{ppd(P['est']):.3f}", r['H3']['outcome']])
    t = w('outcomes.csv'); t.writerow(['test', 'outcome', 'line'])
    t.writerow(['H1', r['H1']['outcome'], r['H1']['line']]); t.writerow(['H2', r['H2']['outcome'], r['H2']['line']])
    t.writerow(['H3', r['H3']['outcome'], r['H3']['line_pp_per_log_fee']])
    t = w('robustness.csv'); t.writerow(['era', 'check', 'estimate', 'ci95_low', 'ci95_high', 'days'])
    for era, d in r['robustness'].items():
        for c, v in d.items():
            t.writerow([era, c, f"{v['est']:.6f}", f"{v['lo']:.6f}", f"{v['hi']:.6f}", v['days']])
    t = w('shares.csv'); t.writerow(['era', 'measure', 'lower_strict', 'central', 'upper_all_four', 'vbytes_per_coin_strict', 'btc_per_strict_merge'])
    for k, _ in ERAS:
        d = r['descriptive'][k]
        for meas_, key in (('block space', 'space_share_lower_central_upper'), ('fees', 'fee_share_lower_central_upper')):
            t.writerow([k, meas_] + [f'{v:.4f}' for v in d[key]] + [f"{d['vbytes_per_coin_strict']:.1f}", f"{d['btc_per_strict_merge']:.3f}"])
    t = w('breakeven.csv'); t.writerow(['year', 'fee_tercile_within_month', 'input_type', 'band', 'inputs', 'denominator_inputs', 'share'])
    for key, v in sorted(r['descriptive']['breakeven_bands'].items()):
        y, ter, ty = key.split('|'); den = sum(v.values())
        for b, n in sorted(v.items()):
            t.writerow([y, ter, ty, b, n, den, f'{n / den:.4f}' if den else ''])
    del t
    mp = margins_panels(r)
    open(os.path.join(out, 'margins.svg'), 'w', encoding='utf-8').write(interval_svg(*MARGINS_T, mp,
        desc='; '.join(f'{p[0]}: ' + ', '.join(f'{lab} {txt}' for lab, _, _, _, txt, _ in p[3]) for p in mp) + '.'))
    br = bar_rows(r)
    open(os.path.join(out, 'bars.svg'), 'w', encoding='utf-8').write(bars_svg(*BARS_T, br, desc=bars_desc(br)))
    sr = share_rows(r)
    open(os.path.join(out, 'shares.svg'), 'w', encoding='utf-8').write(range_svg(*SHARES_T, sr,
        desc='; '.join(f'{g} {lab}: {lo:.0f}% (narrow count) to {hi:.0f}% (wide count), middle count {mid:.0f}%' for g, lab, lo, mid, hi in sr) + '.'))
    sp = small_panels(r)
    open(os.path.join(out, 'smallcoins.svg'), 'w', encoding='utf-8').write(interval_svg(*SMALL_T, sp, vmin=-5, vmax=2, unit=' pts',
        desc='; '.join(f'{lab} {txt}' for lab, _, _, _, txt, _ in sp[0][3]) + '.'))
    sys.path.insert(0, HERE)
    import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
    standalone.apply(out)
    print('outcomes:', r['H1']['outcome'], r['H2']['outcome'], r['H3']['outcome'])


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
