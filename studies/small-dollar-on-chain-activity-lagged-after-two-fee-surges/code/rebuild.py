#!/usr/bin/env python3
"""Rebuild every published table and chart of the study "Small-dollar on-chain activity lagged after two fee surges".

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results022.json, the output of the frozen analysis code/study022.py exactly as the confirmation run wrote
   it (every transaction outside the 1-in-100 discovery sample, January 1, 2015 to December 13, 2026).
2. Writes episodes.csv (both comparisons and the class for every episode), sensitivities.csv (every sensitivity, with
   the class it would give), annual.csv (equal-span annual counts under $20 by specification, with each year's week range), large_reference.csv
   (all seven reference diagnostics) and bands.csv (annual
   counts by real-dollar band).
3. Draws gaps.svg (key chart: the two comparisons for each episode against the 10% line), annual.svg (yearly counts
   of payment-shaped transactions under $20) and pricecheck.svg (the dollar result beside the fixed-satoshi comparison).
   The page versions are drawn by the page generator from the same functions.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, datetime as dt, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node.'
m = lambda s: s.replace('-', '\u2212')
EP = (('2020-07', 'Mid-2020 surge', True), ('2023-24', 'Late-2023 surge', True), ('2017-18', '2017 surge', False), ('2022-07', 'July 2022 blip', False))
ARM = (('own_trend', 'against its own trend'), ('vs_large', 'against $1,000+ transactions'))


def load():
    return json.load(open(os.path.join(DATA, 'results022.json'), encoding='utf-8'))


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
    step = 60 if vmax - vmin > 200 else 30 if vmax - vmin > 100 else 10 if vmax - vmin > 20 else 1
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
            fs = min(z(14), int((W - L - 8) / (0.56 * (len(lab) + len(txt) + 2))))   # shrink long labels to fit narrow widths
            s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{fs}" fill="{th["ink"]}"><tspan font-weight="650">{lab}:</tspan> {txt}</text>')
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




def bars_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', marks=()):
    """Columns: rows [(year, millions)], marks = years shaded as fee episodes."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(26); PH = z(200); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(36), z(10); n = len(rows); slot = (W - L - R) / n; bw = slot * 0.66; vmax = 40
    y = lambda v: T + PH * (1 - v / vmax)
    s = []; head(s, W, H, title, desc, th, bare, ('tb', 'db')); titles(s, title, sub, th, z, bare)
    for g in (0, 10, 20, 30, 40):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if g == 0 else 0.25}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(g) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{g}M</text>')
    for i, (yr, v) in enumerate(rows):
        cx = L + slot * (i + 0.5)
        if yr in marks:
            s.append(f'<rect x="{cx - slot / 2:.1f}" y="{T}" width="{slot:.1f}" height="{PH}" fill="{th["grid"]}" fill-opacity="0.12"/>')
        s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{T + PH - y(v):.1f}" rx="2" fill="{th["c0"]}"/>')
        if i % 2 == 0 or n <= 8:
            s.append(f'<text x="{cx:.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{yr}</text>')
    return foot(s, H, note or 'Shaded: years containing a surge named in the protocol (2017-18, 2020-21, July 2022, 2023-24). ' + SRC, th, z, bare)


GAPS_T = ('Under-$20 transactions ran below both benchmarks', 'Under-$20 transactions in weeks 49 to 56 after each tested fee surge')
ANNUAL_T = ('Small transactions per year', 'Payment-shaped transactions under $20 (2024 dollars), weeks starting January to November')
PRICE_T = ('Dollar bands and fixed-sat bands give different answers', 'The two tested surges: dollar bands against fixed-sat bands')
fg = lambda v: m(f"{v['gap']:+.1f}% ({v['lo']:+.1f}% to {v['hi']:+.1f}%)")
clip = lambda v: max(min(v, 220), -90)


def gap_panels(r):
    out = []
    for k, lab, tested in EP[:2]:            # tested surges only; 2017-18 and 2022-07 are reported in the text and table
        e = r['episodes'][k]['primary_spec']
        rows = [(a.replace('against ', 'vs ').capitalize() if False else a_lab, clip(e[a]['gap']), clip(e[a]['lo']), clip(e[a]['hi']), fg(e[a]), tested)
                for a, a_lab in (('own_trend', 'Own trend'), ('vs_large', 'Vs $1,000+'))]
        cls = r['episodes'][k]['class']
        out.append((f'{lab} ({k}): ' + (cls.lower() if tested else 'reported, not tested'), None, -10, rows))
    return out


def price_panels(r):
    out = []
    for k, lab, tested in EP[:2]:
        E = r['episodes'][k]; d = E['primary_spec']; f = E['sensitivities']['price_neutral_fixed_sats']
        rows = [('Dollars, own trend', clip(d['own_trend']['gap']), clip(d['own_trend']['lo']), clip(d['own_trend']['hi']), fg(d['own_trend']), True),
                ('Fixed sats, added trend', clip(f['own_trend']['gap']), clip(f['own_trend']['lo']), clip(f['own_trend']['hi']), fg(f['own_trend']), False),
                ('Dollars, vs large', clip(d['vs_large']['gap']), clip(d['vs_large']['lo']), clip(d['vs_large']['hi']), fg(d['vs_large']), True),
                ('Fixed sats, preset ratio', clip(f['vs_large']['gap']), clip(f['vs_large']['lo']), clip(f['vs_large']['hi']), fg(f['vs_large']), False)]
        out.append((f'{lab} ({k})', None, -10, rows))
    return out


def annual_rows(r):
    return [(int(y), v['opx'] / 1e6) for y, v in sorted(r['annual_jan_nov_r20'].items())]


def main(out):
    os.makedirs(out, exist_ok=True)
    r = load()
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    t = w('episodes.csv'); t.writerow(['episode', 'role', 'comparison', 'gap_pct', 'ci95_low', 'ci95_high', 'class', 'material_shortfall_excluded', 'above_expected_path', 'false_shortfall_rate_at_true_zero'])
    for k, E in r['episodes'].items():
        for a, _ in ARM:
            v = E['primary_spec'][a]
            t.writerow([k, E['role'], a, f"{v['gap']:.3f}", f"{v['lo']:.3f}", f"{v['hi']:.3f}", E['class'], E['flags']['material_shortfall_excluded'], E['flags']['above_expected_path'], E.get('false_shortfall_rate_at_true_zero', '')])
    t = w('sensitivities.csv'); t.writerow(['episode', 'sensitivity', 'comparison', 'gap_pct', 'ci95_low', 'ci95_high', 'class_if_primary'])
    for k, E in r['episodes'].items():
        for sname, sv in E['sensitivities'].items():
            for a, _ in ARM:
                v = sv[a]
                t.writerow([k, sname, a, f"{v['gap']:.3f}", f"{v['lo']:.3f}", f"{v['hi']:.3f}", sv.get('class_if_primary', '')])
    t = w('large_reference.csv'); t.writerow(['episode', 'large_own_trend_gap', 'lo', 'hi', 'break_week', 'break_week_95_from', 'break_week_95_to', 'break_flag', 'ref_cv', 'cv_p90', 'volatility_flag'])
    for k, E in r['episodes'].items():
        d = E['large_reference_diagnostic']; g = d['own_trend_gap_large']
        t.writerow([k, f"{g['gap']:.3f}", f"{g['lo']:.3f}", f"{g['hi']:.3f}", d['break_week'], d['break_week_95'][0], d['break_week_95'][1], d['break_flag'], f"{d['ref_cv']:.4f}", f"{d['cv_p90']:.4f}", d['volatility_flag']])
    t = w('annual.csv'); t.writerow(['year', 'weeks', 'first_day', 'last_day', 'broad', 'opreturn_excluded_primary', 'strict', 'taproot_key_excluded'])
    for y, v in sorted(r['annual_jan_nov_r20'].items()):   # whole Monday-to-Sunday weeks whose Monday falls January to November
        mo = [d for d in (dt.date(int(y), 1, 1) + dt.timedelta(i) for i in range(366)) if d.year == int(y) and d.weekday() == 0 and d.month < 12]
        t.writerow([y, len(mo), mo[0].isoformat(), (mo[-1] + dt.timedelta(6)).isoformat(), v['broad'], v['opx'], v['strict'], v['tapx']])
    t = w('bands.csv'); bands = ['under_1', '1_5', '5_20', '20_100', '100_1000', '1000_plus']; t.writerow(['year'] + bands)
    for y, v in sorted(r['descriptive']['annual_by_real_band'].items()):
        t.writerow([y] + [v.get(b, 0) for b in bands])
    t = w('fee_rule_full_chain.csv'); t.writerow(['start', 'end', 'base_fee', 'peak_fee'])
    for e in r['fee_rule_full_chain']['episodes']:
        t.writerow([e['start'], e['end'], f"{e['base']:.3f}", f"{e['peak']:.3f}"])
    del t
    gp = gap_panels(r)
    open(os.path.join(out, 'gaps.svg'), 'w', encoding='utf-8').write(interval_svg(*GAPS_T, gp, vmin=-90, vmax=60, note='Lines: 95% intervals; past +60% drawn at the edge. ' + SRC,
        desc='; '.join(f'{p[0]}: ' + ', '.join(f'{lab} {txt}' for lab, _, _, _, txt, _ in p[3]) for p in gp) + '.'))
    ar = annual_rows(r)
    open(os.path.join(out, 'annual.svg'), 'w', encoding='utf-8').write(bars_svg(*ANNUAL_T, ar, marks=(2017, 2018, 2020, 2021, 2022, 2023, 2024),
        desc='Millions per year, weeks starting January to November: ' + ', '.join(f'{y} {v:.1f}' for y, v in ar) + '.'))
    pp = price_panels(r)
    open(os.path.join(out, 'pricecheck.svg'), 'w', encoding='utf-8').write(interval_svg(*PRICE_T, pp, vmin=-70, vmax=220, note='Lines: 95% intervals. Dashed 10% line: dollar test only. ' + SRC,
        desc='; '.join(f'{p[0]}: ' + ', '.join(f'{lab} {txt}' for lab, _, _, _, txt, _ in p[3]) for p in pp) + '.'))
    print('classes:', {k: E['class'] for k, E in r['episodes'].items()})


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
