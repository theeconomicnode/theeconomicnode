#!/usr/bin/env python3
"""Rebuild every published table and chart of the F23 study (the old change format).

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

1. Reads data/resultsf23.json, the output of the frozen analysis code/studyf23.py exactly as the confirmation run wrote it
   (every non-coinbase transaction outside the 1-in-100 discovery sample, in the three protocol windows).
2. Writes annual.csv (legacy share of identified change by year, with counts and mean weekly counts), weekly.csv (weekly
   non-legacy share of identified change), fees.csv (the labelled fee comparison) and tests.csv (H1 to H4).
3. Draws ratios.svg (2023-25 weekly counts as a multiple of 2019-20 for four transaction kinds), annual.svg (key chart: share of change still in the old format, by year, against the 80% and 70% lines),
   weekly.svg (2019 to 2020 weekly series around the two Bitcoin Core releases) and population.svg (mean weekly number of
   identifiable old-format transactions by year). The page versions are drawn by the page generator from the same functions.
   It also draws the two plain bar charts of the article: share.svg (key chart: share of change sent back to an old-style
   address in each tested year and in all six together) and count.svg (mean weekly number of identifiable old-format
   transactions, 2019-20 against 2023-25). Both show figures already in annual.csv and tests.csv; no new number.
Standard library only; no network, no randomness, fixed number formatting.
"""
import csv, datetime as dt, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', c0='#c2571a', c1='#2f6fb3', grid='#d0d7de'),
          'page': dict(bg='', ink='currentColor', muted='currentColor', c0='var(--c0, #c2571a)', c1='var(--c1, #2f6fb3)', grid='currentColor')}
FONT = 'font-family="Inter, system-ui, sans-serif"'
SRC = 'Source: The Economic Node.'
m = lambda s: s.replace('-', '−')

# Weeks per ISO year inside the protocol windows (W-A 2016-W01..2017-W39, W-B 2019-W02..2020-W52, W-C 2023-W01..2026-W48);
# the analysis assigns each window week to the ISO year of its Monday.
WIN = {'W-A': ('2016-W01', '2017-W39'), 'W-B': ('2019-W02', '2020-W52'), 'W-C': ('2023-W01', '2026-W48')}


def monday(w):
    y, n = w.split('-W'); return dt.date.fromisocalendar(int(y), int(n), 1)


def window_weeks():
    out = []
    for a, b in WIN.values():
        d = monday(a)
        while d <= monday(b):
            y, n, _ = d.isocalendar(); out.append(f'{y}-W{n:02d}'); d += dt.timedelta(days=7)
    return out


def weeks_per_year():
    c = {}
    for w in window_weeks():
        y = str(monday(w).isocalendar()[0]); c[y] = c.get(y, 0) + 1
    return c


def load():
    return json.load(open(os.path.join(DATA, 'resultsf23.json'), encoding='utf-8'))


def annual_rows(r):
    """[(year, legacy share %, n_R, weeks, mean weekly n_R, role)]; role: 'base' (W-A) or 'test'."""
    wk = weeks_per_year(); out = []
    for y, d in sorted(r['H1_annual_reported'].items()):
        out.append((int(y), 100 * d['legacy_share'], d['n_R'], wk[y], d['n_R'] / wk[y], 'base' if y in ('2016', '2017') else 'test'))
    return out


def weekly_rows(r, a='2019-W02', b='2020-W52'):
    return [(w, 100 * v) for w, v in sorted(r['weekly_nonlegacy_share'].items()) if a <= w <= b and v is not None]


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


def annual_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', pooled=None):
    """Dot chart by year, 0-100%, with the 80% (persistence) and 70% (clear erosion) lines; pooled = (share, lo, hi) drawn as a band."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(28); PH = z(220); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(44), z(16); n = len(rows); slot = (W - L - R) / n; vmin, vmax = 0, 100
    y = lambda v: T + PH * (vmax - max(min(v, vmax), vmin)) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('ta', 'da')); titles(s, title, sub, th, z, bare)
    for gv in (0, 20, 40, 60, 100):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 0 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}%</text>')
    s.append(f'<text x="{L - 6}" y="{y(80) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">80%</text>')   # the 80% tick has a dashed line, not a gridline
    for gv, lab in ((80, '80%: still the old format for four in five'), (70, '70%: clear erosion')):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["ink"]}" stroke-opacity="0.55" stroke-width="1.2" stroke-dasharray="5 4"/>')
        s.append(f'<text x="{W - R - 2}" y="{y(gv) + z(14):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}" paint-order="stroke" stroke="{th["bg"] or "Canvas"}" stroke-width="4">{lab}</text>')
    if pooled:
        p, lo, hi = pooled
        xs = [L + slot * (i + 0.5) for i, rw in enumerate(rows) if rw[5] == 'test']
        s.append(f'<rect x="{xs[0] - slot * 0.45:.1f}" y="{y(hi):.1f}" width="{xs[-1] - xs[0] + slot * 0.9:.1f}" height="{max(2, y(lo) - y(hi)):.1f}" fill="{th["c0"]}" fill-opacity="0.18"/>')
    for i, (yr, v, nr, wk, mean, role) in enumerate(rows):
        cx = L + slot * (i + 0.5); col = th['c0'] if role == 'test' else th['c1']
        s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{y(0):.1f}" y2="{y(v):.1f}" stroke="{col}" stroke-opacity="0.35" stroke-width="{max(2, z(3))}"/>')
        s.append(f'<circle cx="{cx:.1f}" cy="{y(v):.1f}" r="{z(6)}" fill="{col}"/>')
        s.append(f'<text x="{cx:.1f}" y="{y(v) - z(10):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["ink"]}">{v:.0f}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{yr}{"*" if yr == 2026 else ""}</text>')
    return foot(s, H, note or 'Share of identified change outputs in the old (legacy) format. Blue: baseline years. * January to November. ' + SRC, th, z, bare)


def weekly_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', marks=(), span=None):
    """Weekly line of the non-legacy share (%), with release marks [(week, label)] and a shaded event span (a, b)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(40); PH = z(200); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(40), z(12); n = len(rows); vmin, vmax = 0, 10
    idx = {w: i for i, (w, _) in enumerate(rows)}
    x = lambda i: L + (W - L - R) * i / (n - 1)
    y = lambda v: T + PH * (vmax - max(min(v, vmax), vmin)) / (vmax - vmin)
    s = []; head(s, W, H, title, desc, th, bare, ('tw', 'dw')); titles(s, title, sub, th, z, bare)
    if span and span[0] in idx and span[1] in idx:   # full week bins: half a week either side of the first and last weekly points
        hw = (W - L - R) / (n - 1) / 2; i0, i1 = idx[span[0]], idx[span[1]]; ie = i1 - 3   # last 4 weeks = event span, the 8 before = comparison
        a, m, b = x(i0) - hw, x(ie) - hw, x(i1) + hw
        s.append(f'<rect x="{a:.1f}" y="{T}" width="{m - a:.1f}" height="{PH}" fill="{th["grid"]}" fill-opacity="0.10"/>')
        s.append(f'<rect x="{m:.1f}" y="{T}" width="{b - m:.1f}" height="{PH}" fill="{th["grid"]}" fill-opacity="0.24"/>')
    for gv in (0, 5, 10):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 0 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}%</text>')
    s.append('<polyline points="' + ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, (_, v) in enumerate(rows)) + f'" fill="none" stroke="{th["c0"]}" stroke-width="{max(1.5, z(1.8))}"/>')
    for k, (w, lab) in enumerate(marks):
        if w in idx:
            xx = x(idx[w]); anc = 'end' if xx > W * 0.6 else 'start'; dx = -5 if anc == 'end' else 5
            s.append(f'<line x1="{xx:.1f}" x2="{xx:.1f}" y1="{T}" y2="{T + PH}" stroke="{th["ink"]}" stroke-opacity="0.65" stroke-dasharray="4 3"/>')
            s.append(f'<text x="{xx + dx:.1f}" y="{T - z(24) + k * z(16)}" text-anchor="{anc}" {FONT} font-size="{z(12)}" fill="{th["ink"]}">{lab}</text>')
    for i, (w, _) in enumerate(rows):
        if w.endswith('-W02') or w.endswith('-W27'):
            lab = ('Jan ' if w.endswith('-W02') else 'Jul ') + w[:4]
            s.append(f'<text x="{x(i):.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{lab}</text>')
    return foot(s, H, note or 'Weekly share of identified change NOT in the old format. Descriptive. ' + SRC, th, z, bare)


def columns_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Columns: rows [(label, value, role, text)]; role 'base' or 'test'."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    T = (0 if bare else z(84)) + z(16); PH = z(210); H = T + PH + z(40) + (0 if bare else z(26))
    L, R = z(44), z(12); n = len(rows); slot = (W - L - R) / n; vmax = 100 * math.ceil(max(v for _, v, _, _ in rows) / 100)
    y = lambda v: T + PH * (vmax - min(v, vmax)) / vmax
    s = []; head(s, W, H, title, desc, th, bare, ('tc', 'dc')); titles(s, title, sub, th, z, bare)
    for gv in range(0, vmax + 1, 100):
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 0 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{gv}k</text>')
    for i, (lab, v, role, txt) in enumerate(rows):
        cx = L + slot * (i + 0.5); bw = slot * 0.62; col = th['c0'] if role == 'test' else th['c1']
        s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{y(0) - y(v):.1f}" fill="{col}" rx="2"/>')
        s.append(f'<text x="{cx:.1f}" y="{y(v) - z(6):.1f}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["ink"]}">{txt}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{lab}</text>')
    return foot(s, H, note or 'Mean weekly count, thousands. Blue: baseline years. * January to November. ' + SRC, th, z, bare)


ANNUAL_T = ('About 19 in 20 went to the old change format', 'Share of identified change outputs in the old format, transactions paying from old-format addresses, by year')
WEEKLY_T = ('No detectable step when Bitcoin Core\'s change default switched', 'Weekly share of identified change in a non-legacy format, 2019 to 2020')
POP_T = ('Old-format transactions fell to an eighth of 2019–20', 'Identifiable old-format transactions per week, mean by year')


def pop_rows(r):
    return [(f"{y}{'*' if y == 2026 else ''}", mean / 1000, role, f'{mean / 1000:.0f}k' if mean >= 10000 else f'{mean / 1000:.1f}k')
            for y, v, nr, wk, mean, role in annual_rows(r)]


def ratio_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note=''):
    """Dot plot on a log scale: rows [(label, ratio, highlight)]; reference lines at 1 (no change) and 0.25 (the H3 line)."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    RH = z(46); T = (0 if bare else z(84)) + z(10); H = T + len(rows) * RH + z(40) + (0 if bare else z(26))
    L, R = 16, z(24); lo, hi = math.log10(0.05), math.log10(8)
    x = lambda v: L + (W - L - R) * (math.log10(v) - lo) / (hi - lo)
    s = []; head(s, W, H, title, desc, th, bare, ('tr', 'dr')); titles(s, title, sub, th, z, bare)
    bot = T + len(rows) * RH
    for gv in (0.1, 0.25, 0.5, 1, 2, 4):
        ref = gv in (0.25, 1)
        s.append(f'<line x1="{x(gv):.1f}" x2="{x(gv):.1f}" y1="{T}" y2="{bot}" stroke="{th["ink"] if ref else th["grid"]}" stroke-opacity="{0.6 if ref else 0.3}" stroke-width="{1.2 if ref else 1}"{' stroke-dasharray="5 4"' if ref else ''}/>')
        s.append(f'<text x="{x(gv):.1f}" y="{bot + z(18)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{"\u00d7" + (f"{gv:g}")}</text>')
    for i, (lab, v, hl) in enumerate(rows):
        ty = T + i * RH + z(14); cy = ty + z(18); col = th['c0'] if hl else th['c1']
        s.append(f'<text x="{L}" y="{ty}" {FONT} font-size="{z(13)}" fill="{th["ink"]}"><tspan font-weight="650">{lab}:</tspan> \u00d7{v:.2f}</text>')
        s.append(f'<line x1="{x(1):.1f}" x2="{x(v):.1f}" y1="{cy}" y2="{cy}" stroke="{col}" stroke-opacity="0.45" stroke-width="{max(2, z(3))}"/>')
        s.append(f'<circle cx="{x(v):.1f}" cy="{cy}" r="{z(6)}" fill="{col}"/>')
    return foot(s, H, note or 'Mean weekly count, 2023 to 2025, as a multiple of 2019 to 2020 (log scale). Dashed: x1 (no change) and x0.25. ' + SRC, th, z, bare)


RATIO_T = ('Old formats shrank, native SegWit grew', 'Weekly transactions in 2023 to 2025 as a multiple of 2019 to 2020, by kind')


def ratio_rows(r):
    c = r['H3']['context_ratios']
    return [('Old format, change identified (tested)', r['H3']['ratio_R_identified'], True), ('Old format, all two-output', c['leg2'], False),
            ('Any old-format input', c['legacy_any'], False), ('Native SegWit, two-output', c['seg2'], False)]


def _wrap(text, n):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return lines + ([cur] if cur else [])


def bars_svg(title, sub, rows, W=600, desc='', theme='file', scale=1.0, bare=False, note='', vmax=100.0, ticks=((0, '0%'), (50, '50%'), (100, '100%')), ids=('tb', 'db'), left=48, gaps=None):
    """Plain columns from zero: rows [(label, value, text, kind)] or None for a gap; kind 'main' (orange) or 'all' (grey).
    Title, subtitle and note wrap inside the image; bare=True (the page version) leaves them to the page."""
    th = THEMES[theme]; z = lambda v: int(v * scale)
    tl = [] if bare else _wrap(title, 43); sl = [] if bare else _wrap(sub, 70); nl = [] if bare else _wrap(note, 86)
    head_h = 0 if bare else 34 + 27 * (len(tl) - 1) + 26 + 18 * (len(sl) - 1) + 10
    T = head_h + z(30); PH = z(190); H = T + PH + z(34) + (0 if bare else 12 + 17 * len(nl))
    L, R = z(left), z(16); n = len(rows); slot = (W - L - R) / n
    y = lambda v: T + PH * (vmax - min(v, vmax)) / vmax
    s = []; head(s, W, H, title, desc, th, bare, ids)
    for i, l in enumerate(tl):
        s.append(f'<text x="16" y="{34 + 27 * i}" {FONT} font-size="22" font-weight="650" fill="{th["ink"]}">{l}</text>')
    for i, l in enumerate(sl):
        s.append(f'<text x="16" y="{34 + 27 * (len(tl) - 1) + 26 + 18 * i}" {FONT} font-size="14" fill="{th["muted"]}">{l}</text>')
    for gv, lab in ticks:
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{y(gv):.1f}" y2="{y(gv):.1f}" stroke="{th["grid"]}" stroke-opacity="{0.6 if gv == 0 else 0.22}" stroke-width="1"/>')
        s.append(f'<text x="{L - 6}" y="{y(gv) + z(4):.1f}" text-anchor="end" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{lab}</text>')
    for i, row in enumerate(rows):
        if row is None:
            if gaps and i in gaps:
                gx = L + slot * (i + 0.5)
                for k, part in enumerate(gaps[i].split('|')):
                    s.append(f'<text x="{gx:.1f}" y="{T + PH / 2 + z(15) * k:.1f}" text-anchor="middle" {FONT} font-size="{z(11)}" font-style="italic" fill="{th["muted"]}">{part}</text>')
            continue
        lab, v, txt, kind = row
        cx = L + slot * (i + 0.5); bw = min(slot * 0.66, z(120))
        col = th['c0'] if kind == 'main' else th['muted']
        s.append(f'<rect x="{cx - bw / 2:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{y(0) - y(v):.1f}" fill="{col}"{"" if kind == "main" else ' fill-opacity="0.75"'} rx="2"/>')
        s.append(f'<text x="{cx:.1f}" y="{y(v) - z(7):.1f}" text-anchor="middle" {FONT} font-size="{z(13)}" font-weight="650" fill="{th["ink"]}">{txt}</text>')
        s.append(f'<text x="{cx:.1f}" y="{T + PH + z(19)}" text-anchor="middle" {FONT} font-size="{z(12)}" fill="{th["muted"]}">{lab}</text>')
    for i, l in enumerate(nl):
        s.append(f'<text x="16" y="{T + PH + z(34) + 14 + 17 * i}" {FONT} font-size="13" fill="{th["muted"]}">{l}</text>')
    s.append('</svg>')
    return '\n'.join(s) + '\n'


# The two plain bar charts of the article (reading-order rebuild, December 21, 2026). Titles, subtitles and notes are
# final here, so standalone.py does not restate them.
SHARE_T = ('Change from old-style Bitcoin addresses went to that same kind 19 times in 20',
           "Share of change sent back to old-style addresses (Bitcoin's original kind), in transactions sent from them, by year")
SHARE_NOTE = ('Bitcoin transactions whose change could be told apart. 2021–22 not tested. *January to November. '
              'This counts transactions, not people. Source: theeconomicnode.com')
COUNT_T = ('Bitcoin transactions from old-style addresses became 8 times rarer',
           "Transactions per week sent from old-style addresses whose change could be told apart, average for 2019–20 and 2023–25")
COUNT_NOTE = ('Bitcoin transactions whose change could be told apart. This counts transactions, not people. '
              'Source: theeconomicnode.com')


def share_rows(r):
    """Tested years, a gap where 2021-22 were not tested, then all six years together (the H1 share)."""
    rows = [(f"{yr}{'*' if yr == 2026 else ''}", v, f'{v:.0f}%', 'main') for yr, v, nr, wk, mean, role in annual_rows(r) if role == 'test']
    return rows[:2] + [None] + rows[2:] + [None, ('All six years', 100 * r['H1']['pooled_legacy_share'], f"{100 * r['H1']['pooled_legacy_share']:.0f}%", 'all')]


def count_rows(r):
    """Mean weekly identified transactions in the two periods H3 compares: 2019-20 (W-B) and 2023-25."""
    ar = {yr: (nr, wk) for yr, v, nr, wk, mean, role in annual_rows(r)}
    out = []
    for lab, years in (('2019–20', (2019, 2020)), ('2023–25', (2023, 2024, 2025))):
        mean = sum(ar[y_][0] for y_ in years) / sum(ar[y_][1] for y_ in years)
        out.append((lab, mean / 1000, f'about {round(mean, -2):,.0f} a week', 'main'))
    return out


def main(out):
    os.makedirs(out, exist_ok=True)
    r = load()
    w = lambda name: csv.writer(open(os.path.join(out, name), 'w', newline='', encoding='utf-8'), lineterminator='\n')
    ar = annual_rows(r)
    t = w('annual.csv'); t.writerow(['iso_year', 'legacy_share_of_identified_change', 'identified_transactions', 'window_weeks', 'mean_weekly_identified', 'role'])
    for yr, v, nr, wk, mean, role in ar:
        t.writerow([yr, f'{v / 100:.6f}', nr, wk, f'{mean:.1f}', 'baseline (W-A, enters no test)' if role == 'base' else 'tested window (W-B or W-C)'])
    t = w('weekly.csv'); t.writerow(['iso_week', 'nonlegacy_share_of_identified_change'])
    for wk_, v in sorted(r['weekly_nonlegacy_share'].items()):
        t.writerow([wk_, '' if v is None else f'{v:.6f}'])
    t = w('fees.csv'); t.writerow(['iso_year', 'transactions', 'actual_fee_sats', 'hypothetical_fee_sats', 'estimated_difference_sats', 'difference_share_of_fees', 'actual_fee_usd', 'estimated_difference_usd'])
    for y, d in sorted(r['fees'].items()):
        t.writerow([y, d['n'], d['actual_fee_sats'], f"{d['hypothetical_fee_sats']:.0f}", f"{d['estimated_difference_sats']:.0f}", f"{d['difference_share_of_fees']:.4f}", f"{d['actual_fee_usd']:.0f}", f"{d['estimated_difference_usd']:.0f}"])
    t = w('tests.csv'); t.writerow(['test', 'outcome', 'detail'])
    h = r['H1']; t.writerow(['H1', h['outcome'], f"pooled legacy share {h['pooled_legacy_share']:.4f} ({h['ci']['lo']:.4f} to {h['ci']['hi']:.4f}); n {h['n_R']}"])
    h = r['H2']; p = h['placebos_W-B_weekly']
    t.writerow(['H2', h['outcome'], f"event rise {h['event_rise']:.4f}; placebo median {p['median']:.4f}, max {p['max']:.4f}, n {p['n']}; share at or above event {p['share_at_or_above_event']:.3f} (a rank)"])
    h = r['H3']; t.writerow(['H3', h['outcome'], f"ratio {h['ratio_R_identified']:.4f}; context leg2 {h['context_ratios']['leg2']:.4f}, legacy_any {h['context_ratios']['legacy_any']:.4f}, seg2 {h['context_ratios']['seg2']:.4f}"])
    for k in ('W-B', 'W-C'):
        h = r['H4'][k]; t.writerow([f'H4 {k}', 'episodic' if h['episodic'] else 'not episodic', f"largest rise {h['largest_rise_contribution']:.3f} of positive changes; {h['blocks']} four-week blocks; positive changes {h['positive_changes']} of {h['blocks'] - 1} changes between consecutive blocks; net {h['net_change_reported_only']:.4f} (reported only)"])
    del t
    h1 = r['H1']
    open(os.path.join(out, 'annual.svg'), 'w', encoding='utf-8').write(annual_svg(*ANNUAL_T, ar, pooled=(100 * h1['pooled_legacy_share'], 100 * h1['ci']['lo'], 100 * h1['ci']['hi']),
        desc='Legacy share of identified change by year: ' + '; '.join(f'{yr} {v:.1f}%' for yr, v, *_ in ar) + '.'))
    wr = weekly_rows(r)
    open(os.path.join(out, 'weekly.svg'), 'w', encoding='utf-8').write(weekly_svg(*WEEKLY_T, wr, marks=MARKS, span=('2020-W15', '2020-W26'),
        desc=f"Weekly non-legacy share of identified change, {wr[0][0]} {wr[0][1]:.1f}% to {wr[-1][0]} {wr[-1][1]:.1f}%; Bitcoin Core 0.19.0 (frozen comparison week 2019-W48; the release, Sunday November 24, 2019, fell in W47) and 0.20.0 (2020-W23) marked."))
    pr = pop_rows(r)
    open(os.path.join(out, 'population.svg'), 'w', encoding='utf-8').write(columns_svg(*POP_T, pr,
        desc='Mean weekly identifiable old-format transactions by year: ' + '; '.join(f'{lab} {txt}' for lab, _, _, txt in pr) + '.'))
    rr = ratio_rows(r)
    open(os.path.join(out, 'ratios.svg'), 'w', encoding='utf-8').write(ratio_svg(*RATIO_T, rr, desc='; '.join(f'{lab} x{v:.3f}' for lab, v, _ in rr) + '.'))
    sr = share_rows(r)
    open(os.path.join(out, 'share.svg'), 'w', encoding='utf-8').write(bars_svg(*SHARE_T, sr, note=SHARE_NOTE, ids=('ts', 'ds'), gaps={2: '2021–22|held out of|testing'},
        desc='Share of identified change sent back to an old-style address: ' + '; '.join(f'{x[0]} {x[1]:.1f}%' for x in sr if x) + '.'))
    cr = count_rows(r)
    open(os.path.join(out, 'count.svg'), 'w', encoding='utf-8').write(bars_svg(*COUNT_T, cr, note=COUNT_NOTE, ids=('tn', 'dn'), vmax=80.0,
        ticks=((0, '0'), (40, '40,000'), (80, '80,000')), left=62, desc='Mean weekly identifiable old-format transactions: ' + '; '.join(f'{x[0]} {x[2]}' for x in cr) + '.'))
    sys.path.insert(0, HERE)
    import standalone  # chart text that stands alone (distribution/WRITING-STANDARD.md section 3b)
    standalone.apply(out)
    print('outcomes:', r['H1']['outcome'], r['H2']['outcome'], r['H3']['outcome'])


MARKS = (('2019-W48', 'Core 0.19.0 (frozen week W48; released in W47)'), ('2020-W23', 'Core 0.20.0 (native SegWit change by default)'))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
