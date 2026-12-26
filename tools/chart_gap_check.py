#!/usr/bin/env python3
"""On-chart gap label check (founder, Dec 21 and Dec 26, 2026).

Any gap, blank or excluded period on a chart is labelled ON the chart in plain words ("held out of testing") so the chart works when
shared alone. The form (founder, Dec 26, 2026): a shaded band with a plain label.

A chart entry in study.json declares its gaps:  "gaps": [{"label": "held out of testing"}]
The chart's SVG must then hold a band, <rect class="gap-band" ...>, and a <text class="gap-label"> that carries the label.
FAIL: a declared gap with no band or no label, or a label in jargon. WARN: a chart whose drawn text speaks of a gap
(held out, excluded, no data, not tested) but declares none, so the writer either declares it or removes the words.
"""
import json, os, re, sys

JARGON = re.compile(r'hold-?out|out[- ]of[- ]sample|\bOOS\b|censored|NaN|\bnull\b', re.I)
GAP_WORDS = re.compile(r'held out|excluded|no data|not tested|left out|missing', re.I)
BAND = re.compile(r'<rect\b[^>]*class="[^"]*\bgap-band\b[^"]*"', re.I)
LABEL = re.compile(r'<text\b[^>]*class="[^"]*\bgap-label\b[^"]*"[^>]*>(.*?)</text>', re.I | re.S)


def _plain(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def check_chart(svg, gaps):
    """-> [(level, message)] for one chart's SVG text and its declared gaps (list of dicts, or None)."""
    out = []
    labels = [_plain(m) for m in LABEL.findall(svg)]
    if gaps:
        if not BAND.search(svg): out.append(('FAIL', 'declares a gap but the chart has no shaded band (rect class "gap-band")'))
        for g in gaps:
            want = (g.get('label') or '').strip()
            if not want: out.append(('FAIL', 'a declared gap has no label'))
            elif JARGON.search(want): out.append(('FAIL', f'gap label "{want}" is jargon; say it in plain words, like "held out of testing"'))
            elif not any(want.lower() in l.lower() for l in labels): out.append(('FAIL', f'gap label "{want}" is not drawn on the chart (text class "gap-label")'))
    else:
        drawn = _plain(' '.join(re.findall(r'<text\b[^>]*>(.*?)</text>', svg, re.S)))
        m = GAP_WORDS.search(drawn)
        if m and not BAND.search(svg): out.append(('WARN', f'its text says "{m.group(0)}" but no gap is declared; declare "gaps" in study.json and draw the band, or reword'))
    return out


def check_study(d):
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return []
    out = []
    for c in sj.get('charts') or []:
        f = c.get('file') or ''
        p = os.path.join(d, 'outputs', f)
        if not f.endswith('.svg') or not os.path.exists(p): continue
        for lvl, msg in check_chart(open(p, encoding='utf-8').read(), c.get('gaps')):
            out.append((lvl, f'{f}: {msg}'))
    return out


if __name__ == '__main__':
    bad = 0
    for d in sys.argv[1:]:
        for lvl, msg in check_study(d):
            print(f'{lvl} {d}: {msg}'); bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)
