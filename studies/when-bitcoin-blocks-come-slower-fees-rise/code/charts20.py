#!/usr/bin/env python3
"""charts20.py: chart series and charts of study #20 from the published period table and the frozen P020 output.

    python3 code/charts20.py <output folder>

Pairs of consecutive difficulty periods come from the frozen study020.pairs() function, unchanged. Writes series.json,
pairs.csv and four charts (file theme). The page uses page_svg() for the same charts with the site's colour variables."""
import csv, json, math, os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
sys.path.insert(0, HERE)
import study020 as S
from rebuild import load_periods

# Colours are the house palette (tools/chart_palette.py in the site repository; copied here so the package rebuilds alone):
# orange for the thing the study is about, blue for a comparison, grey for context, black for text only. `soft` is the
# orange of the bars beside the headline bar: its own tint in the file, the page's orange at part strength on the page.
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', line='#d0d7de', a='#c2571a', b='#2f6fb3', grey='#9aa3ad', soft='#e9b594', soft_op=1),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', line='var(--line)', a='var(--btc)', b='var(--usd)', grey='var(--ink3)', soft='var(--btc)', soft_op=0.45)}
F = 'font-family="Inter, system-ui, sans-serif"'
FOOT = 'Blocks and fee rates, not people. Source: The Economic Node.'


def series():
    rows = load_periods(); P = S.pairs(rows, 2016, 2024)
    R = json.load(open(os.path.join(DATA, 'results020.json')))
    per = [dict(e=r['e'], y=r['y'], bpd=r['bpd'], fr50=r['fr50']) for r in rows if 2016 <= r['y'] <= 2024]
    return {'periods': per, 'pairs': [dict(y=p['y'], dx=p['dx'], dfr50=p['dfr50'], dfr10=p['dfr10'], dfr90=p['dfr90']) for p in P],
            'n_pairs': len(P), 'point': R['primary']['point'], 'ci95': R['primary']['ci95'], 'decisions': R['primary']['decisions']}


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


def pct(v): return 100 * (math.exp(v) - 1)


def supply_svg(d, th, W=600, bare=False, desc=''):
    """C1: blocks per day in each difficulty period, 2016-2024, against the 144 a day the rules aim for."""
    T = 0 if bare else 76; H = T + 330 + (0 if bare else 26)
    s = frame(W, H, th, 'Block supply drifts from period to period', 'Blocks per day in each two-week difficulty period, 2016–2024', bare)
    top, bot, L, R = T + 30, T + 270, 46, W - 16
    per = d['periods']; e0, e1 = per[0]['e'], per[-1]['e']
    x = lambda e: L + (R - L) * (e - e0) / (e1 - e0); yv = lambda b: bot - (bot - top) * (b - 100) / (180 - 100)
    for g in (110, 130, 144, 160, 175):
        s.append(f'<line x1="{L}" y1="{yv(g):.1f}" x2="{R}" y2="{yv(g):.1f}" stroke="{th["line"]}" stroke-width="{2 if g == 144 else 1}"' + (' stroke-dasharray="6 4"' if g == 144 else '') + '/>')
        s.append(f'<text x="{L - 6}" y="{yv(g) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{g}</text>')
    pts = ' '.join(f'{x(p["e"]):.1f},{yv(p["bpd"]):.1f}' for p in per)
    s.append(f'<polyline points="{pts}" fill="none" stroke="{th["a"]}" stroke-width="2"/>')
    for yr in range(2016, 2025, 2 if W < 500 else 1):
        ee = [p['e'] for p in per if p['y'] == yr]
        if ee: s.append(f'<text x="{x(ee[0]):.1f}" y="{bot + 20}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{yr}</text>')
    s.append(f'<text x="16" y="{bot + 42}" {F} font-size="13" fill="{th["muted"]}">Dashed line: the 144 blocks a day the rules aim for.</text>')
    return close(s, W, H, th, bare, desc)


def scatter_svg(d, th, W=600, bare=False, desc=''):
    """C2: change in the pace of blocks against change in the median fee rate (both log scales), with the fitted slope.
    Slower blocks (fewer a day) are to the right and higher fees are up, so the picture reads like the finding. The axes
    are labelled in words, in that direction ("10% fewer" blocks a day, "double"), with no reversed number axis and no
    "×2" (December 20, 2026, chart audit). Only labels and colours changed then, not a value: the study measures blocks
    per day, and "slower" means fewer blocks a day, as in the article."""
    T = 0 if bare else 76; H = T + 400 + (6 if bare else 36)
    s = frame(W, H, th, 'When bitcoin blocks came slower, fees were higher', 'Change from one period to the next, 241 pairs of periods, 2016–2024', bare)
    top, bot, L, R = T + 24, T + 322, 84, W - 16
    X0, X1, YM = math.log(0.7), math.log(1.4), math.log(5)
    xv = lambda v: L + (R - L) * (X1 - min(X1, max(X0, v))) / (X1 - X0)
    yv = lambda v: bot - (bot - top) * (min(YM, max(-YM, v)) + YM) / (2 * YM)
    for g, lab in ((0.8, '20% fewer'), (0.9, '10% fewer'), (1.0, 'same'), (1.1, ''), (1.2, '20% more'), (1.3, '')):   # the log scale puts the left-hand gridlines close together: one label there
        if W < 500 and g in (0.9, 1.1, 1.3): continue
        s.append(f'<line x1="{xv(math.log(g)):.1f}" y1="{top}" x2="{xv(math.log(g)):.1f}" y2="{bot}" stroke="{th["line"]}" stroke-width="{2 if g == 1 else 1}"/>')
        if lab: s.append(f'<text x="{xv(math.log(g)):.1f}" y="{bot + 20}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{lab}</text>')
    for g, lab in ((0.25, 'a quarter'), (0.5, 'half'), (1, 'no change'), (2, 'double'), (4, 'four times')):
        s.append(f'<line x1="{L}" y1="{yv(math.log(g)):.1f}" x2="{R}" y2="{yv(math.log(g)):.1f}" stroke="{th["line"]}" stroke-width="{2 if g == 1 else 1}"/>')
        s.append(f'<text x="{L - 6}" y="{yv(math.log(g)) + 4:.1f}" {F} font-size="13" text-anchor="end" fill="{th["muted"]}">{lab}</text>')
    for p in d['pairs']:
        s.append(f'<circle cx="{xv(p["dx"]):.1f}" cy="{yv(p["dfr50"]):.1f}" r="3.2" fill="{th["grey"]}" fill-opacity="0.6"/>')
    k = d['point']['slope_fr50']; mx = statistics.fmean(p['dx'] for p in d['pairs']); my = statistics.fmean(p['dfr50'] for p in d['pairs'])
    a, b = math.log(0.8), math.log(1.3)
    s.append(f'<line x1="{xv(a):.1f}" y1="{yv(my + k * (a - mx)):.1f}" x2="{xv(b):.1f}" y2="{yv(my + k * (b - mx)):.1f}" stroke="{th["a"]}" stroke-width="3"/>')
    s.append(f'<text x="{L + 6}" y="{top + 14}" {F} font-size="13" font-weight="650" fill="{th["ink"]}">Fee rate higher ↑</text>')
    s.append(f'<text x="{L}" y="{bot + 40}" {F} font-size="13" fill="{th["muted"]}">' + ('← More blocks a day (faster)' if W >= 500 else '← More blocks') + '</text>')
    s.append(f'<text x="{R}" y="{bot + 40}" {F} font-size="13" font-weight="650" text-anchor="end" fill="{th["ink"]}">' + ('Fewer blocks a day (slower) →' if W >= 500 else 'Fewer blocks a day →') + '</text>')
    n_out = sum(1 for p in d['pairs'] if not (X0 <= p['dx'] <= X1 and abs(p['dfr50']) <= YM))
    s.append(f'<text x="16" y="{bot + 62}" {F} font-size="13" fill="{th["muted"]}">' + ('Each dot: one two-week period against the one before. Up: the typical fee rate.' if W >= 500 else 'Each dot: one period against the one before.') + '</text>')
    s.append(f'<text x="16" y="{bot + 80}" {F} font-size="13" fill="{th["muted"]}">' + (f'Orange line: the average pattern. {n_out} pairs beyond the edges are drawn at the edge.' if W >= 500 else f'Orange line: the average pattern. {n_out} pairs drawn at the edge.') + '</text>')
    return close(s, W, H, th, bare, desc)


def slower10(v):
    """% change in the fee rate when blocks per day are 10% lower, from a log-log slope v: 100 * (0.9 ** v - 1). The same
    figures the article gives (about 79%, 36% and 16%); a monotone transform, so interval ends map to interval ends."""
    return 100 * (0.9 ** v - 1)


def ends_svg(d, th, W=600, bare=False, desc=''):
    """C3, the key chart: how much higher the fee rate was when blocks came 10% slower (10% fewer a day), at the cheap end (p10), the middle
    (p50) and the dear end (p90), as three bars from zero, each with its 95% interval as a thin line. Bars since December
    20, 2026 (chart audit: shown with no article, the bar form stopped every simulated reader and all restated it
    correctly); before, the same three values as dots. The values and intervals are unchanged."""
    T = 0 if bare else 76; H = T + 262 + (0 if bare else 26)
    s = frame(W, H, th, 'With 10% fewer Bitcoin blocks a day, the typical fee rate was about 36% higher', '% higher fee rate with 10% fewer blocks a day, with 95% interval', bare)
    L, R = 16, W - 76
    x = lambda v: L + (R - L) * v / 110
    y0 = T + 30
    for i, (q, lab) in enumerate((('fr10', 'Cheap end'), ('fr50', 'Middle: the typical fee rate'), ('fr90', 'Dear end'))):
        yy = y0 + i * 78
        v = slower10(d['point']['slope_' + q]); lo, hi = sorted(slower10(e) for e in d['ci95']['slope_' + q])
        main = q == 'fr50'
        s.append(f'<text x="{L}" y="{yy}" {F} font-size="14" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<rect x="{L}" y="{yy + 10}" width="{x(v) - L:.1f}" height="30" rx="3" fill="{th["a"] if main else th["soft"]}"' + ('' if main or th['soft_op'] == 1 else f' fill-opacity="{th["soft_op"]}"') + '/>')
        s.append(f'<line x1="{x(lo):.1f}" y1="{yy + 25}" x2="{x(hi):.1f}" y2="{yy + 25}" stroke="{th["muted"]}" stroke-width="2"/>')
        for e in (lo, hi): s.append(f'<line x1="{x(e):.1f}" y1="{yy + 19}" x2="{x(e):.1f}" y2="{yy + 31}" stroke="{th["muted"]}" stroke-width="2"/>')
        s.append(f'<text x="{x(hi) + 10:.1f}" y="{yy + 31}" {F} font-size="{17 if main else 15}" font-weight="650" fill="{th["ink"]}">+{v:.0f}%</text>')
    s.append(f'<text x="16" y="{y0 + 3 * 78 - 8}" {F} font-size="13" fill="{th["muted"]}">' + ('Bars start at zero. Thin lines: the range the data leave open (95%).' if W >= 500 else 'Thin lines: the range left open (95%).') + '</text>')
    return close(s, W, H, th, bare, desc)


def open_svg(d, th, W=600, bare=False, desc=''):
    """C4: the two explanations the test could not settle: fullness and concentration, as shares of the base response."""
    T = 0 if bare else 76; H = T + 290 + (0 if bare else 26)
    s = frame(W, H, th, 'What the test could not settle', 'Change in the fee response, as a share of the usual response, 95% interval', bare)
    L, R = (200 if W >= 500 else 16), W - 34   # room for the +200% label at the right edge
    x = lambda v: L + (R - L) * (v + 1.5) / 3.5
    y0 = T + 56
    s.append(f'<rect x="{x(-.25):.1f}" y="{y0 - 26}" width="{x(.25) - x(-.25):.1f}" height="{3 * 60 - 10}" fill="{th["line"]}" fill-opacity="0.45"/>')
    s.append(f'<text x="{x(0):.1f}" y="{y0 - 32}" {F} font-size="12" text-anchor="middle" fill="{th["muted"]}">too small to matter (±25%)</text>')
    for g in (-1.5, -1, -.5, 0, .5, 1, 1.5, 2):
        s.append(f'<line x1="{x(g):.1f}" y1="{y0 - 26}" x2="{x(g):.1f}" y2="{y0 + 3 * 60 - 36}" stroke="{th["line"]}" stroke-width="{2 if g == 0 else 1}"/>')
        if g in (-1, 0, 1, 2) or W >= 500: s.append(f'<text x="{x(g):.1f}" y="{y0 + 3 * 60 - 18}" {F} font-size="13" text-anchor="middle" fill="{th["muted"]}">{g * 100:+.0f}%</text>'.replace('+0%', '0%'))
    rows = (('full_diff_rel', 'Fuller blocks', th['a']), ('hhi_rel_hl', 'Concentration (low)', th['b']), ('hhi_rel_hu', 'Concentration (high)', th['b']))
    for i, (k, lab, col) in enumerate(rows):
        yy = y0 + i * 60 + (0 if W >= 500 else 16)
        v = d['point'][k]; lo, hi = d['ci95'][k]
        if W >= 500: s.append(f'<text x="16" y="{yy + 5}" {F} font-size="14" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        else: s.append(f'<text x="16" y="{yy - 12}" {F} font-size="13" font-weight="650" fill="{th["ink"]}">{lab}</text>')
        s.append(f'<line x1="{x(max(-1.5, lo)):.1f}" y1="{yy}" x2="{x(min(2, hi)):.1f}" y2="{yy}" stroke="{col}" stroke-width="8" stroke-opacity="0.3" stroke-linecap="round"/>')
        s.append(f'<circle cx="{x(v):.1f}" cy="{yy}" r="6" fill="{col}"/>')
    s.append(f'<text x="16" y="{y0 + 3 * 60 + 6}" {F} font-size="13" fill="{th["muted"]}">Left of zero: a stronger fee response. Right: a weaker one.</text>')
    return close(s, W, H, th, bare, desc)


def descs(d):
    p, c = d['point'], d['ci95']; per = d['periods']
    return {
        'supply': f'Line chart of blocks per day in each two-week difficulty period, 2016 to 2024, against the target of 144. Periods range from {min(q["bpd"] for q in per):.0f} to {max(q["bpd"] for q in per):.0f} blocks a day.',
        'scatter': f'Scatter of {d["n_pairs"]} pairs of consecutive difficulty periods, 2016 to 2024: change in the pace of blocks across, slower to the right, and change in the median fee rate up. Points slope up to the right; the fitted line, controlling for the bitcoin price change, has a slope of {p["slope_fr50"]:.1f} (95% interval {c["slope_fr50"][0]:.1f} to {c["slope_fr50"][1]:.1f}).',
        'ends': 'Bar chart with 95% intervals of how much higher the fee rate was with 10% fewer blocks a day, 2016 to 2024: ' + ', '.join(
            f'{lab} +{slower10(p["slope_" + q]):.0f}% ({min(slower10(e) for e in c["slope_" + q]):.0f}% to {max(slower10(e) for e in c["slope_" + q]):.0f}%)'
            for q, lab in (('fr10', 'cheap end'), ('fr50', 'middle (median)'), ('fr90', 'dear end'))) + '.',
        'open': f'Dot chart with 95% intervals, as shares of the usual fee response, with a shaded zone from -25% to +25%: fuller blocks {p["full_diff_rel"] * 100:.0f}% ({c["full_diff_rel"][0] * 100:.0f}% to {c["full_diff_rel"][1] * 100:+.0f}%); concentration, low bound {p["hhi_rel_hl"] * 100:+.0f}% ({c["hhi_rel_hl"][0] * 100:.0f}% to {c["hhi_rel_hl"][1] * 100:+.0f}%); concentration, high bound {p["hhi_rel_hu"] * 100:+.0f}% ({c["hhi_rel_hu"][0] * 100:+.0f}% to {c["hhi_rel_hu"][1] * 100:+.0f}%). None settles its question.'}


CHARTS = {'supply': supply_svg, 'scatter': scatter_svg, 'ends': ends_svg, 'open': open_svg}
_cache = {}


def get():
    if not _cache: _cache['d'] = series()
    return _cache['d']


def draw(name, th, W, bare):
    d = get(); return CHARTS[name](d, th, W=W, bare=bare, desc=descs(d)[name])


def page_svg(name, W, cls):
    return draw(name, THEMES['page'], W, True).replace('<svg ', f'<svg class="{cls}" ', 1)


def main(out):
    os.makedirs(out, exist_ok=True); d = get()
    json.dump(d, open(os.path.join(out, 'series.json'), 'w'), indent=1, sort_keys=True)
    with open(os.path.join(out, 'pairs.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['year', 'dlog_blocks_per_day', 'dlog_fee_p10', 'dlog_fee_p50', 'dlog_fee_p90'])
        for p in d['pairs']: w.writerow([p['y'], f'{p["dx"]:.6f}', f'{p["dfr10"]:.6f}', f'{p["dfr50"]:.6f}', f'{p["dfr90"]:.6f}'])
    for name in CHARTS: open(os.path.join(out, name + '.svg'), 'w').write(draw(name, THEMES['file'], 600, False))


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
