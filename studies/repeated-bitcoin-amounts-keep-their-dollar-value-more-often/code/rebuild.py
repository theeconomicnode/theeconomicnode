#!/usr/bin/env python3
"""Rebuild every published table and chart of the #13 study (do repeated bitcoin amounts keep their bitcoin amount or
their dollar value when the price moves?).

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/results.json, data/boot.csv and data/dist.csv, the output of the frozen analysis code/studyp013.py
   exactly as the confirmation run wrote it (the held-out half of recurring receiving-script series, blocks 1 to
   980,300). boot.csv is the run's rounded summary table; it is used only as a consistency check against results.json.
2. Writes periods.csv (dollar and bitcoin excess by period, base design, 95% intervals), variants.csv (the same for the
   four pre-stated sensitivities), tests.csv (H1 to H3 with their decisions), moves.csv (the secondary 2024-26
   contrasts by move size and direction) and raw.csv (raw observed shares by period, DERIVED here by arithmetic:
   observed share = the run's placebo mean count per year (dist.csv, summed over the period's years) divided by the
   period's move pairs, plus the run's excess. Not a frozen output and not a decision quantity; no data were re-read).
3. Draws dollar.svg (key chart: dollar excess by period against the pre-set smallest meaningful size), bitcoin.svg
   (bitcoin-side excess by period), variants.svg (2024-26 and earlier dollar excess under every way of building the
   chance comparison) and moves.svg (re-sets and dollar tracking after small and very large moves). The page versions
   are drawn by the page generator from the same functions.
Standard library only; no network, no randomness, fixed number formatting. No number is recomputed from the scan.
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', c2='#5b8c3a', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', c2='var(--c2, #5b8c3a)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: theeconomicnode.com'
PERIODS = ['2011-15', '2016-20', '2021-23', '2024-26']
PLAB = {'2011-15': '2011–15', '2016-20': '2016–20', '2021-23': '2021–23', '2024-26': '2024–26'}
VARIANTS = [('base', 'Main comparison'), ('inseries', 'Swaps within each address'), ('month', 'Matched by month'),
            ('finemove', 'Matched by move size and direction'), ('base20', 'Fewer shuffles, earlier seed')]

DOLLAR_T = ('By 2024–26, more second amounts to an address matched the first in dollars',
         'Same dollar value both times, after a big price swing, rising to about 6 extra per hundred above luck alone')
BTC_T = ('Bitcoin sent twice to one address matched in bitcoin less and less often',
         'How many more of every hundred second amounts were the same number of bitcoin as the first than chance would give')
VAR_T = ('Every way we checked, more second amounts matched in dollars by 2024–26',
         'Amounts that kept their dollar value, more than luck, per 100 pairs with a big price swing, five comparisons')
MOVE_T = ('After the price doubled or halved, more second amounts matched neither way',
         'Each bar is the gain or drop, per hundred second amounts, when the price doubled or halved rather than moved 20–30%')


def load():
    r = json.load(open(os.path.join(DATA, 'results.json'), encoding='utf-8'))
    rows = [row for row in csv.reader(l for l in open(os.path.join(DATA, 'boot.csv'), encoding='utf-8') if not l.startswith('#'))]
    hdr = rows[0]
    r['_boot'] = [dict(zip(hdr, row)) for row in rows[1:]]
    for b in r['_boot']:   # consistency check: the rounded summary table matches the unrounded results
        v = r['variants'][b['variant']]['periods'][b['period']]
        assert int(b['n_move']) == v['n_move'] and abs(float(b['excess_dollars']) - v['dollar_excess']) < 0.006, b
    r['_dist'] = [row for row in csv.DictReader(l for l in open(os.path.join(DATA, 'dist.csv'), encoding='utf-8') if not l.startswith('#'))]
    return r


YEARS = {'2011-15': range(2011, 2016), '2016-20': range(2016, 2021), '2021-23': range(2021, 2024), '2024-26': range(2024, 2027)}


def raw_rows(r, variant='base'):
    """[(period, n_move, raw dollar %, placebo dollar %, raw sats %, placebo sats %)]: derived, see the docstring."""
    out = []
    for p in PERIODS:
        v = r['variants'][variant]['periods'][p]; n = v['n_move']
        rows = [d for d in r['_dist'] if d['variant'] == variant and int(d['year']) in YEARS[p]]
        pd = 100 * sum(float(d['pl_dollars_mean']) for d in rows) / n; ps = 100 * sum(float(d['pl_sats_mean']) for d in rows) / n
        out.append((p, n, pd + v['dollar_excess'], pd, ps + v['sats_excess'], ps))
    return out


def period_rows(r, variant='base'):
    """[(period, n_series, n_move, dollar, dlo, dhi, sats, slo, shi)] from the run output (unrounded)."""
    out = []
    for p in PERIODS:
        v = r['variants'][variant]['periods'][p]
        out.append((p, v['n_series'], v['n_move'], v['dollar_excess'], *v['dollar_iv'], v['sats_excess'], *v['sats_iv']))
    return out


def variant_rows(r):
    """{label: [(period, dollar excess)]} for the base design and the four sensitivities."""
    return {lab: [(p, r['variants'][k]['periods'][p]['dollar_excess']) for p in PERIODS] for k, lab in VARIANTS}


def move_rows(r):
    """[(label, direction, point, lo, hi, n_small, n_big)] secondary 2024-26 contrasts (raw shares, points)."""
    s = r['secondary_resets']; out = []
    for key, lab in (('neither_100plus_minus_20_30', 'New amount, neither unit kept'), ('dollar_20_30_minus_100plus', 'Dollar value kept')):
        for d, dl in (('up', 'price rose'), ('down', 'price fell')):
            x = s[d][key]
            out.append((lab, dl, x['point'], *x['iv'], s[d]['n_move_20_30'], s[d]['n_move_100plus']))
    return out


def head(s, W, H, title, desc, th, bare, ids):
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
             + ('' if bare else f' aria-labelledby="{ids[0]} {ids[1]}"') + '>'
             + ('' if bare else f'<title id="{ids[0]}">{title}</title><desc id="{ids[1]}">{desc}</desc>'))
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')


def titles(s, title, sub, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {FONT} font-size="{z(20)}" font-weight="650" fill="{th["ink"]}">{title}</text>')
        s.append(f'<text x="16" y="{z(58)}" {FONT} font-size="{z(13)}" fill="{th["muted"]}">{sub}</text>')


def foot(s, H, note, th, z, bare):
    if not bare:
        s.append(f'<text x="16" y="{H - 10}" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{note}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def columns_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', col='c1', idx=3, top=7, ticks=(0, 2, 4, 6), line=None, lab=''):
    """Columns by period with 95% interval whiskers; optional dashed reference line (the pre-set smallest meaningful size)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(80)) + z(22); PH = z(220); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(40), z(16); n = len(rows); slot = (W - L - R) / n; bw = min(slot * 0.5, z(70))
    y = lambda v: T + PH * (1 - v / top)
    s = []; head(s, W, H, title, desc, th, bare, ('t' + col + str(idx), 'd' + col + str(idx))); titles(s, title, sub, th, z, bare)
    for gv in ticks:
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:g}</text>')
    if line is not None:
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(line):.1f}" y2="{y(line):.1f}" stroke="{th["ink"]}" stroke-opacity="0.7" stroke-dasharray="5 4" stroke-width="1.4"/>')
        ly = T - z(12)
        s.append(f'<line x1="{L}" x2="{L + z(26)}" y1="{ly:.1f}" y2="{ly:.1f}" stroke="{th["ink"]}" stroke-opacity="0.7" stroke-dasharray="5 4" stroke-width="1.4"/>')
        s.append(f'<text x="{L + z(32)}" y="{ly + z(4):.1f}" {FONT} font-size="{z(11.5)}" fill="{th["ink"]}">{lab}</text>')
    c = th[col]
    for i, row in enumerate(rows):
        p, v, lo, hi = row[0], row[idx], row[idx + 1], row[idx + 2]
        cx = L + slot * (i + 0.5); top_y = y(v); base_y = y(0)
        s.append(f'<path d="M{cx - bw / 2:.1f},{base_y:.1f} V{top_y + 4:.1f} Q{cx - bw / 2:.1f},{top_y:.1f} {cx - bw / 2 + 4:.1f},{top_y:.1f} '
                 f'H{cx + bw / 2 - 4:.1f} Q{cx + bw / 2:.1f},{top_y:.1f} {cx + bw / 2:.1f},{top_y + 4:.1f} V{base_y:.1f} Z" fill="{c}" fill-opacity="0.85"/>')
        s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{y(hi):.1f}" y2="{y(lo):.1f}" stroke="{th["ink"]}" stroke-width="1.5"/>')
        s.append(f'<text x="{cx:.1f}" y="{min(top_y, y(hi)) - z(7):.1f}" text-anchor="middle" {FONT} font-size="{z(13)}" font-weight="600" fill="{th["ink"]}">{v:.1f}</text>')
        s.append(f'<text x="{cx:.1f}" y="{base_y + z(18):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{PLAB[p]}{"*" if p == "2024-26" else ""}</text>')
    return foot(s, H, note or 'Bitcoin. Black lines: 95% range. *2026 to mid-December. ' + SRC, th, z, bare)


def dollar_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    return columns_svg(title, sub, rows, W, desc, theme, scale, bare, note, col='c1', idx=3, top=7, ticks=(0, 2, 4, 6),
                       line=1.0, lab='1 in 100: smallest share that would matter')


def btc_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    return columns_svg(title, sub, rows, W, desc, theme, scale, bare, note, col='c0', idx=6, top=50, ticks=(0, 10, 20, 30, 40, 50))


def variants_svg(title, sub, series, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """One line per way of building the chance comparison; main comparison in blue, alternatives grey, labelled at the end."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(80)) + z(18); PH = z(220); H = T + PH + z(40) + (0 if bare else z(26))
    narrow = W < 500
    L, R = z(36), z(150 if not narrow else 118); top = 7
    x = lambda i: L + (W - L - R) * i / (len(PERIODS) - 1)
    y = lambda v: T + PH * (1 - v / top)
    s = []; head(s, W, H, title, desc, th, bare, ('tv', 'dv')); titles(s, title, sub, th, z, bare)
    for gv in (0, 2, 4, 6):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv:g}</text>')
    for i, p in enumerate(PERIODS):
        s.append(f'<text x="{x(i):.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{PLAB[p]}{"*" if p == "2024-26" else ""}</text>')
    short = {'Main comparison': 'Main', 'Swaps within each address': 'Within address', 'Matched by month': 'By month',
             'Matched by move size and direction': 'By move size', 'Fewer shuffles, earlier seed': 'Fewer shuffles'}
    # End labels must fit the 134px right of the last point in the downloadable chart (they ran off the edge).
    fit = dict(short, **{'Main comparison': 'Main comparison', 'Matched by month': 'Matched by month'})
    series = {k: v for k, v in series.items() if k != 'Fewer shuffles, earlier seed' or abs(v[-1][1] - series['Main comparison'][-1][1]) >= 0.3}
    merged = len(series) < len(VARIANTS)
    ends = sorted(((pts[-1][1], lab) for lab, pts in series.items()), reverse=True)
    placed = {}; last = -1e9
    for v, lab in ends:  # keep end labels at least 15px apart
        yy = max(y(v) + z(4), last + z(15)); placed[lab] = yy; last = yy
    for lab, pts in reversed(list(series.items())):
        main = lab == 'Main comparison'; c = th['c1'] if main else th['muted']
        op = '1' if main else '0.55'
        s.append('<polyline points="' + ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, (_, v) in enumerate(pts))
                 + f'" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="{2.6 if main else 1.6}"/>')
        for i, (_, v) in enumerate(pts):
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="{z(4) if main else z(3)}" fill="{c}" fill-opacity="{op}"/>')
        s.append(f'<text x="{x(len(pts) - 1) + z(8):.1f}" y="{placed[lab]:.1f}" {FONT} font-size="{z(11.5)}" '
                 f'font-weight="{600 if main else 400}" fill="{th["ink"]}">{short[lab] if narrow else fit[lab]} {pts[-1][1]:.1f}</text>')
    return foot(s, H, note or ('Bitcoin. Main line: two versions. ' if merged else 'Bitcoin. ') + '*2026 to mid-December. ' + SRC, th, z, bare)


def moves_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Dot-and-interval rows, linear 0 to 30 points: 2024-26 contrasts between small (20-30%) and very large (doubling-or-halving) swings."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(80)) + z(14); RH = z(40); GAP = z(28)
    H = T + GAP * 2 + RH * len(rows) + z(36) + (0 if bare else z(26))
    L, R = z(170 if W >= 500 else 150), z(24); top = 32
    x = lambda v: L + (W - L - R) * v / top
    s = []; head(s, W, H, title, desc, th, bare, ('tm', 'dm')); titles(s, title, sub, th, z, bare)
    PB = T + GAP * 2 + RH * len(rows)
    for gv in (0, 10, 20, 30):
        s.append(f'<line x1="{x(gv):.1f}" x2="{x(gv):.1f}" y1="{T}" y2="{PB}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}"/>')
        s.append(f'<text x="{x(gv):.1f}" y="{PB + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}</text>')
    yy = T; group = None
    heads = {'New amount, neither unit kept': 'More new amounts after doubling or halving',
             'Dollar value kept': 'Less dollar-keeping after doubling or halving'}
    for lab, dl, p, lo, hi, n0, n1 in rows:
        if lab != group:
            group = lab; yy += GAP
            s.append(f'<text x="16" y="{yy - z(8):.1f}" {FONT} font-size="{z(12.5)}" font-weight="600" fill="{th["ink"]}">{heads[lab]}</text>')
        c = th['muted'] if lab.startswith('New') else th['c1']
        cy = yy + RH * 0.5
        s.append(f'<text x="{L - 10}" y="{cy + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12.5)}" fill="{th["ink"]}">When the {dl}</text>')
        s.append(f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="{c}" stroke-width="{max(3, z(5))}" stroke-linecap="round" stroke-opacity="0.45"/>')
        s.append(f'<circle cx="{x(p):.1f}" cy="{cy:.1f}" r="{z(6)}" fill="{c}"/>')
        s.append(f'<text x="{x(hi) + z(8):.1f}" y="{cy + z(4):.1f}" {FONT} font-size="{z(12.5)}" font-weight="600" fill="{th["ink"]}">{p:.1f}</text>')
        yy += RH
    return foot(s, H, note or 'Bitcoin. Lines: 95% range. Only 62 falls of half or more. ' + SRC, th, z, bare)


def tests_rows(r):
    b = r['variants']['base']
    return [(h, f"{b[h]['point']:.2f}", f"{b[h]['iv'][0]:.2f}", f"{b[h]['iv'][1]:.2f}", f"{b[h]['mde_80pct_5pct']:.2f}", b[h]['outcome'])
            for h in ('H1', 'H2', 'H3')]


def wrap(text, budget):
    """Greedy word wrap to lines of at most `budget` characters."""
    lines, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > budget:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur] if cur else lines


def balanced(text, budget):
    """Wrap to as few lines as `budget` allows, with the lines as even in length as possible (no one-word last line)."""
    n = len(wrap(text, budget))
    while budget > 10 and len(wrap(text, budget - 1)) == n:
        budget -= 1
    return wrap(text, budget)


def fit_titles(svg):
    """Downloadable SVG: wrap the title (20px) and subtitle (13px) so they fit the width, and move everything below them
    down by the extra lines, so a long title is never cut off (e.g. when rendered as a social card)."""
    m = re.search(r'viewBox="0 0 (\d+) (\d+)" width="\d+" height="(\d+)"', svg)
    W, H = int(m.group(1)), int(m.group(2))
    t = re.search(r'<text x="16" y="34" ([^>]*font-size="20"[^>]*)>([^<]*)</text>\n<text x="16" y="58" ([^>]*)>([^<]*)</text>\n', svg)
    if not t:
        return svg
    tl, sl = balanced(t.group(2), int((W - 32) / 11.2)), balanced(t.group(4), int((W - 32) / 6.7))
    extra = 24 * (len(tl) - 1) + 17 * (len(sl) - 1)
    if not extra:
        return svg
    span = lambda ls, dy: ''.join(f'<tspan x="16" dy="{0 if i == 0 else dy}">{l}</tspan>' for i, l in enumerate(ls))
    block = (f'<text x="16" y="34" {t.group(1)}>{span(tl, 24)}</text>\n'
             f'<text x="16" y="{58 + 24 * (len(tl) - 1)}" {t.group(3)}>{span(sl, 17)}</text>\n<g transform="translate(0,{extra})">\n')
    svg = svg[:t.start()] + block + svg[t.end():]
    svg = svg.replace('</svg>', '</g>\n</svg>')
    svg = svg.replace(m.group(0), f'viewBox="0 0 {W} {H + extra}" width="{W}" height="{H + extra}"', 1)
    return svg.replace(f'<rect width="{W}" height="{H}"', f'<rect width="{W}" height="{H + extra}"', 1)


def main(out):
    r = load(); os.makedirs(out, exist_ok=True)
    w = lambda name, head_, rows: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8')).writerows([head_] + rows)
    f = lambda v: f'{v:.2f}'
    w('periods.csv', ['period', 'n_series', 'n_move_pairs', 'dollar_excess_points', 'dollar_lo95', 'dollar_hi95', 'bitcoin_excess_points', 'bitcoin_lo95', 'bitcoin_hi95'],
      [(p, ns, nm, f(d), f(dl), f(dh), f(sx), f(sl), f(sh)) for p, ns, nm, d, dl, dh, sx, sl, sh in period_rows(r)])
    w('variants.csv', ['variant', 'period', 'dollar_excess_points', 'dollar_lo95', 'dollar_hi95', 'bitcoin_excess_points', 'bitcoin_lo95', 'bitcoin_hi95'],
      [(k, p, f(d), f(dl), f(dh), f(sx), f(sl), f(sh)) for k, _ in VARIANTS for p, ns, nm, d, dl, dh, sx, sl, sh in period_rows(r, k)])
    w('tests.csv', ['test', 'point', 'lo95', 'hi95', 'mde_80pct_5pct', 'outcome'], tests_rows(r))
    w('raw.csv', ['period', 'n_move_pairs', 'dollar_raw_pct', 'dollar_placebo_pct', 'bitcoin_raw_pct', 'bitcoin_placebo_pct', 'note'],
      [(p, n, f(a), f(b), f(c), f(d), 'derived: placebo mean (dist.csv) plus excess (results.json)') for p, n, a, b, c, d in raw_rows(r)])
    w('moves.csv', ['measure', 'direction', 'points', 'lo95', 'hi95', 'n_move_20_30', 'n_move_100plus'],
      [(lab, d, f(p), f(lo), f(hi), n0, n1) for lab, d, p, lo, hi, n0, n1 in move_rows(r)])
    open(os.path.join(out, 'dollar.svg'), 'w', encoding='utf-8').write(fit_titles(dollar_svg(*DOLLAR_T, period_rows(r), desc='Columns by period of the dollar-side excess with 95% intervals and a dashed line at 1.')))
    open(os.path.join(out, 'bitcoin.svg'), 'w', encoding='utf-8').write(fit_titles(btc_svg(*BTC_T, period_rows(r), desc='Columns by period of the bitcoin-side excess with 95% intervals.')))
    open(os.path.join(out, 'variants.svg'), 'w', encoding='utf-8').write(fit_titles(variants_svg(*VAR_T, variant_rows(r), desc='Lines by period of the dollar-side excess under five versions of the chance comparison.')))
    open(os.path.join(out, 'moves.svg'), 'w', encoding='utf-8').write(fit_titles(moves_svg(*MOVE_T, move_rows(r), desc='Dots with 95% intervals for four 2024-26 contrasts between small and very large price swings.')))
    print('rebuilt', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
