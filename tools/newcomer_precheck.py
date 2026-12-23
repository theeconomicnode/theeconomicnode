#!/usr/bin/env python3
"""Cheap pre-check run by generators and writers BEFORE the comprehension gate (reader_sim/NEWCOMER-WRITING.md).

    python3 tools/newcomer_precheck.py "text" [--kind chart_subtitle]     or    --items items.json (output of short_items collect)

problems(text, kind) -> [str]. No AI call: a jargon list built from the gate's stop phrases, a one-clause rule for
subtitles, a define-in-the-title rule, and a figure count. A text that passes can still fail the gate; one that fails here
almost certainly would.
"""
import json, re, sys

JARGON = ['hour-old', 'sats', r'\bsat\b', 'difficulty reset', 'difficulty period', 'six-block', 'revealed', 'net of chance', 'beyond chance',
          'beyond what luck', 'placebo', 'made-up exchange', 'faint trace', 'percentage points?', '95% interval', r'\bmedian\b',
          'fee rates?', 'mining concentration', 'nearby ages', 'coins of each (?:age|size)', 'extra (?:share|spending)', r'\boutputs?\b',
          'multiples? of', 'same-age', 'velocity', 'utxo', 'hazard', 'confirmations?', r'\bnull\b', 'unresolved', 'ruled out', 'interval', 'point estimates?', 'controlled for', 'network-wide', 'coarse', 'near (?:its|their) floor']
JARGON_RE = re.compile('|'.join(JARGON), re.I)
LIMITS = {'chart_title': 14, 'chart_subtitle': 22, 'chart_caption': 40, 'chart_alt': 55, 'chart_search_title': 14, 'study_title': 14,
          'study_finding': 30, 'study_short_answer': 35, 'study_reader_question': 18, 'study_search_title': 14, 'study_30s': 28, 'post': 60}
FIG = re.compile(r'\d[\d,.]*\s?(?:%|x|times|sats|BTC|bitcoin)?|\$\s?\d[\d,.]*')


def problems(text, kind=''):
    t, out = re.sub(r'\s+', ' ', text or '').strip(), []
    out += [f'jargon "{m}"' for m in sorted({x.group(0).lower() for x in JARGON_RE.finditer(t)})]
    n = len(t.split())
    if kind in LIMITS and n > LIMITS[kind]: out.append(f'{n} words (aim for {LIMITS[kind]} or fewer)')
    if kind in ('chart_subtitle', 'chart_title') and re.search(r'[;:(]|\band\b.*\band\b', t): out.append('more than one clause (one clause, no brackets)')
    if kind in ('chart_title', 'study_title') and re.match(r'(?:extra|share|change|rise|ratio|count)\b', t, re.I): out.append('opens with a measure, not the subject')
    if kind in ('answer_part', 'answer_page'):  # answer-page texts: one idea per sentence (founder, Dec 23, 2026; NEWCOMER-WRITING.md "Answer texts")
        for sent in re.split(r'(?<=[.?!])\s+', t):
            if len(sent.split()) > 25: out.append(f'a sentence of {len(sent.split())} words (25 at most, one idea): "{sent[:40]}..."')
    if len(FIG.findall(t)) > 2 and kind not in ('chart_alt', 'answer_page'): out.append(f'{len(FIG.findall(t))} figures (two at most)')
    return out


def main():
    a = sys.argv[1:]
    kind = a[a.index('--kind') + 1] if '--kind' in a else ''
    if '--items' in a:
        bad = 0
        for it in json.load(open(a[a.index('--items') + 1], encoding='utf-8')):
            p = problems(it['text'], it['kind'])
            if p: bad += 1; print(f'{it["id"]}: ' + '; '.join(p))
        print(f'{bad} text(s) fail the pre-check'); return 1 if bad else 0
    p = problems(a[0], kind); print('\n'.join(p) or 'ok'); return 1 if p else 0


if __name__ == '__main__':
    sys.exit(main())
