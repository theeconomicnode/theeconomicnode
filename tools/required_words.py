#!/usr/bin/env python3
"""
required_words.py: the words a finding cannot travel without (founder, December 28, 2026, triage pattern 1: scope dropped as a
sentence travels; the article carries "spent alone", "of the same age", the fee price, and the finding sentence, caption, card or
post leaves it out).

content/study-vocabulary.json lists, per study, `require` rules: {when, must, say, source}. In any text of the study that carries
its results (tools/vocabulary_check.py study_texts: chart titles and image text, captions, alt, reused fields, bank, queued posts),
a unit of text (one sentence-group between blank lines or triple quotes) that matches `when` must also match `must`.
Hits live on December 28, 2026 are in content/required-grandfathered.json and warn; new or changed hits fail.

  python3 tools/required_words.py [--list] [--write-baseline]
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import vocabulary_check as vc

VOCAB = os.path.join(ROOT, 'content', 'study-vocabulary.json')
BASE = os.path.join(ROOT, 'content', 'required-grandfathered.json')
UNIT = re.compile(r'"""|\n\s*\n|^\s*(?:text|claim|alt|body|support)\s*=\s*', re.M)


def rules_of(path=VOCAB):
    v = json.load(open(path, encoding='utf-8'))
    return {k: [(re.compile(r['when'], re.I), re.compile(r['must'], re.I), r['say'], r.get('source', '')) for r in x.get('require', [])]
            for k, x in v.items() if not k.startswith('_') and x.get('require')}


def scan(root=ROOT):
    rules = rules_of(os.path.join(root, 'content', 'study-vocabulary.json'))
    try: base = set(json.load(open(os.path.join(root, 'content', 'required-grandfathered.json'))).get('hashes', []))
    except Exception: base = set()
    out = []
    for slug, rs in rules.items():
        for where, text in vc.study_texts(slug, root):
            for unit in UNIT.split(text):
                u = re.sub(r'\s+', ' ', unit).strip()
                if len(u) < 15: continue
                for when, must, say, src in rs:
                    if when.search(u) and not must.search(u):
                        h = hashlib.sha256(f'{slug}|{where}|{u[:200]}'.encode()).hexdigest()[:16]
                        out.append(('WARN' if h in base else 'FAIL', slug, where, u[:150], say, src, h))
    return out


def fmt(h): return f'{h[1]}: {h[2]}: "{h[3]}" leaves out what the claim cannot travel without: {h[4]} ({h[5]})'


if __name__ == '__main__':
    found = scan()
    if '--write-baseline' in sys.argv:
        json.dump({'_about': 'Hits live on Dec 28, 2026 (warning only). Never add a hash by hand; fix the text instead.', 'hashes': sorted({h[6] for h in found})}, open(BASE, 'w'), indent=1)
    for h in found: print(h[0], fmt(h), h[6] if '--list' in sys.argv else '')
    print(f'{len(found)} required-word hits ({sum(h[0] == "FAIL" for h in found)} new)')
    sys.exit(1 if any(h[0] == 'FAIL' for h in found) else 0)
