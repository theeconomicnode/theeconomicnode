"""Short addresses for studies, theeconomicnode.com/s/<code>/ (founder, Dec 16, 2026: post links must not show internal
study numbers). <code> is the study's "short" in studies.json, or else made from its slug: lower-case words, no digits.
The four numeric links used before that day (/s/1/, /s/9/, /s/16/, /s/20/) keep redirecting (LEGACY)."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEGACY = {'1': 'does-anyone-price-in-bitcoin', '16': 'small-bitcoin-coins-are-spent-more-often',
          '9': 'big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', '20': 'when-bitcoin-blocks-come-slower-fees-rise'}
SKIP = {'a', 'an', 'the', 'of', 'in', 'on', 'and', 'or', 'but', 'to', 'is', 'are', 'do', 'does', 'did', 'when', 'what', 'who',
        'why', 'how', 'has', 'have', 'its', 'it', 'as', 'by', 'for', 'at', 'with', 'bitcoin', 'bitcoins', 'btc'}


def code_for(entry):
    """The short code of a studies.json entry."""
    if entry.get('short'): return entry['short']
    words = [w for w in re.split(r'[^a-z]+', entry['slug'].lower()) if w and w not in SKIP]
    return '-'.join(words[:2]) or 'study'


def entry(slug):
    reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    return next((s for s in reg['studies'] if s['slug'] == slug), None)


def code(slug):
    e = entry(slug)
    return code_for(e) if e else None


def problems(reg):
    """Every published study has a unique short code made of lower-case letters and hyphens only."""
    seen, bad = {}, []
    for s in reg['studies']:
        if not s.get('published'): continue
        c = code_for(s)
        if not re.fullmatch(r'[a-z]+(?:-[a-z]+)*', c): bad.append(f'{s["slug"]}: short code "{c}" must be letters and hyphens only (no study numbers)')
        if c in seen: bad.append(f'{s["slug"]}: short code "{c}" is also used by {seen[c]}; set "short" in studies.json')
        seen[c] = s['slug']
    return bad
