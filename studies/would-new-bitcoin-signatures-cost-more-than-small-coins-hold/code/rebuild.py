#!/usr/bin/env python3
"""Rebuild every published table and chart of the study on what new Bitcoin signatures would cost small coins.

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

Reads only files in data/: results159.json (the frozen analysis output, December 17, 2026) and
own-type-baseline-all-schemes.json (derived after the outside reviews, not frozen).
Writes three CSV tables and two charts:
  coins.svg, coins.csv       share of coins that would cost at least what they hold, by signature type (5 sat/vB)
  payments.svg, payments.csv modeled fee of a standard transaction as a share of the middle recorded amount under $100
  all-schemes-and-fee-rates.csv   every scheme and fee rate (the full results table of the page)
Standard library only; no network, no randomness, fixed number formatting. No number is recomputed from the chain.
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node, from its own Bitcoin node.'
SCHEMES = [('taproot', 'Taproot, the newest type in use'), ('shrincs_stateful_548B', 'Lightest new: SHRINCS, first signature'),
           ('falcon512', 'Mid-size: Falcon-512'), ('mldsa44', 'Large: ML-DSA-44'), ('shrincs_stateless_5777B', 'Large: SHRINCS, fallback'),
           ('slhdsa128s', 'Very large: SLH-DSA-128s'), ('slhdsa128f', 'Largest: SLH-DSA-128f')]
C1_T = ("At one fee price, 46% or more of coins would cost more in fees than they hold",
        "Share of Bitcoin's coins that would cost more in fees than they hold, by new signature type")
C1_CAP = "At a fixed fee price, this share of Bitcoin's coins would cost more in fees than they hold. The bars compare new signature types."
C1_ALT = ('Bars for six new signature types, in a model at a fixed fee price: from 46% to 67% of coins would cost at least as much in fees as they hold. '
          'The coins hold very little bitcoin.')
C1_N = ('Model with the fee price fixed at 5 sats per unit of size; coins on December 10, 2026. The grey bar is each coin at its own current type. '
        'This counts coins, not people. ' + SRC)
C2_T = ('In a model, a bigger signature takes far more of a small Bitcoin amount', 'Modeled fee as a share of a small Bitcoin amount, by signature type')
C2_CAP = "In a model with one fixed fee price, a standard Bitcoin transaction's fee as a share of a typical small amount, about $11, for seven signature types."
C2_ALT = "Bar chart of seven signature types. In a model with one fixed fee price, the fee on a typical small recorded amount is 3% with the newest type in use, 23% with ML-DSA and 96% with the heaviest."
C2_N = ('Fee price fixed at 5 sats per unit of size. Middle recorded amount under $100: about $10.82. A modeled fee, not an observed one; recorded amounts include change. '
        'This counts recorded amounts, not people or purchases. ' + SRC)
TH = dict(bg='#ffffff', ink='#1f2328', muted='#59636e', grid='#d0d7de', orange='#c2571a', grey='#9aa3ad')


def load(name):
    return json.load(open(os.path.join(DATA, name), encoding='utf-8'))


def pc(x, n=1):
    return f'{x * 100:.{n}f}%'


def sp(x):
    v = x * 100
    return f'{v:.4f}%' if v < 0.1 else f'{v:.2f}%'


def svg_bars(title, sub, rows, desc, note, ids):
    """Horizontal bars. rows = [(label, value 0-100, right text, small text, colour key)]."""
    W = 600; L, R = 16, 16; T = 80; RH = 54; PH = RH * len(rows); H = T + PH + 30 + 26
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="{ids[0]} {ids[1]}">'
         f'<title id="{ids[0]}">{title}</title><desc id="{ids[1]}">{desc}</desc>', f'<rect width="{W}" height="{H}" fill="{TH["bg"]}"/>',
         f'<text x="16" y="34" {FONT} font-size="20" font-weight="650" fill="{TH["ink"]}">{title}</text>',
         f'<text x="16" y="58" {FONT} font-size="13" fill="{TH["muted"]}">{sub}</text>']
    bw = W - L - R
    for i, (lab, v, right, small, ck) in enumerate(rows):
        y0 = T + RH * i
        s.append(f'<text x="{L}" y="{y0 + 14}" {FONT} font-size="12.5" font-weight="600" fill="{TH["ink"]}">{lab}</text>')
        s.append(f'<text x="{W - R}" y="{y0 + 14}" text-anchor="end" {FONT} font-size="12.5" font-weight="600" fill="{TH["ink"]}">{right}</text>')
        s.append(f'<rect x="{L}" y="{y0 + 20}" width="{bw}" height="12" fill="{TH["grid"]}" fill-opacity="0.35"/>')
        s.append(f'<rect x="{L}" y="{y0 + 20}" width="{max(2.0, bw * v / 100):.1f}" height="12" fill="{TH[ck]}"/>')
        s.append(f'<text x="{L}" y="{y0 + 46}" {FONT} font-size="12" fill="{TH["muted"]}">{small}</text>')
    s.append(f'<text x="16" y="{H - 10}" {FONT} font-size="12" fill="{TH["muted"]}">{note}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def wrap(text, budget):
    lines, cur = [], ''
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > budget:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + [cur] if cur else lines


def balanced(text, budget):
    n = len(wrap(text, budget))
    while budget > 10 and len(wrap(text, budget - 1)) == n:
        budget -= 1
    return wrap(text, budget)


def fit_text(svg):
    """Downloadable SVG: wrap the title (20px), subtitle (13px) and note (12px) to the width and grow the canvas."""
    m = re.search(r'viewBox="0 0 (\d+) (\d+)" width="\d+" height="(\d+)"', svg)
    W, H = int(m.group(1)), int(m.group(2))
    t = re.search(r'<text x="16" y="34" ([^>]*font-size="20"[^>]*)>([^<]*)</text>\n<text x="16" y="58" ([^>]*)>([^<]*)</text>\n', svg)
    nt = re.search(r'<text x="16" y="(\d+)" ([^>]*font-size="12"[^>]*)>([^<]*)</text>\n</svg>', svg)
    tl, sl = balanced(t.group(2), int((W - 32) / 11.2)), balanced(t.group(4), int((W - 32) / 6.7))
    nl = balanced(nt.group(3), int((W - 32) / 6.3))
    extra = 24 * (len(tl) - 1) + 17 * (len(sl) - 1); nextra = 16 * (len(nl) - 1)
    span = lambda ls, dy: ''.join(f'<tspan x="16" dy="{0 if i == 0 else dy}">{l}</tspan>' for i, l in enumerate(ls))
    note = f'<text x="16" y="{int(nt.group(1)) + extra}" {nt.group(2)}>{span(nl, 16)}</text>\n</svg>'
    svg = svg[:nt.start()] + note
    block = (f'<text x="16" y="34" {t.group(1)}>{span(tl, 24)}</text>\n'
             f'<text x="16" y="{58 + 24 * (len(tl) - 1)}" {t.group(3)}>{span(sl, 17)}</text>\n<g transform="translate(0,{extra})">\n')
    svg = svg[:t.start()] + block + svg[t.end():]
    svg = svg.replace(note, '</g>\n' + note)
    tot = extra + nextra
    svg = svg.replace(m.group(0), f'viewBox="0 0 {W} {H + tot}" width="{W}" height="{H + tot}"', 1)
    return svg.replace(f'<rect width="{W}" height="{H}"', f'<rect width="{W}" height="{H + tot}"', 1)


def main(out):
    d = load('results159.json'); os.makedirs(out, exist_ok=True)
    A = d['snapshot_A']['table']; P = d['payments']['table']; vb = d['schemes_vb']; usd = d['usd_price']
    TD = d['snapshot_A']['today_by_type']['5']
    BD = load('own-type-baseline-all-schemes.json')
    w = lambda name, head, rows: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8')).writerows([head] + rows)
    # coins: the key chart and its table
    rows1 = [('Today: each coin at its own current type', TD['dust_share_coins'] * 100, pc(TD['dust_share_coins']),
              f'holding {sp(TD["dust_share_supply"])} of all bitcoin', 'grey')]
    for k, lab in SCHEMES[1:]:
        a = A[f'{k}|5|dust']
        rows1.append((lab, a['share_coins'] * 100, pc(a['share_coins']), f'holding {sp(a["share_supply"])} of all bitcoin', 'orange'))
    w('coins.csv', ['signature_type', 'virtual_bytes_per_input', 'share_of_coins_costing_at_least_value_pct', 'newly_vs_own_type_pct_of_coins',
                    'newly_vs_all_taproot_pct_of_coins', 'share_of_all_bitcoin_held_pct'],
      [('Today: each coin at its own current type', '', f"{TD['dust_share_coins'] * 100:.2f}", '', '', f"{TD['dust_share_supply'] * 100:.6f}")]
      + [(lab, f'{vb[k]:.2f}', f"{A[f'{k}|5|dust']['share_coins'] * 100:.2f}", f"{BD[f'all|{k}']['newly_own_coins'] * 100:.2f}",
          f"{A[f'{k}|5|dust']['newly_share_coins'] * 100:.2f}", f"{A[f'{k}|5|dust']['share_supply'] * 100:.6f}") for k, lab in SCHEMES[1:]])
    # payments
    rows2 = []
    for k, lab in SCHEMES:
        p = P[f'{k}|5']; fee = p['fee_sats'] * 1e-8 * usd
        rows2.append((lab, p['median_fee_share_under_100usd'] * 100, pc(p['median_fee_share_under_100usd']), f'modeled fee about ${fee:.2f}',
                      'grey' if k == 'taproot' else 'orange'))
    w('payments.csv', ['signature_type', 'virtual_bytes_per_input', 'modeled_fee_sats_at_5_sat_vb', 'fee_share_of_median_amount_under_100_usd_pct',
                       'recorded_amounts_with_fee_1pct_or_more_pct'],
      [(lab, f'{vb[k]:.2f}', f"{P[f'{k}|5']['fee_sats']:.0f}", f"{P[f'{k}|5']['median_fee_share_under_100usd'] * 100:.2f}",
        f"{P[f'{k}|5']['share_simple_outputs_paying_ge_1pct'] * 100:.2f}") for k, lab in SCHEMES])
    # every scheme and fee rate
    full = []
    for k, lab in SCHEMES:
        for r in (1, 5, 20, 100):
            a = A[f'{k}|{r}|dust']; c = A[f'{k}|{r}|costly']
            full.append((lab, r, f'{vb[k]:.2f}', f"{a['equivalent_taproot_feerate']:.1f}", f"{a['share_coins'] * 100:.2f}", f"{a['newly_share_coins'] * 100:.2f}",
                         f"{a['newly_share_supply'] * 100:.6f}", f"{c['newly_share_coins'] * 100:.2f}", f"{c['newly_share_supply'] * 100:.6f}"))
    w('all-schemes-and-fee-rates.csv', ['signature_type', 'fee_rate_sat_vb', 'virtual_bytes_per_input', 'taproot_equivalent_fee_rate_sat_vb',
                                        'dust_share_of_coins_pct', 'newly_dust_share_of_coins_pct', 'newly_dust_share_of_supply_pct',
                                        'newly_costly_share_of_coins_pct', 'newly_costly_share_of_supply_pct'], full)
    open(os.path.join(out, 'coins.svg'), 'w', encoding='utf-8').write(fit_text(svg_bars(*C1_T, rows1, C1_ALT, C1_N, ('t1', 'd1'))))
    open(os.path.join(out, 'payments.svg'), 'w', encoding='utf-8').write(fit_text(svg_bars(*C2_T, rows2, C2_ALT, C2_N, ('t2', 'd2'))))
    print('rebuilt', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
