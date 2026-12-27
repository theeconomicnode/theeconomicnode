#!/usr/bin/env python3
"""Rebuild every published table and chart of the study on how Bitcoin's fees were split, from the frozen run's output.

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

Reads only data/claims_records.jsonl (the frozen analysis output, December 26, 2026) and data/reference.json.
Writes: top-shares.csv, size-and-price.csv, busy-days.csv, scored-claims.csv, descriptive-results.csv and three charts
(top-shares.svg, size-and-price.svg, busy-days.svg). Standard library only; no network, no randomness. No number is recomputed
from the chain.
"""
import csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node, from its own Bitcoin node.'
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', grey='#9aa3ad', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', grey='var(--c2, #9aa3ad)', grid='currentColor')}
YEARS = list(range(2016, 2026))
BURST, CALM = (2018, 2023, 2024), (2016, 2017, 2022, 2025)

T1 = ('A tenth of Bitcoin transactions paid half or more of the fees each year',
      "Fees paid by the top tenth of transactions, as a share of each year's fees, 2016 to 2025")
T1_CAP = "From 2016 to 2025, the tenth of Bitcoin transactions that paid the most fees paid about half or more of each year's fees. This counts transactions, not people."
T1_ALT = ("Line chart of Bitcoin transactions, 2016 to 2025. The share of each year's fees paid by the top tenth of transactions goes from 47% in 2016 to 76% in 2018, "
          "then stays between 58% and 71%.")
T1_N = '99 of every 100 transactions each year; 2025 runs to December 17. This counts transactions, not people. ' + SRC
T2 = ("Large transactions carried more of Bitcoin's fees than high-priced ones did",
      "Share of each year's fees paid by the top 1 in 100 transactions, ranked two ways")
T2_CAP = "In every year, Bitcoin transactions ranked by price per unit of size carried a much smaller share of fees than those ranked by total fee."
T2_ALT = ("Line chart, Bitcoin, 2016 to 2025. Transactions that paid the most in total fees made up 22% to 40% of each year's fees. "
          "Transactions with the highest fee for their size made up 5% to 20%.")
T2_N = '99 of every 100 transactions each year; 2025 runs to December 17. This counts transactions, not people. ' + SRC
T3 = ("A few days brought in nearly half of Bitcoin's fees in three years",
      "Share of each year's fees that came on its highest-fee tenth of days, 2016 to 2025")
T3_CAP = "Bitcoin's fees were bunched on a few days in some years, and spread more evenly in calm years."
T3_ALT = ("Bar chart, Bitcoin fees, 2016 to 2025. In 2018, 2023 and 2024 the tenth of days with the highest fees paid 45% to 63% of the year's fees. "
          "In 2016, 2017, 2022 and 2025 it paid 18% to 25%.")
T3_N = '99 of every 100 transactions each year; 2025 runs to December 17 (351 days). 2019 to 2021 were not tested. ' + SRC


def recs():
    return [json.loads(l) for l in open(os.path.join(DATA, 'claims_records.jsonl'), encoding='utf-8')]


def wrap(text, budget):
    lines, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > budget:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur] if cur else lines


def frame(W, th, title, sub, note, body_h, desc, ids, bare=False):
    """Title, subtitle and note wrapped to the width; returns (header svg list, y where the plot starts, total height, footer function)."""
    if bare:
        H = 10 + body_h + 6
        return ([f'<svg class="wide" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{desc}">'], 10, H, '</svg>\n')
    tl, sl, nl = wrap(title, int((W - 32) / 11.0)), wrap(sub, int((W - 32) / 6.6)), wrap(note, int((W - 32) / 6.2))
    y_sub = 34 + 24 * (len(tl) - 1) + 24
    top = y_sub + 17 * (len(sl) - 1) + 22
    H = top + body_h + 18 + 16 * len(nl) + 8
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="{ids[0]} {ids[1]}">'
         f'<title id="{ids[0]}">{title}</title><desc id="{ids[1]}">{desc}</desc>']
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    ts = ''.join(f'<tspan x="16" dy="{0 if i == 0 else 24}">{l}</tspan>' for i, l in enumerate(tl))
    ss = ''.join(f'<tspan x="16" dy="{0 if i == 0 else 17}">{l}</tspan>' for i, l in enumerate(sl))
    s.append(f'<text x="16" y="34" {FONT} font-size="20" font-weight="650" fill="{th["ink"]}">{ts}</text>')
    s.append(f'<text x="16" y="{y_sub}" {FONT} font-size="13" fill="{th["muted"]}" fill-opacity="0.9">{ss}</text>')
    ny = top + body_h + 18
    ns = ''.join(f'<tspan x="16" dy="{0 if i == 0 else 16}">{l}</tspan>' for i, l in enumerate(nl))
    return s, top, H, f'<text x="16" y="{ny}" {FONT} font-size="12" fill="{th["muted"]}">{ns}</text>\n</svg>\n'


def line_chart(theme, title, sub, series, ymax, note, desc, ids, bare=False):
    th = THEMES[theme]; W = 600; L, R = 44, 96; PH = 250; body = PH + 30
    s, top, H, foot = frame(W, th, title, sub, note, body, desc, ids, bare)
    x = lambda i: L + (W - L - R) * i / (len(YEARS) - 1)
    y = lambda v: top + 8 + PH * (1 - v / ymax)
    for gv in range(0, ymax + 1, 20):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.2}"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + 4:.1f}" text-anchor="end" {FONT} font-size="12" fill="{th["muted"]}">{gv}%</text>')
    for i, yr in enumerate(YEARS):
        s.append(f'<text x="{x(i):.1f}" y="{y(0) + 18:.1f}" text-anchor="middle" {FONT} font-size="11.5" fill="{th["muted"]}">{yr}</text>')
    for label, ck, vals, dy in series:
        pts = ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, v in enumerate(vals))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{th[ck]}" stroke-width="2.5" stroke-linejoin="round"/>')
        for i, v in enumerate(vals):
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="3.2" fill="{th[ck]}"/>')
            s.append(f'<text x="{x(i):.1f}" y="{y(v) - 8:.1f}" text-anchor="middle" {FONT} font-size="10.5" fill="{th["ink"]}">{v:.0f}</text>')
        s.append(f'<text x="{W - R + 8}" y="{y(vals[-1]) + dy:.1f}" {FONT} font-size="12" font-weight="600" fill="{th[ck]}">{label}</text>')
    return '\n'.join(s) + '\n' + foot


def bar_chart(theme, title, sub, vals, note, desc, ids, bare=False):
    th = THEMES[theme]; W = 600; L, R = 44, 16; PH = 240; body = PH + 92; ymax = 70
    s, top, H, foot = frame(W, th, title, sub, note, body, desc, ids, bare)
    y = lambda v: top + 24 + PH * (1 - v / ymax)
    bw = (W - L - R) / len(YEARS)
    for gv in range(0, ymax + 1, 10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.5 if gv == 0 else 0.18}"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + 4:.1f}" text-anchor="end" {FONT} font-size="12" fill="{th["muted"]}">{gv}%</text>')
    s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(10):.1f}" y2="{y(10):.1f}" stroke="{th["ink"]}" stroke-dasharray="5 4" stroke-width="1.2"/>')
    gx = L + bw * YEARS.index(2019)
    s.append(f'<rect class="gap-band" x="{gx:.1f}" y="{y(ymax):.1f}" width="{bw * 3:.1f}" height="{y(0) - y(ymax):.1f}" fill="{th["grid"]}" fill-opacity="0.10"/>')
    s.append(f'<text class="gap-label" x="{gx + bw * 1.5:.1f}" y="{y(ymax) + 14:.1f}" text-anchor="middle" {FONT} font-size="12" fill="{th["muted"]}">not tested</text>')
    for i, yr in enumerate(YEARS):
        ck = 'c0' if yr in BURST else 'c1' if yr in CALM else 'grey'
        x0 = L + bw * i + bw * 0.14
        s.append(f'<rect x="{x0:.1f}" y="{y(vals[yr]):.1f}" width="{bw * 0.72:.1f}" height="{y(0) - y(vals[yr]):.1f}" fill="{th[ck]}"/>')
        s.append(f'<text x="{x0 + bw * 0.36:.1f}" y="{y(vals[yr]) - 5:.1f}" text-anchor="middle" {FONT} font-size="12" font-weight="600" fill="{th["ink"]}">{vals[yr]:.0f}%</text>')
        s.append(f'<text x="{x0 + bw * 0.36:.1f}" y="{y(0) + 16:.1f}" text-anchor="middle" {FONT} font-size="11.5" fill="{th["muted"]}">{yr}</text>')
    ly = y(0) + 36
    for j, (ck, lab) in enumerate((('c0', 'busy years'), ('c1', 'calm years'), ('grey', 'not tested'))):
        lx = L + 150 * j
        s.append(f'<rect x="{lx}" y="{ly - 10:.1f}" width="12" height="12" fill="{th[ck]}"/>')
        s.append(f'<text x="{lx + 18}" y="{ly:.1f}" {FONT} font-size="12" fill="{th["ink"]}">{lab}</text>')
    s.append(f'<line x1="{L}" x2="{L + 24}" y1="{ly + 20:.1f}" y2="{ly + 20:.1f}" stroke="{th["ink"]}" stroke-dasharray="5 4" stroke-width="1.2"/>')
    s.append(f'<text x="{L + 30}" y="{ly + 24:.1f}" {FONT} font-size="12" fill="{th["ink"]}">10%: what 1 in 10 days would pay if fees were spread evenly</text>')
    return '\n'.join(s) + '\n' + foot


def main(out):
    R = recs(); os.makedirs(out, exist_ok=True)
    c1 = {(r['year'], r['measure']): r for r in R if r['claim'] == 'C1' and 'year' in r}
    c2a = {r['year']: r for r in R if r['claim'] == 'C2a'}
    c2b = {r['year']: r for r in R if r['claim'] == 'C2b'}
    c4a = {r['year']: r for r in R if r['claim'] == 'C4a'}
    pc = lambda v: f'{v * 100:.2f}'
    def w(name, head, rows):
        with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows([head] + rows)
    w('top-shares.csv', ['year', 'transactions_held_out', 'top10pct_share_of_fees_pct', 'top10pct_discovery_reference_pct', 'top10pct_gap_points',
                         'top1pct_share_of_fees_pct', 'top1pct_discovery_reference_pct', 'top1pct_gap_points'],
      [(y, c1[(y, 'top10')]['n_tx'], pc(c1[(y, 'top10')]['estimate']), pc(c1[(y, 'top10')]['reference']), f"{c1[(y, 'top10')]['deviation'] * 100:+.2f}",
        pc(c1[(y, 'top1')]['estimate']), pc(c1[(y, 'top1')]['reference']), f"{c1[(y, 'top1')]['deviation'] * 100:+.2f}") for y in YEARS])
    w('size-and-price.csv', ['year', 'top1pct_by_fee_share_pct', 'top1pct_by_fee_rate_share_pct', 'top1pct_by_fee_rate_reference_pct',
                             'top0.1pct_median_size_vbytes', 'all_median_size_vbytes', 'size_ratio', 'size_ratio_reference'],
      [(y, pc(c1[(y, 'top1')]['estimate']), pc(c2b[y]['estimate']), pc(c2b[y]['reference']), f"{c2a[y]['numerator_median_vsize_top001']:.1f}",
        f"{c2a[y]['denominator_median_vsize_all']:.1f}", f"{c2a[y]['ratio']:.1f}", f"{c2a[y]['reference']:.1f}") for y in YEARS])
    w('busy-days.csv', ['year', 'group_named_in_advance', 'top10pct_of_days_share_of_fees_pct', 'days_used'],
      [(y, c4a[y]['group'], pc(c4a[y]['estimate']), c4a[y]['days_used']) for y in YEARS])
    sc = []
    for r in R:
        if r['claim'] == 'C1' and 'year' in r:
            sc.append(('C1 ' + r['measure'], r['year'], pc(r['estimate']), pc(r['reference']), f"{r['deviation'] * 100:+.2f}", f"within {r['margin'] * 100:g} points", 'pass' if r['pass'] else 'fail'))
        elif r['claim'] == 'C1':
            sc.append(('C1 ' + r['measure'] + ' mean gap', '2016-2025', '', '', f"{r['mean_signed_deviation'] * 100:+.2f}", f"under {r['bias_limit'] * 100:g} points", 'pass' if r['pass'] else 'fail'))
        elif r['claim'] == 'C2a':
            sc.append(('C2a size ratio', r['year'], f"{r['ratio']:.1f}", f"{r['reference']:.1f}", '', 'at least 30 and within a factor of 2', 'pass' if r['pass'] else 'fail'))
        elif r['claim'] == 'C2b':
            sc.append(('C2b top 1% by fee rate', r['year'], pc(r['estimate']), pc(r['reference']), f"{(r['estimate'] - r['reference']) * 100:+.2f}", 'at most 25% and within 5 points', 'pass' if r['pass'] else 'fail'))
        elif r['claim'] == 'C4a':
            sc.append(('C4a top 10% of days', r['year'], pc(r['estimate']), '', '', {'burst': 'at least 40%', 'calm': 'at most 30%'}.get(r['group'], 'not tested'), 'pass' if r.get('pass') else ('not tested' if 'pass' not in r else 'fail')))
    w('scored-claims.csv', ['claim', 'year', 'held_out_estimate', 'discovery_reference', 'gap_points', 'rule_set_in_advance', 'result'], sc)
    d = []
    for r in R:
        if r['claim'] == 'C5':
            d.append(('C5 halving', r['halving_year'], r.get('share_before', ''), r.get('share_after', ''), r.get('change', ''), r.get('status')))
        elif r['claim'] == 'C3':
            d.append(('C3 mix effect', f"{r['pair'][0]}-{r['pair'][1]}", r.get('comp_fwd', ''), r.get('comp_bwd', ''), '', 'computable' if r['computable_both'] else r['reason_not_computable']))
        elif r['claim'] == 'C4b':
            d.append(('C4b ' + r['variant'], r['year'], r.get('next_also_top', ''), r.get('median_run', ''), r.get('longest_run', ''), 'descriptive'))
    w('descriptive-results.csv', ['claim', 'year_or_pair', 'value_a', 'value_b', 'value_c', 'status'], d)
    top10 = [c1[(y, 'top10')]['estimate'] * 100 for y in YEARS]
    top1 = [c1[(y, 'top1')]['estimate'] * 100 for y in YEARS]
    rate = [c2b[y]['estimate'] * 100 for y in YEARS]
    busy = {y: c4a[y]['estimate'] * 100 for y in YEARS}
    for theme, suffix in (('file', ''),) + ((('page', '-page'),) if os.environ.get('TEN_PAGE_SVG') else ()):
        open(os.path.join(out, f'top-shares{suffix}.svg'), 'w', encoding='utf-8').write(
            line_chart(theme, *T1, [('top 10 in 100', 'c0', top10, 4)], 100, T1_N, T1_ALT, ('t1', 'd1')))
        open(os.path.join(out, f'size-and-price{suffix}.svg'), 'w', encoding='utf-8').write(
            line_chart(theme, *T2, [('most fees paid', 'c0', top1, -4), ('highest price', 'c1', rate, 14)], 60, T2_N, T2_ALT, ('t2', 'd2')))
        open(os.path.join(out, f'busy-days{suffix}.svg'), 'w', encoding='utf-8').write(bar_chart(theme, *T3, busy, T3_N, T3_ALT, ('t3', 'd3')))
    print('rebuilt', out)


def page_svgs():
    """The three charts as drawn inside the page: no title or note (the page carries them), colours follow the page theme."""
    R = recs(); YR = YEARS
    c1 = {(r['year'], r['measure']): r for r in R if r['claim'] == 'C1' and 'year' in r}
    c2b = {r['year']: r for r in R if r['claim'] == 'C2b'}
    c4a = {r['year']: r for r in R if r['claim'] == 'C4a'}
    top10 = [c1[(y, 'top10')]['estimate'] * 100 for y in YR]; top1 = [c1[(y, 'top1')]['estimate'] * 100 for y in YR]
    rate = [c2b[y]['estimate'] * 100 for y in YR]; busy = {y: c4a[y]['estimate'] * 100 for y in YR}
    return {'top-shares': line_chart('page', '', '', [('top 10 in 100', 'c0', top10, 4)], 100, '', T1_ALT, ('a', 'b'), True),
            'size-and-price': line_chart('page', '', '', [('most fees paid', 'c0', top1, -4), ('highest price', 'c1', rate, 14)], 60, '', T2_ALT, ('a', 'b'), True),
            'busy-days': bar_chart('page', '', '', busy, '', T3_ALT, ('a', 'b'), True)}


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
