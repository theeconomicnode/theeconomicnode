#!/usr/bin/env python3
"""Build the briefs for the translation simulation (README.md): native-reader test and blind back-translation audit.

    python3 tools/translation_sim/make_briefs.py OUTDIR --a research/<slug> --b methods/notes/<name> \\
        --seg-a 3,4,6,7 --seg-b 3,4,6 [--audit-extra-a 56,65] [--langs es,de]

OUTDIR gets texts (r_<lang>_a.txt, r_<lang>_b.txt for readers, a_<lang>.txt and a_en.txt for the auditor) and briefs
(brief_reader_<lang>.txt, brief_audit_<lang>.txt). Run each brief in a fresh AI session ("Read the file <brief> and follow
it exactly"): readers on a mid-tier model, auditors on the strongest. Segment numbers are 0-based positions in the
translation file (print them with --list). Reads translations/ only; writes nothing else.
"""
import argparse, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'reader_sim')); import personas
NAMES = {'es': ('Spanish', 'Latin America (Mexico, Colombia, Argentina, Chile)'), 'pt-BR': ('Brazilian Portuguese', 'Brazil'),
         'zh-Hans': ('Simplified Chinese', 'mainland China'), 'ja': ('Japanese', 'Japan'), 'ko': ('Korean', 'South Korea'),
         'tr': ('Turkish', 'Turkey'), 'vi': ('Vietnamese', 'Vietnam'),
         'hi': ('Hindi', 'northern India (Hindi-speaking; also reads some English on phone apps)'), 'id': ('Indonesian', 'Indonesia'),
         'de': ('German', 'Germany, Austria or Switzerland')}

def clean(t): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', t)).strip()
def load(page, lang): return json.load(open(os.path.join(ROOT, 'translations', page, lang + '.json'), encoding='utf-8'))['segments']
def prose(segs, idx, key):
    out = []
    for i in idx:
        t = clean(segs[i][key])
        if t: out.append(('# ' if len(segs[i]['en'].split()) <= 8 and not re.search(r'[.:?]$', clean(segs[i]['en'])) else '') + t)
    return '\n\n'.join(out)
def ided(segs, idx, key, pref): return '\n'.join(f'{pref}{i}: {clean(segs[i][key])}' for i in idx)
def fill(tmpl, **kw):
    for k, v in kw.items(): tmpl = tmpl.replace('{' + k + '}', v)
    return tmpl

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--a', required=True); ap.add_argument('--b', required=True)
    ap.add_argument('--seg-a', default=''); ap.add_argument('--seg-b', default=''); ap.add_argument('--audit-extra-a', default=''); ap.add_argument('--audit-extra-b', default='')
    ap.add_argument('--langs', default=','.join(NAMES)); ap.add_argument('--list', action='store_true')
    ap.add_argument('--seed', type=int, default=20261220)
    x = ap.parse_args()
    if x.list:
        for i, s in enumerate(load(x.a, 'es')): print(i, s['kind'], clean(s['en'])[:80])
        return
    ints = lambda s: [int(v) for v in s.split(',') if v]
    sa, sb = ints(x.seg_a), ints(x.seg_b); xa, xb = sa + ints(x.audit_extra_a), sb + ints(x.audit_extra_b)
    os.makedirs(x.out, exist_ok=True); w = lambda n, t: open(os.path.join(x.out, n), 'w', encoding='utf-8').write(t)
    readers = '\n'.join(personas.draw(6, x.seed))
    ra, rb = open(os.path.join(HERE, 'brief_readers.txt'), encoding='utf-8').read(), open(os.path.join(HERE, 'brief_audit.txt'), encoding='utf-8').read()
    ea, eb = load(x.a, 'es'), load(x.b, 'es')
    w('a_en.txt', ided(ea, xa, 'en', 'S') + '\n\n' + ided(eb, xb, 'en', 'N'))
    for lang in x.langs.split(','):
        name, country = NAMES[lang]; A, B = load(x.a, lang), load(x.b, lang)
        w(f'r_{lang}_a.txt', prose(A, sa, 'tr')); w(f'r_{lang}_b.txt', prose(B, sb, 'tr'))
        w(f'a_{lang}.txt', ided(A, xa, 'tr', 'S') + '\n\n' + ided(B, xb, 'tr', 'N'))
        p = lambda n: os.path.join(os.path.abspath(x.out), n)
        w(f'brief_reader_{lang}.txt', fill(ra, LANG=name, COUNTRY=country, READERS=readers, A=p(f'r_{lang}_a.txt'), B=p(f'r_{lang}_b.txt'), OUT=p(f'reader_{lang}.json')))
        w(f'brief_audit_{lang}.txt', fill(rb, LANG=name, A=p(f'a_{lang}.txt'), B=p(f'back_{lang}.json'), G=os.path.join(ROOT, 'translations', 'GLOSSARY.md'), E=p('a_en.txt'), OUT=p(f'audit_{lang}.json')))
    print(f'wrote texts and briefs for {x.langs} to {x.out}')

if __name__ == '__main__': main()
