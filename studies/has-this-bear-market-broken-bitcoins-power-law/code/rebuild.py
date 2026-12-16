#!/usr/bin/env python3
"""Rebuild every published table and chart of the Claim check on Bitcoin's power law (#160).

    python3 code/rebuild.py [<output folder>]          (reads data/price_close.json, update end as published)
    python3 code/rebuild.py --price <price_close.json> [--update-end YYYY-MM-DD] [<output folder>]

The price file is not redistributed (see data/README.md). It is the daily USD close in the format
{"start": <days after 2009-01-01>, "data": [close, ...]}.

1. Runs the frozen analysis, code/study160.py (sha256 3685e958..., frozen with protocol P160 in the batch manifest of
   December 9, 2026), exactly as run once on December 10, 2026 (scoring 2020-01-01 to 2026-12-08), and writes its
   result unchanged as tests.json. The outcome class comes from this run only.
2. Freshness update (protocol rule): the same code through --update-end (the last complete week before publication),
   written as update.json. It adds days; it never changes the class.
3. Exploratory checks added after the run, labelled as such on the page: month-end price as a multiple of the model
   line (residuals_monthly.csv), share of days inside the band and below the line by year (by_year.csv), 12-month
   forecast errors by origin year (by_origin_year.csv).
5. Reruns the frozen horizon follow-up code/study160h.py (P160h, frozen December 12, 2026, run once; a post-exploration
   follow-up, not independent confirmation) and writes horizons.json, identical to its frozen output, plus horizons.svg
   (typical miss by horizon) and before_after.svg (typical miss, forecasts made 2014-19 vs 2020-26; descriptive).
4. Draws multiple.svg (price as a multiple of the model line, 2010 to the update end, with the frozen band) and
   errors.svg (average forecast error at 12 and 24 months: power law, last price, drift).

Standard library only; output is byte-for-byte reproducible for a given price file.
"""
import argparse, csv, datetime as dt, json, math, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import study160 as S  # noqa: E402

CONF_START, CONF_END = dt.date(2020, 1, 1), dt.date(2026, 12, 8)
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', grid='#d8dee4', band='#e7eef7', c0='#c2571a', c1='#2f6fb3', c2='#7a8691'),
          'page': dict(bg=None, ink='var(--ink)', muted='var(--ink3)', grid='var(--rule)', band='var(--usd-soft, rgba(47,111,179,.14))',
                       c0='var(--btc)', c1='var(--usd)', c2='var(--ink3)')}
F = 'font-family="Inter, system-ui, sans-serif"'


def f1(v):
    return f'{v:.1f}'


def monthly(px, end):
    out = []
    for e in S.month_ends(dt.date(2010, 8, 1), end, px):
        r = math.log10(px[e]) - S.model(e)
        out.append([e.isoformat(), f'{10 ** S.model(e):.0f}', f'{10 ** r:.3f}', f'{r:.4f}'])
    if out and out[-1][0] != end.isoformat() and end in px:
        r = math.log10(px[end]) - S.model(end)
        out.append([end.isoformat(), f'{10 ** S.model(end):.0f}', f'{10 ** r:.3f}', f'{r:.4f}'])
    return out


def by_year(px, band, end):
    rows = []
    for y in range(2020, end.year + 1):
        ds = [d for d in px if d.year == y and CONF_START <= d <= end]
        if not ds:
            continue
        res = [math.log10(px[d]) - S.model(d) for d in ds]
        rows.append([y, len(ds), f'{100 * sum(band[0] <= r <= band[1] for r in res) / len(ds):.1f}',
                     f'{100 * sum(r < band[0] for r in res) / len(ds):.1f}', f'{100 * sum(r < 0 for r in res) / len(ds):.1f}',
                     f'{statistics.median(res):.3f}'])
    return rows


def by_origin_year(px, end, h=12):
    """Exploratory: mean absolute log10 error of the 12-month forecasts, grouped by the year of the forecast origin."""
    lp = {d: math.log10(px[d]) for d in px}
    groups = {}
    for o in S.month_ends(CONF_START, end, px):
        t = S.add_months(o, h)
        if t > end:
            continue
        while t not in px:
            t -= dt.timedelta(days=1)
        g = groups.setdefault(o.year, {'power_law': [], 'naive': []})
        g['power_law'].append(abs(S.model(t) - lp[t])); g['naive'].append(abs(lp[o] - lp[t]))
    return [[y, len(g['naive']), f'{statistics.fmean(g["power_law"]):.3f}', f'{statistics.fmean(g["naive"]):.3f}'] for y, g in sorted(groups.items())]


def multiple_svg(rows, band, start_score, W=600, theme='file', scale=1.0, bare=False):
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(120)) + z(10); B = z(46); L = z(64); R = z(14)
    H = T + z(330) + B
    lo, hi = -1.0, 1.4
    pts = [(dt.date.fromisoformat(r[0]), float(r[3])) for r in rows]
    t0, t1 = pts[0][0], pts[-1][0]
    x = lambda d: L + (W - L - R) * (d - t0).days / (t1 - t0).days
    y = lambda v: T + (H - T - B) * (hi - v) / (hi - lo)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else ' aria-labelledby="t d"') + '>']
    if not bare:
        s.append('<title id="t">Bitcoin price as a multiple of the 2019 power-law line</title>'
                 '<desc id="d">Month-end bitcoin price divided by the value of the power-law model published in 2019, on a log scale, '
                 f'from {t0:%B %Y} to {t1:%B %-d, %Y}, with the band that held 90% of days before 2020. From 2020 on, the price stayed '
                 f'mostly below the line and ended at {10 ** pts[-1][1]:.2f} times the line, below the band.</desc>')
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">Price as a multiple of the 2019 model</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">Month-end price ÷ power-law line, log scale</text>')
    ly = (0 if bare else z(76)) + z(4)
    s.append(f'<rect x="16" y="{ly}" width="{z(16)}" height="{z(16)}" fill="{th["band"]}" stroke="{th["c1"]}" stroke-width="1"/>'
             f'<text x="{16 + z(22)}" y="{ly + z(14)}" {F} font-size="{z(16)}" fill="{th["ink"]}">Band that held 90% of days before 2020</text>')
    s.append(f'<rect x="{x(start_score):.1f}" y="{T}" width="{W - R - x(start_score):.1f}" height="{H - T - B}" fill="none"/>')
    s.append(f'<rect x="{L}" y="{y(band[1]):.1f}" width="{W - L - R}" height="{y(band[0]) - y(band[1]):.1f}" fill="{th["band"]}"/>')
    for v, lab in ((-1.0, '0.1×'), (-math.log10(4), '0.25×'), (-math.log10(2), '0.5×'), (0.0, '1×'), (math.log10(2), '2×'),
                   (math.log10(5), '5×'), (1.0, '10×')):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{th["grid"]}" stroke-width="{2 if v == 0 else 1}"/>')
        s.append(f'<text x="{L - 8}" y="{y(v) + z(5):.1f}" {F} font-size="{z(15)}" fill="{th["muted"]}" text-anchor="end">{lab}</text>')
    for yr in (2012, 2016, 2020, 2024):
        d = dt.date(yr, 1, 1)
        s.append(f'<text x="{x(d):.1f}" y="{H - B + z(24)}" {F} font-size="{z(15)}" fill="{th["muted"]}" text-anchor="middle">{yr}</text>')
    xs = x(start_score)
    s.append(f'<line x1="{xs:.1f}" x2="{xs:.1f}" y1="{T}" y2="{H - B}" stroke="{th["ink"]}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    s.append(f'<text x="{xs + 6:.1f}" y="{T + z(16)}" {F} font-size="{z(14)}" fill="{th["ink"]}">Model published (2019)</text>')
    poly = ' '.join(f'{x(d):.1f},{y(max(lo, min(hi, v))):.1f}' for d, v in pts)
    s.append(f'<polyline points="{poly}" fill="none" stroke="{th["c0"]}" stroke-width="{3 * scale:.1f}" stroke-linejoin="round"/>')
    dl, vl = pts[-1]
    s.append(f'<circle cx="{x(dl):.1f}" cy="{y(vl):.1f}" r="{z(5)}" fill="{th["c0"]}"/>')
    s.append(f'<text x="{x(dl) - 8:.1f}" y="{y(vl) + z(24):.1f}" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}" text-anchor="end">{10 ** vl:.2f}× on {dl:%b %-d, %Y}</text>')
    if not bare:
        s.append(f'<text x="16" y="{H - z(8)}" {F} font-size="{z(13)}" fill="{th["muted"]}">Model: Burger (2019), parameters as published. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def errors_svg(h12, h24, W=600, theme='file', scale=1.0, bare=False):
    th = THEMES[theme]; z = lambda v: int(v * scale)
    series = [('power_law', 'Power law', 'c0'), ('naive', 'No change', 'c1'), ('drift', 'Growth rule', 'c2')]
    groups = [('12 months ahead', h12), ('24 months ahead', h24)]
    bh, gap = z(26), z(18)
    T = (0 if bare else z(72)) + z(40)
    H = T + len(groups) * (len(series) * bh + gap + z(22)) - gap + (0 if bare else z(24))
    L, R = 16, z(96)
    vmax = 0.42  # log10 scale of the bars
    x = lambda v: L + (W - L - R) * v / vmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"' + ('' if bare else ' aria-labelledby="t2 d2"') + '>']
    if not bare:
        s.append('<title id="t2">Average forecast miss, 2020 to 2026</title><desc id="d2">Average forecast error, as the factor by which forecasts missed the price, '
                 f'of the 2019 power law, "no change" (the last price) and a four-year growth rule. 12 months ahead: {pctmiss(h12["power_law"])}, {pctmiss(h12["naive"])} and {pctmiss(h12["drift"])}. '
                 f'24 months ahead: {pctmiss(h24["power_law"])}, {pctmiss(h24["naive"])} and {pctmiss(h24["drift"])}. Lower is better.</desc>')
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">Average forecast miss</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">Forecasts made each month-end, 2020–2026; lower is better</text>')
    lx, ly = 16, (0 if bare else z(72)) + z(6)
    for _, lab, c in series:
        s.append(f'<rect x="{lx}" y="{ly}" width="{z(16)}" height="{z(16)}" fill="{th[c]}"/><text x="{lx + z(22)}" y="{ly + z(14)}" {F} font-size="{z(16)}" fill="{th["ink"]}">{lab}</text>')
        lx += z(22 + 8.4 * len(lab) + 22)
    top = T
    for glab, g in groups:
        s.append(f'<text x="{L}" y="{top}" {F} font-size="{z(16)}" font-weight="650" fill="{th["ink"]}">{glab}</text>')
        top += z(8)
        for k, lab, c in series:
            v = g[k]
            s.append(f'<rect x="{L}" y="{top}" width="{x(v) - L:.1f}" height="{bh - z(5)}" fill="{th[c]}"/>')
            s.append(f'<text x="{x(v) + 6:.1f}" y="{top + bh / 2 + z(3):.1f}" {F} font-size="{z(15)}" fill="{th["ink"]}">{pctmiss(v)}</text>')
            top += bh
        top += gap + z(14)
    if not bare:
        s.append(f'<text x="16" y="{H - z(10)}" {F} font-size="{z(13)}" fill="{th["muted"]}">1.7× = off by a factor of 1.7, up or down. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def horizons_svg(res, W=600, theme='file', scale=1.0, bare=False):
    """P160h (post-exploration follow-up): average forecast miss by horizon, 6 to 48 months, 2019 line vs no change vs growth rule."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    hs = ['6', '12', '24', '36', '48']; Hd = res['horizons']
    series = [('power_law_2019', 'Power law (2019)', 'c0'), ('naive', 'No change', 'c1'), ('drift', 'Growth rule', 'c2')]
    T = (0 if bare else z(72)) + z(40); B_ = z(56); L, R = z(56), z(24); ph = z(260)
    H = T + ph + B_ + (0 if bare else z(24))
    vmax = 0.6
    x = lambda i: L + (W - L - R) * i / (len(hs) - 1)
    y = lambda v: T + ph * (1 - v / vmax)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"' + ('' if bare else ' aria-labelledby="t3 d3"') + '>']
    if not bare:
        s.append('<title id="t3">Average forecast miss by horizon, 2020 to 2026</title><desc id="d3">Typical forecast miss of the 2019 power law, "no change" and a four-year growth rule, for forecasts 6, 12, 24, 36 and 48 months ahead. Power law: '
                 + ', '.join(pctmiss(Hd[h]['mae_log10']['power_law_2019']) for h in hs) + '. No change: ' + ', '.join(pctmiss(Hd[h]['mae_log10']['naive']) for h in hs)
                 + '. The power law misses by more than no change at 6 months and by less from 12 months on. Lower is better.</desc>')
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">How far ahead matters</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">Typical forecast miss, forecasts made 2020–2026; lower is better</text>')
    lx, ly = 16, (0 if bare else z(72)) + z(6)
    for _, lab, c in series:
        s.append(f'<rect x="{lx}" y="{ly}" width="{z(16)}" height="{z(16)}" fill="{th[c]}"/><text x="{lx + z(22)}" y="{ly + z(14)}" {F} font-size="{z(16)}" fill="{th["ink"]}">{lab}</text>')
        lx += z(22 + 8.4 * len(lab) + 22)
    for v in (0.1, 0.2, 0.3, 0.4, 0.5):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{th["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(v) + z(5):.1f}" text-anchor="end" {F} font-size="{z(13)}" fill="{th["muted"]}">{pctmiss(v)}</text>')
    for i, h in enumerate(hs):
        s.append(f'<text x="{x(i):.1f}" y="{T + ph + z(24)}" text-anchor="middle" {F} font-size="{z(14)}" fill="{th["ink"]}">{h} mo</text>')
    s.append(f'<text x="{(L + W - R) / 2:.1f}" y="{T + ph + z(46)}" text-anchor="middle" {F} font-size="{z(13)}" fill="{th["muted"]}">How far ahead the forecast was made</text>')
    for k, lab, c in series:
        pts = ' '.join(f'{x(i):.1f},{y(Hd[h]["mae_log10"][k]):.1f}' for i, h in enumerate(hs))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{th[c]}" stroke-width="{z(3) if k == "power_law_2019" else z(2)}"/>')
        for i, h in enumerate(hs):
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(Hd[h]["mae_log10"][k]):.1f}" r="{z(5) if k == "power_law_2019" else z(4)}" fill="{th[c]}"/>')
    for i, h in enumerate(hs):
        v = Hd[h]['mae_log10']['power_law_2019']
        dy = -z(12) if h == '6' else z(22)
        s.append(f'<text x="{x(i):.1f}" y="{y(v) + dy:.1f}" text-anchor="middle" {F} font-size="{z(13)}" font-weight="650" fill="{th["c0"]}">{pctmiss(v)}</text>')
    if not bare:
        s.append(f'<text x="16" y="{H - z(10)}" {F} font-size="{z(13)}" fill="{th["muted"]}">Long horizons rest on one or two independent periods. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def before_after_svg(res, W=600, theme='file', scale=1.0, bare=False):
    """P160h descriptive: typical miss before (2014-19 forecasts, in sample for the line) and after (2020+), line vs no change."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    C = res['before_after_descriptive']; hs = [h for h in ('6', '12', '24', '36', '48') if h in C]
    rows = [(h, k, lab, c) for h in hs for k, lab, c in (('power_law_2019', 'Power law', 'c0'), ('naive', 'No change', 'c1'))]
    rh = z(24); T = (0 if bare else z(72)) + z(46); L, R = z(96), z(110)
    H = T + len(hs) * (2 * rh + z(36)) + z(10) + (0 if bare else z(24))
    vmax = 1.4
    x = lambda v: L + (W - L - R) * v / vmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"' + ('' if bare else ' aria-labelledby="t4 d4"') + '>']
    if not bare:
        s.append('<title id="t4">The line stayed about as accurate; no change got better</title><desc id="d4">Typical forecast miss for forecasts made in 2014 to 2019 (scored by the end of 2019) and in 2020 to 2026. The 2019 power law: '
                 + '; '.join(f'{h} months {pctmiss(C[h]["pre_2014_19"]["power_law_2019"])} then {pctmiss(C[h]["post_2020"]["power_law_2019"])}' for h in hs)
                 + '. No change: ' + '; '.join(f'{h} months {pctmiss(C[h]["pre_2014_19"]["naive"])} then {pctmiss(C[h]["post_2020"]["naive"])}' for h in hs) + '.</desc>')
    if th['bg']:
        s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    if not bare:
        s.append(f'<text x="16" y="{z(34)}" {F} font-size="{z(22)}" font-weight="650" fill="{th["ink"]}">The line held; the benchmark improved</text>')
        s.append(f'<text x="16" y="{z(60)}" {F} font-size="{z(16)}" fill="{th["muted"]}">Typical miss: hollow = forecasts made 2014–19, solid = 2020–26</text>')
    for v in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2):
        s.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{T - z(18)}" y2="{H - z(10) - (0 if bare else z(24))}" stroke="{th["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{x(v):.1f}" y="{T - z(24)}" text-anchor="middle" {F} font-size="{z(12)}" fill="{th["muted"]}">{pctmiss(v)}</text>')
    top = T
    for h in hs:
        s.append(f'<text x="16" y="{top + z(14)}" {F} font-size="{z(15)}" font-weight="650" fill="{th["ink"]}">{h} months ahead</text>')
        top += z(22)
        for k, lab, c in (('power_law_2019', 'Power law', 'c0'), ('naive', 'No change', 'c1')):
            a, b = C[h]['pre_2014_19'][k], C[h]['post_2020'][k]
            cy = top + rh / 2
            s.append(f'<text x="{L - 8}" y="{cy + z(5):.1f}" text-anchor="end" {F} font-size="{z(13)}" fill="{th["muted"]}">{lab}</text>')
            s.append(f'<line x1="{x(a):.1f}" x2="{x(b):.1f}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="{th[c]}" stroke-width="{z(3)}"/>')
            s.append(f'<circle cx="{x(a):.1f}" cy="{cy:.1f}" r="{z(6)}" fill="{th["bg"] or "none"}" stroke="{th[c]}" stroke-width="{z(2)}"/>')
            s.append(f'<circle cx="{x(b):.1f}" cy="{cy:.1f}" r="{z(6)}" fill="{th[c]}"/>')
            s.append(f'<text x="{max(x(a), x(b)) + z(10):.1f}" y="{cy + z(5):.1f}" {F} font-size="{z(13)}" fill="{th["ink"]}">{pctmiss(a)} → {pctmiss(b)}</text>')
            top += rh
        top += z(14)
    if not bare:
        s.append(f'<text x="16" y="{H - z(10)}" {F} font-size="{z(13)}" fill="{th["muted"]}">2014–19 is in sample for the 2019 line. Source: The Economic Node.</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def pctmiss(v):
    """Average absolute log10 error as a typical miss factor (10^v): 1.7× means the forecast was off by a factor of 1.7
    (70% too high, or the price 1.7 times higher than forecast)."""
    return f'{10 ** v:.1f}×'


# The freshness update shown on the published page (change with each reassessment, and redeposit the price file).
PUBLISHED_UPDATE_END = '2026-12-08'  # no update yet: equal to the confirmatory end


def build(price, update_end):
    px = S.load(price)
    conf = {'primary': S.run(px, CONF_START, CONF_END), 'sensitivity_origin_2009_01_01': S.run(px, CONF_START, CONF_END, dt.date(2009, 1, 1))}
    upd = {'primary': S.run(px, CONF_START, update_end)} if update_end > CONF_END else None
    end = update_end if upd else CONF_END
    band = conf['primary']['band_log10']
    return px, conf, upd, end, band


def reconcile(px, band, primary):
    """Check that the yearly table and the main result count the same days (fails loudly if not)."""
    ds = [d for d in px if CONF_START <= d <= CONF_END]
    outside = sum(not band[0] <= math.log10(px[d]) - S.model(d) <= band[1] for d in ds)
    assert len(ds) == primary['n_score_days'], (len(ds), primary['n_score_days'])
    assert abs((len(ds) - outside) / len(ds) - primary['share_days_inside_band']) < 1e-12, outside


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--price', default=os.path.join(HERE, '..', 'data', 'price_close.json'))
    ap.add_argument('--update-end', default=PUBLISHED_UPDATE_END)
    ap.add_argument('out', nargs='?', default=os.path.join(HERE, '..', 'outputs'))
    a = ap.parse_args(argv)
    out = os.path.abspath(a.out); os.makedirs(out, exist_ok=True)
    px, conf, upd, end, band = build(a.price, dt.date.fromisoformat(a.update_end))
    def wj(name, obj):
        with open(os.path.join(out, name), 'w') as f:
            json.dump(obj, f, indent=1, sort_keys=True); f.write('\n')
    def wc(name, head, rows):
        with open(os.path.join(out, name), 'w', newline='') as f:
            c = csv.writer(f, lineterminator='\n'); c.writerow(head); c.writerows(rows)
    wj('tests.json', conf)
    if upd:
        wj('update.json', upd)
    mrows = monthly(px, CONF_END)  # charts and tables stop at the confirmatory cutoff; any update is reported separately
    reconcile(px, band, conf['primary'])
    wc('residuals_monthly.csv', ['month_end', 'model_usd', 'price_multiple_of_model', 'log10_residual'], mrows)
    wc('by_year.csv', ['year', 'days', 'pct_inside_band', 'pct_below_band', 'pct_below_line', 'median_log10_residual'], by_year(px, band, CONF_END))
    wc('by_origin_year.csv', ['origin_year', 'origins_12m', 'mae_power_law_12m', 'mae_last_price_12m'], by_origin_year(px, CONF_END))
    H = (upd or conf)['primary']['horizons']
    with open(os.path.join(out, 'multiple.svg'), 'w') as f:
        f.write(multiple_svg(mrows, band, CONF_START))
    with open(os.path.join(out, 'errors.svg'), 'w') as f:
        f.write(errors_svg(conf['primary']['horizons']['12']['mae_log10'], conf['primary']['horizons']['24']['mae_log10']))
    # P160h (post-exploration follow-up, frozen Dec 12, 2026, run once): rerun exactly as frozen, through its fixed end day
    import study160h as SH
    h160 = SH.run(SH.load(a.price), dt.date(2026, 12, 8))
    with open(os.path.join(out, 'horizons.json'), 'w') as f:
        json.dump(h160, f, indent=1); f.write('\n')
    with open(os.path.join(out, 'horizons.svg'), 'w') as f:
        f.write(horizons_svg(h160))
    with open(os.path.join(out, 'before_after.svg'), 'w') as f:
        f.write(before_after_svg(h160))
    # Exploratory mechanism charts (chosen after the data were seen; see exploratory/README.md)
    ex = os.path.join(HERE, '..', 'exploratory')
    sys.path.insert(0, ex)
    import mechanism as MX, mechanism_svg as MS
    mj = os.path.join(out, 'mechanism.json')
    MX.main(['mechanism.py', os.path.join(HERE, '..', 'data', 'mechanism', 'bitview_month1.csv'), mj,
             os.path.join(HERE, '..', 'data', 'mechanism', 'bitview_month3_address_count_by_balance.csv')])
    M = json.load(open(mj)); os.remove(mj)
    with open(os.path.join(out, 'addresses.svg'), 'w') as f:
        f.write(MS.addresses_svg(M))
    with open(os.path.join(out, 'realized.svg'), 'w') as f:
        f.write(MS.realized_svg(M))
    print('outcome (confirmatory run):', conf['primary']['outcome'])
    if upd:
        print('update through', end, ':', f"{100 * upd['primary']['share_days_inside_band']:.1f}% of days in band")


if __name__ == '__main__':
    main(sys.argv[1:])
