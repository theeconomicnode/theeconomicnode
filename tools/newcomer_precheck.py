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
          'study_finding': 30, 'study_short_answer': 35, 'study_reader_question': 18, 'answer_ask': 18, 'study_search_title': 14, 'study_30s': 28, 'post': 60}
FIG = re.compile(r'\d[\d,.]*\s?(?:%|x|times|sats|BTC|bitcoin)?|\$\s?\d[\d,.]*')


LITTLE_KINDS = {'answer_page'}   # read by people who know a little Bitcoin (short_items.profile)
EVERYDAY_BITCOIN = re.compile(r'sats?|fee rates?|confirmations?', re.I)   # jargon to a newcomer, not to them; statistics words stay jargon for everyone


def jargon(t, kind=''):
    return [f'jargon "{m}"' for m in sorted({x.group(0).lower() for x in JARGON_RE.finditer(t)}) if not (kind in LITTLE_KINDS and EVERYDAY_BITCOIN.fullmatch(m))]


def advice(text, kind=''):
    """Everyday Bitcoin words to look at again in a text for readers who know a little Bitcoin. Never a reason to drop a draft."""
    t = re.sub(r'\s+', ' ', text or ''); return [x for x in jargon(t) if x not in jargon(t, kind)]


def problems(text, kind=''):
    t, out = re.sub(r'\s+', ' ', text or '').strip(), []
    out += jargon(t, kind)
    n = len(t.split())
    if kind in LIMITS and n > LIMITS[kind]: out.append(f'{n} words (aim for {LIMITS[kind]} or fewer)')
    if kind in ('chart_subtitle', 'chart_title') and re.search(r'[;:(]|\band\b.*\band\b', t): out.append('more than one clause (one clause, no brackets)')
    if kind in ('chart_title', 'study_title') and re.match(r'(?:extra|share|change|rise|ratio|count)\b', t, re.I): out.append('opens with a measure, not the subject')
    if kind in ('answer_part', 'answer_page'):  # answer-page texts: one idea per sentence (founder, Dec 23, 2026; NEWCOMER-WRITING.md "Answer texts")
        for sent in re.split(r'(?<=[.?!])\s+', t):
            if len(sent.split()) > 25: out.append(f'a sentence of {len(sent.split())} words (25 at most, one idea): "{sent[:40]}..."')
    if kind in ('answer_part', 'answer_page', 'study_finding', 'study_30s', 'chart_title', 'chart_caption'):
        out += [f'misread trigger: {m}' for m in misread_triggers(t)]
    if len(FIG.findall(t)) > 2 and kind not in ('chart_alt', 'answer_page'): out.append(f'{len(FIG.findall(t))} figures (two at most)')
    return out


# ---- misread triggers (founder, Dec 23, 2026: "fix misreads at the point of generation") ----
# Mined from ledger/READER-READS.jsonl.gz in the research repo (16,380 simulated reads, 2,967 flagged would_misread, base rate 18%).
# A text that contains one of these was misread more often than average, so the writer fixes it before any reader sees the draft.
# (NEWCOMER-WRITING.md "Misread triggers"; the writer step is reader_sim/WRITER-PROMPT-ANSWER.md.) People-word and "held back" ideas that
# looked likely were measured and are NOT rules: texts naming holders misread 2%, texts with "hide/held back/pushed" 11%.
NOT_PEOPLE = re.compile(r'not (?:people|holders|owners|investors|persons)|coins?, not|amounts?, not|counts? (?:coins|amounts)', re.I)
MISREAD_RULES = [
    # (name, pattern, applies only when this is absent, message)
    ('big coins', re.compile(r'\b(?:giant|biggest|largest|big)\s+(?:bitcoin\s+)?coins?\b', re.I), NOT_PEOPLE,
     'big/giant/largest coins misread 36% of the time (readers turn coins into rich holders): say "coins of 100 bitcoin or more" and add "coins, not people" in the same text'),
    ('choice verb', re.compile(r'\b(?:favou?red|prefer(?:red)?|liked|chose|busiest|acted|traded|trading|waited|waiting|decided|trusted)\b', re.I), NOT_PEOPLE,
     'verbs of choice or behaviour (favored, preferred, busiest, waited...) misread 27%: readers hear people deciding. Say what was counted: "appeared more often", "were spent more often"'),
    ('payments in dollars', re.compile(r'\bpayments?\b[^.]{0,30}\bdollars?\b|\bin dollars\b', re.I), re.compile(r'round', re.I),
     '"payments in dollars" misread 35% (read as people paying in dollars): say "amounts that were round dollar figures (like $20)"'),
    ('percent without base', re.compile(r'\babout \d+(?:\.\d+)? more\b|\d(?:\.\d+)?% of the time', re.I), re.compile(r'in every \d+|out of every \d+|of every \d+|per \d+', re.I),
     'a percent or "about N more" with no base misread 38%: write "N more in every 100 <what was counted>"'),
    ('ratio shorthand', re.compile(r'\b(?:turnover|multiples?|ratio)\b', re.I), None,
     'turnover / multiple / ratio misread 35%: write "was spent N times as often"'),
]


def misread_triggers(text):
    t = re.sub(r'\s+', ' ', text or '')
    return [msg for _n, pat, unless, msg in MISREAD_RULES if pat.search(t) and not (unless and unless.search(t))]


def main():
    a = sys.argv[1:]
    kind = a[a.index('--kind') + 1] if '--kind' in a else ''
    if '--items' in a:
        bad = 0
        for it in json.load(open(a[a.index('--items') + 1], encoding='utf-8')):
            p = problems(it['text'], it['kind'])
            if p: bad += 1; print(f'{it["id"]}: ' + '; '.join(p))
        print(f'{bad} text(s) fail the pre-check'); return 1 if bad else 0
    for x in advice(a[0], kind): print(f'advice: {x} (is it a word a casual Bitcoin user knows?)')
    p = problems(a[0], kind); print('\n'.join(p) or 'ok'); return 1 if p else 0


if __name__ == '__main__':
    sys.exit(main())
