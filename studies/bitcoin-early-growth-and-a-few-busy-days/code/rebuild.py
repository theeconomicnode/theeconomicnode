#!/usr/bin/env python3
"""Redraw every chart, and the table behind it, of the study page on how Bitcoin's recorded transactions were spread over days
in 2009 and 2010.

    python3 -I code/rebuild.py [<output folder>]          default: outputs/

Reads the locked run's own tables in data/ (results.json, windows.csv, months.csv, shape.csv)
and writes:
  share.csv, share.svg              days and transactions on busy ("burst") days, May 22 to December 31, 2010
  other_days.csv, other-days.svg    transactions a day outside the burst days, by month of 2010
  months.csv, months.svg            transactions by month of 2010, on burst days and on other days
  characteristics.csv               Table 4: the month table, with each column's denominator
  rules.csv                         the headline rule and the other rules tried
"Transactions" always means non-coinbase transactions. Standard library only; no network, no randomness.
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
FONT = 'font-family="Inter, system-ui, sans-serif"'
THEMES = {'file': dict(bg='#ffffff', ink='#1f2328', muted='#59636e', grid='#d0d7de', hi='#c2571a', lo='#9aa3ad', lo_op=1),
          'page': dict(bg='', ink='currentColor', muted='currentColor', grid='currentColor', hi='var(--c0, #c2571a)', lo='currentColor', lo_op=.38)}
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
SRC = 'Source: The Economic Node, from its own Bitcoin node.'
COUNTS = 'This counts transactions, not people or purchases. '

T1 = ('From late May to December 2010, most Bitcoin transactions fell on 25 days',
      'How many of the days were busy, and how many of the Bitcoin transactions fell on them')
T1_CAP = 'From late May to December 2010, a few very busy days, 25 in all, held most of the transactions that moved bitcoin. The other days held the rest.'
T1_ALT = 'Two bars for May 22 to December 31, 2010. The first shows that few days were unusually busy. The second shows that most transactions that moved bitcoin fell on those few days.'
T1_N = ('May 22 to December 31, 2010. Busy: at least 100 transactions and 3 times the usual day of the four weeks before. '
        'Leaves out entries that create new bitcoin. ' + COUNTS + SRC)

T2 = ('Ordinary days on Bitcoin got busier during 2010 too', 'Average number of transactions a day in each month of 2010, busy days left out')
T2_CAP = "Leave out the unusually busy days, and Bitcoin still recorded far more transactions a day in December 2010 than in January. The number dropped in November."
T2_ALT = 'One line shows Bitcoin transactions on an average day in 2010, busy days left out. It climbs through October, drops in November and ends the year at its highest.'
T2_N = 'Leaves out entries that create new bitcoin. ' + COUNTS + SRC

T3 = ('In July and November 2010, most Bitcoin transactions fell on unusually busy days', 'Transactions in each month of 2010, split into busy days and all other days')
T3_CAP = 'July and November 2010 stand out for Bitcoin transactions. In both months, most of them fell on unusually busy days.'
T3_ALT = 'Twelve columns show Bitcoin transactions in each month of 2010. November is by far the tallest and July is second. In both, most of the transactions were on unusually busy days.'
T3_N = 'Leaves out entries that create new bitcoin. ' + COUNTS + SRC


def rows(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def load():
    with open(os.path.join(DATA, 'results.json'), encoding='utf-8') as f:
        r = json.load(f)
    return r, {w['window']: w for w in rows('windows.csv')}, [m for m in rows('months.csv') if m['month'].startswith('2010')]


def share_rows(w):
    w3 = w['W3']; n = lambda k: int(w3[k])
    return [('Days', n('burst_days'), n('days')), ('Transactions', n('transactions_burst_days'), n('transactions'))]


def other_rows(months):
    """(month, transactions on other days, number of other days, a day)"""
    out = []
    for m in months:
        t, d = int(m['transactions_other_days']), int(m['days']) - int(m['burst_days'])
        out.append((m['month'], t, d, t / d))
    return out


def head(W, H, title, desc, th, bare, ids):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"'
         + ('' if bare else f' aria-labelledby="{ids}t {ids}d"') + '>' + ('' if bare else f'<title id="{ids}t">{title}</title><desc id="{ids}d">{desc}</desc>')]
    if th['bg']: s.append(f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>')
    return s


def text(x, y, t, size, fill, anchor='start', weight=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}"' + (f' font-weight="{weight}"' if weight else '')
            + (f' text-anchor="{anchor}"' if anchor != 'start' else '') + f' fill="{fill}">{t}</text>')


def wrap(t, budget):
    out, cur = [], ''
    for w in t.split():
        if cur and len(cur) + 1 + len(w) > budget: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]


def framed(W, plot_h, tt, desc, note, ids, theme, bare, draw):
    """title, subtitle, plot, note. draw(s, th, top) writes the plot, which is plot_h high."""
    th = THEMES[theme]
    if bare:
        s = head(W, plot_h, *tt[:1], desc, th, True, ids); draw(s, th, 0)
        return '\n'.join(s + ['</svg>']) + '\n'
    tl, sl, nl = wrap(tt[0], int((W - 32) / 11.2)), wrap(tt[1], int((W - 32) / 6.9)), wrap(note, int((W - 32) / 6.4))
    y0 = 34 + 24 * (len(tl) - 1); y1 = y0 + 24 + 17 * (len(sl) - 1); top = y1 + 14
    H = top + plot_h + 16 + 16 * len(nl)
    s = head(W, H, tt[0], desc, th, False, ids)
    span = lambda ls, dy: ls[0] if len(ls) == 1 else ''.join(f'<tspan x="16" dy="{0 if i == 0 else dy}">{x}</tspan>' for i, x in enumerate(ls))
    s.append(f'<text x="16" y="34" {FONT} font-size="20" font-weight="650" fill="{th["ink"]}">{span(tl, 24)}</text>')
    s.append(f'<text x="16" y="{y0 + 24}" {FONT} font-size="13" fill="{th["muted"]}">{span(sl, 17)}</text>')
    draw(s, th, top)
    s.append(f'<text x="16" y="{top + plot_h + 18}" {FONT} font-size="12" fill="{th["muted"]}">{span(nl, 16)}</text>')
    return '\n'.join(s + ['</svg>']) + '\n'


def share_svg(data, W=600, theme='file', bare=False):
    ph = 176
    def draw(s, th, top):
        x0, bw = 16, W - 32
        for i, (lab, a, n) in enumerate(data):
            y = top + 26 + i * 76; f = a / n; wa = bw * f
            s.append(text(x0, y - 8, f'{lab}: {a:,} of {n:,}', 13, th['ink'], weight='600'))
            s.append(f'<rect x="{x0}" y="{y}" width="{bw}" height="34" fill="{th["lo"]}" fill-opacity="{th["lo_op"]}"/>')
            s.append(f'<rect x="{x0}" y="{y}" width="{wa:.1f}" height="34" fill="{th["hi"]}"/>')
            s.append(text(x0 + wa + 8, y + 22, f'{100 * f:.0f} of every 100', 13, th['ink'], weight='600'))
        y = top + 160
        s.append(f'<rect x="{x0}" y="{y - 10}" width="11" height="11" fill="{th["hi"]}"/>'); s.append(text(x0 + 16, y, 'On the 25 busy days', 12, th['ink']))
        s.append(f'<rect x="{x0 + 150}" y="{y - 10}" width="11" height="11" fill="{th["lo"]}" fill-opacity="{th["lo_op"]}"/>'); s.append(text(x0 + 166, y, 'All other days', 12, th['ink']))
    return framed(W, ph, T1, T1_ALT, T1_N, 's', theme, bare, draw)


def axis(s, th, x0, x1, y, ticks, fmt):
    for v in ticks:
        s.append(f'<line x1="{x0}" x2="{x1}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{th["grid"]}" stroke-opacity="{.6 if v == 0 else .3}" stroke-width="1"/>')
        s.append(text(x0 - 6, y(v) + 4, fmt(v), 12, th['muted'], 'end'))


def other_svg(data, W=600, theme='file', bare=False):
    ph = 262
    def draw(s, th, top):
        x0, x1 = 44, W - 22; y = lambda v: top + 24 + 200 * (1 - v / 400)
        axis(s, th, x0, x1, y, (0, 100, 200, 300, 400), lambda v: f'{v}')
        x = lambda i: x0 + 14 + (x1 - x0 - 28) * i / 11
        s.append('<polyline fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round" points="%s"/>'
                 % (th['hi'], ' '.join(f'{x(i):.1f},{y(r[3]):.1f}' for i, r in enumerate(data))))
        for i, r in enumerate(data):
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(r[3]):.1f}" r="3.5" fill="{th["hi"]}"/>')
            if W >= 500 or i % 2 == 1 or i == 0: s.append(text(x(i), top + 244, MON[i], 12, th['ink'], 'middle'))
            if i in (0, 5, 9, 10, 11):
                s.append(text(x(i), y(r[3]) + (20 if i == 10 else -10), f'{r[3]:.0f}', 12, th['ink'], 'middle', '600'))
    return framed(W, ph, T2, T2_ALT, T2_N, 'o', theme, bare, draw)


def months_svg(months, W=600, theme='file', bare=False):
    ph = 292
    def draw(s, th, top):
        x0, x1 = 58, W - 12; y = lambda v: top + 48 + 200 * (1 - v / 60000)
        s.append(f'<rect x="16" y="{top + 4}" width="11" height="11" fill="{th["hi"]}"/>'); s.append(text(32, top + 14, 'Busy days', 12, th['ink']))
        s.append(f'<rect x="116" y="{top + 4}" width="11" height="11" fill="{th["lo"]}" fill-opacity="{th["lo_op"]}"/>'); s.append(text(132, top + 14, 'All other days', 12, th['ink']))
        axis(s, th, x0, x1, y, (0, 20000, 40000, 60000), lambda v: f'{v:,}')
        slot = (x1 - x0) / 12
        for i, m in enumerate(months):
            on, off = int(m['transactions_burst_days']), int(m['transactions_other_days']); bx, bw = x0 + slot * i + slot * .16, slot * .68
            if off: s.append(f'<rect x="{bx:.1f}" y="{y(off):.1f}" width="{bw:.1f}" height="{y(0) - y(off):.1f}" fill="{th["lo"]}" fill-opacity="{th["lo_op"]}"/>')
            if on: s.append(f'<rect x="{bx:.1f}" y="{y(on + off):.1f}" width="{bw:.1f}" height="{y(off) - y(on + off):.1f}" fill="{th["hi"]}"/>')
            if W >= 500 or i % 2 == 0: s.append(text(bx + bw / 2, top + 268, MON[i], 12, th['ink'], 'middle'))
            if i in (6, 10): s.append(text(bx + bw / 2, y(on + off) - 6, f'{on + off:,}', 12, th['ink'], 'middle', '600'))
    return framed(W, ph, T3, T3_ALT, T3_N, 'm', theme, bare, draw)


def rule_rows(r):
    names = [('Main rule: 3 times the usual day', r['primary'])] + [(n, r['sensitivity'][k]) for k, n in (
        ('S1_2x', '2 times the usual day'), ('S2_5x', '5 times the usual day'), ('S3_clean_median', 'Usual day worked out without earlier busy days'),
        ('S4_two_sided', 'Usual day from the four weeks before and after'), ('S5_from_12_oct', 'Earlier period starts October 12, 2009'))]
    return [(n, v['burst_days_w3'], f"{100 * v['C']:.1f}", f"{v['R']:.1f}", v['outcome']) for n, v in names]


def main(out):
    r, w, months = load(); os.makedirs(out, exist_ok=True)
    def table(name, head_, data):
        with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as f: csv.writer(f, lineterminator='\n').writerows([head_] + [list(x) for x in data])
    def svg(name, t):
        with open(os.path.join(out, name), 'w', encoding='utf-8') as f: f.write(t)
    sh, ot = share_rows(w), other_rows(months)
    table('share.csv', ['unit', 'on_burst_days', 'all', 'share_pct'], [(a, b, c, f'{100 * b / c:.1f}') for a, b, c in sh])
    table('other_days.csv', ['month', 'transactions_other_days', 'other_days', 'transactions_a_day'], [(a, b, c, f'{d:.1f}') for a, b, c, d in ot])
    table('months.csv', list(months[0]), [list(m.values()) for m in months])
    ch = rows('shape.csv'); table('characteristics.csv', list(ch[0]), [list(m.values()) for m in ch])
    table('rules.csv', ['rule', 'burst_days', 'pct_of_transactions_on_burst_days', 'times_as_many_a_day_on_other_days', 'outcome'], rule_rows(r))
    svg('share.svg', share_svg(sh)); svg('other-days.svg', other_svg(ot)); svg('months.svg', months_svg(months))
    print('rebuilt', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'outputs'))
