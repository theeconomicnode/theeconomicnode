#!/usr/bin/env python3
"""
calendar_words.py: no wording that goes stale by the calendar (founder, December 28, 2026, triage of the ten live studies:
"now", "lately", "last full year" and "since" on data with a fixed end date; pattern 7).

A reused text (chart title, image text, caption, alt, finding, short answer, search text, card, bank or queued post of a
study) must not say "now", "lately", "recently", "last year", "this year", "currently", "today", "these days", "since"
without a named period in the same sentence: a year (2025), a range (2015-19), a month, or "in the year ...". A sentence
that names the period is fine ("Since 2015, ...", "Lately, in 2025-26, ...").

Reads the same texts as tools/vocabulary_check.py. A hit live on December 28, 2026 (content/calendar-grandfathered.json,
by hash) only warns; a new or changed hit fails.  python3 tools/calendar_words.py [--list] [--write-baseline]
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import vocabulary_check as vc

BASE = os.path.join(ROOT, 'content', 'calendar-grandfathered.json')
CAL = re.compile(r"\b(?:now|lately|recently|currently|nowadays|these days|at present|today|"
                 r"(?:last|this) (?:full )?(?:year|decade)|since (?:then|last|early|late|the (?:start|end|spring|summer|fall|winter))|ever since)\b", re.I)
PERIOD = re.compile(r"\b(?:19|20)\d\d\b|\b(?:January|February|March|April|June|July|August|September|October|November|December)\b|"
                    r"\bMay \d|\b(?:in|of|since|from|until|by) May\b|\b(?:Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.? \d|"
                    r"\b(?:the )?(?:halving|genesis block)\b|\bsince (?:the )?(?:Taproot|SegWit|launch|genesis)\b", re.I)
SKIP = re.compile(r"\b(?:right now|just now|now that|by now|for now)\b", re.I)   # not a time claim about the data
SENT = re.compile(r"(?<=[.!?])\s+|\n+")


def hits_in(text):
    out = []
    for s in SENT.split(text or ''):
        if re.match(r'\s*(?:id|slug|source|scheduled)\s*=', s): continue   # post metadata, not reader text
        for m in CAL.finditer(s):
            if SKIP.search(s[max(0, m.start() - 6):m.end() + 6]): continue
            if not PERIOD.search(s):
                out.append((m.group(0), s.strip()[:140]))
    return out


def scan(root=ROOT):
    try: base = set(json.load(open(os.path.join(root, 'content', 'calendar-grandfathered.json'))).get('hashes', []))
    except Exception: base = set()
    out = []
    for slug in sorted(d for d in os.listdir(os.path.join(root, 'studies')) if os.path.isfile(os.path.join(root, 'studies', d, 'study.json'))):
        for where, text in vc.study_texts(slug, root):
            for w, s in hits_in(text):
                h = hashlib.sha256(f'{slug}|{where}|{s}'.encode()).hexdigest()[:16]
                out.append(('WARN' if h in base else 'FAIL', slug, where, w, s, h))
    return out


def fmt(h): return f'{h[1]}: {h[2]}: "{h[3]}" with no period named in "{h[4]}": name the period ("in 2025", "2015-19")'


if __name__ == '__main__':
    found = scan()
    if '--write-baseline' in sys.argv:
        json.dump({'_about': 'Hits live on Dec 28, 2026 (warning only). Never add a hash by hand; fix the text instead.', 'hashes': sorted({h[5] for h in found})}, open(BASE, 'w'), indent=1)
    for h in found: print(h[0], fmt(h), h[5] if '--list' in sys.argv else '')
    print(f'{len(found)} calendar-word hits ({sum(h[0] == "FAIL" for h in found)} new)')
    sys.exit(1 if any(h[0] == 'FAIL' for h in found) else 0)
