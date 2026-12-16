"""Charts for the exploratory mechanism checks (v2). Standard library only. MIT licence.

addresses_svg: addresses holding bitcoin against the adoption line of Santostasi & Perrenod (2026).
realized_svg: realized price as a multiple of the level implied by address count (link fitted on 2010-2019).
Both read exploratory/results/mechanism.json.
"""
import datetime as dt, math

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', grid='#d8dee4', band='#e7eef7', c0='#c2571a', c1='#2f6fb3', c2='#7a8691'),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', grid='var(--rule)', band='var(--usd-soft, rgba(47,111,179,.14))',
                       c0='var(--btc)', c1='var(--usd)', c2='var(--ink3)')}
F = 'font-family="Inter, system-ui, sans-serif"'


def _frame(W, H, th, bare, title, desc):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else ' aria-labelledby="t d"') + '>']
    if not bare:
        s.append(f'<title id="t">{title}</title><desc id="d">{desc}</desc>')
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    return s


def addresses_svg(M, W=600, theme='file', scale=1.0, bare=False):
    th = THEMES[theme]; z = lambda v: int(v * scale)
    rows = [r for r in M['addresses_vs_paper_line_monthly'] if r['month_end'] >= '2012-01-01']
    T = (0 if bare else z(84)) + z(40); B = z(46); L = z(70); R = z(14); H = T + z(300) + B
    lo, hi = 6.0, math.log10(2e8)
    d0 = dt.date.fromisoformat(rows[0]['month_end']); d1 = dt.date.fromisoformat(rows[-1]['month_end'])
    x = lambda d: L + (W - L - R) * (d - d0).days / (d1 - d0).days
    y = lambda v: T + (H - T - B) * (hi - math.log10(v)) / (hi - lo)
    last = rows[-1]
    s = _frame(W, H, th, bare, 'Addresses holding bitcoin against the power-law adoption line',
               f'Month-end count of addresses holding bitcoin, 2012 to {d1:%B %Y}, log scale, with the adoption line from Santostasi and Perrenod (2026). '
               f'The count followed the line until about 2021, then fell behind; in {d1:%B %Y} it was {last["addresses"] / 1e6:.0f} million, against {last["paper_line"] / 1e6:.0f} million on the line.')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">Addresses fell behind the adoption line</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">Addresses holding bitcoin, month-end, log scale</text>')
    ly = (0 if bare else z(76)) + z(4)
    s.append(f'<line x1="16" x2="{16 + z(24)}" y1="{ly + z(9)}" y2="{ly + z(9)}" stroke="{th["c0"]}" stroke-width="{3 * scale:.1f}"/>'
             f'<text x="{16 + z(30)}" y="{ly + z(14)}" {F} font-size="{z(15)}" fill="{th["ink"]}">Addresses</text>'
             f'<line x1="{16 + z(130)}" x2="{16 + z(154)}" y1="{ly + z(9)}" y2="{ly + z(9)}" stroke="{th["c2"]}" stroke-width="{2 * scale:.1f}" stroke-dasharray="6 4"/>'
             f'<text x="{16 + z(160)}" y="{ly + z(14)}" {F} font-size="{z(15)}" fill="{th["ink"]}">Adoption line (2026 paper)</text>')
    for v, lab in ((1e6, '1M'), (1e7, '10M'), (3e7, '30M'), (1e8, '100M')):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{th["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{y(v) + z(5):.1f}" {F} font-size="{z(15)}" fill="{th["muted"]}" text-anchor="end">{lab}</text>')
    for yr in (2014, 2018, 2022, 2026):
        s.append(f'<text x="{x(dt.date(yr, 1, 1)):.1f}" y="{H - B + z(24)}" {F} font-size="{z(15)}" fill="{th["muted"]}" text-anchor="middle">{yr}</text>')
    pl = ' '.join(f'{x(dt.date.fromisoformat(r["month_end"])):.1f},{y(r["paper_line"]):.1f}' for r in rows)
    s.append(f'<polyline points="{pl}" fill="none" stroke="{th["c2"]}" stroke-width="{2 * scale:.1f}" stroke-dasharray="6 4"/>')
    pa = ' '.join(f'{x(dt.date.fromisoformat(r["month_end"])):.1f},{y(r["addresses"]):.1f}' for r in rows)
    s.append(f'<polyline points="{pa}" fill="none" stroke="{th["c0"]}" stroke-width="{3 * scale:.1f}" stroke-linejoin="round"/>')
    s.append(f'<circle cx="{x(d1):.1f}" cy="{y(last["addresses"]):.1f}" r="{z(5)}" fill="{th["c0"]}"/>')
    s.append(f'<text x="{x(d1) - 8:.1f}" y="{y(last["addresses"]) + z(24):.1f}" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}" text-anchor="end">{last["addresses"] / 1e6:.0f}M; line {last["paper_line"] / 1e6:.0f}M</text>')
    if not bare:
        s.append(f'<text x="16" y="{H - z(8)}" {F} font-size="{z(13)}" fill="{th["muted"]}">Addresses: Bitview (CC BY). Line: Santostasi and Perrenod (2026). Exploratory. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def realized_svg(M, W=600, theme='file', scale=1.0, bare=False):
    th = THEMES[theme]; z = lambda v: int(v * scale)
    rows = M['metcalfe_out_of_sample']['fit_to_2019']['series']
    T = (0 if bare else z(84)) + z(40); B = z(46); L = z(64); R = z(14); H = T + z(300) + B
    lo, hi = math.log10(0.25), math.log10(8)
    d0 = dt.date.fromisoformat(rows[0]['month_end']); d1 = dt.date.fromisoformat(rows[-1]['month_end'])
    x = lambda d: L + (W - L - R) * (d - d0).days / (d1 - d0).days
    y = lambda v: T + (H - T - B) * (hi - math.log10(v)) / (hi - lo)
    last = rows[-1]
    s = _frame(W, H, th, bare, 'Realized price as a multiple of the level implied by address count',
               f'Month-end realized price divided by the level that address count implies on a link fitted to 2010-2019, {d0:%Y} to {d1:%B %Y}, log scale. '
               f'It ended at {last["realized_ratio"]:.1f} times the implied level.')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">Value kept growing without the addresses</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">Realized price ÷ level implied by address count, log scale</text>')
    xs = x(dt.date(2020, 1, 1))
    s.append(f'<line x1="{xs:.1f}" x2="{xs:.1f}" y1="{T}" y2="{H - B}" stroke="{th["ink"]}" stroke-width="1.5" stroke-dasharray="5 4"/>'
             f'<text x="{xs - 6:.1f}" y="{T - z(10)}" {F} font-size="{z(14)}" fill="{th["ink"]}" text-anchor="end">Link fitted to here</text>')
    xe = x(dt.date(2024, 1, 11))
    s.append(f'<line x1="{xe:.1f}" x2="{xe:.1f}" y1="{T}" y2="{H - B}" stroke="{th["muted"]}" stroke-width="1" stroke-dasharray="2 3"/>'
             f'<text x="{xe - 6:.1f}" y="{T + z(16)}" {F} font-size="{z(14)}" fill="{th["muted"]}" text-anchor="end">US spot ETFs</text>')
    for v, lab in ((0.25, '0.25×'), (0.5, '0.5×'), (1, '1×'), (2, '2×'), (4, '4×'), (8, '8×')):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{th["grid"]}" stroke-width="{2 if v == 1 else 1}"/>')
        s.append(f'<text x="{L - 8}" y="{y(v) + z(5):.1f}" {F} font-size="{z(15)}" fill="{th["muted"]}" text-anchor="end">{lab}</text>')
    for yr in (2016, 2019, 2022, 2025):
        s.append(f'<text x="{x(dt.date(yr, 1, 1)):.1f}" y="{H - B + z(24)}" {F} font-size="{z(15)}" fill="{th["muted"]}" text-anchor="middle">{yr}</text>')
    p = ' '.join(f'{x(dt.date.fromisoformat(r["month_end"])):.1f},{y(max(0.25, min(8, r["realized_ratio"]))):.1f}' for r in rows)
    s.append(f'<polyline points="{p}" fill="none" stroke="{th["c1"]}" stroke-width="{3 * scale:.1f}" stroke-linejoin="round"/>')
    s.append(f'<circle cx="{x(d1):.1f}" cy="{y(last["realized_ratio"]):.1f}" r="{z(5)}" fill="{th["c1"]}"/>')
    s.append(f'<text x="{x(d1) - 8:.1f}" y="{y(last["realized_ratio"]) - z(12):.1f}" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}" text-anchor="end">{last["realized_ratio"]:.1f}× in {d1:%b %Y}</text>')
    if not bare:
        s.append(f'<text x="16" y="{H - z(8)}" {F} font-size="{z(13)}" fill="{th["muted"]}">Data: Bitview (CC BY). Exploratory. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


if __name__ == '__main__':
    # python3 -I exploratory/mechanism_svg.py exploratory/results/mechanism.json exploratory/
    import json, os, sys
    M = json.load(open(sys.argv[1]))
    open(os.path.join(sys.argv[2], 'addresses.svg'), 'w').write(addresses_svg(M))
    open(os.path.join(sys.argv[2], 'realized.svg'), 'w').write(realized_svg(M))
