#!/usr/bin/env python3
"""Variant workflow: draft several wordings per text, read them all in ONE batch, keep the best (founder, Dec 21, 2026).

    python3 tools/reader_sim/variants.py build  variants.json <folder>     pre-check every variant, write items + briefs
    (one fresh AI session per batch_NNN.txt, then the grader, then short_tabulate.py tabulate <folder>)
    python3 tools/reader_sim/variants.py choose variants.json <folder> [--records content/comprehension.json]

variants.json: [{"id": "<study>/<chart>:title", "kind": "chart_title", "intended_meaning": "...", "variants": ["wording 1", ...]}]
Write 5 to 8 variants per text from reader_sim/NEWCOMER-WRITING.md and the passing and failing examples in
content/comprehension.json. build drops a variant the pre-check rejects (newcomer_precheck.py) so no read is wasted on it.
choose picks, per id, the variant with the best level (pass, borderline, fail), then most readers correct, then fewest misreads,
then the shortest; it prints the winner, and flags an id whose best variant is only borderline or fail so the writer can try again.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import short_items as si, newcomer_precheck as npc
RANK = {'pass': 0, 'floor': 1, 'defendable': 2, 'borderline': 3, 'fail': 4}


def build(spec, folder, size=20):
    items, dropped = [], []
    for s in spec:
        for n, t in enumerate(s['variants'], 1):
            p = [] if s['kind'] in ('glossary', 'page_lede') else npc.problems(t, s['kind'])   # definitions and ledes use the very words they explain (same exemption as comprehension_gate.py)
            if p: dropped.append((s['id'], n, p)); continue
            c = si.clean(t)
            items.append({'id': f'{s["id"]}~v{n}', 'kind': s['kind'], 'text': c, 'intended_meaning': si.clean(s.get('intended_meaning') or c), 'sha256': si.sha(c)})
    seen, uniq = set(), []
    for i in items:
        if i['sha256'] not in seen: seen.add(i['sha256']); uniq.append(i)
    paths = si.briefs(uniq, folder, size)
    return uniq, dropped, paths


def choose(spec, records):
    out = []
    for s in spec:
        best = None
        for n, t in enumerate(s['variants'], 1):
            c = si.clean(t); r = records.get(si.sha(c))
            if not r or r.get('n', 6) < 6: continue
            key = (RANK.get(r.get('level') or ('pass' if r.get('passed') else 'fail'), 3), -r['readers_ok'], r['would_misread'], len(c))
            if best is None or key < best[0]: best = (key, n, c, r)
        out.append({'id': s['id'], 'kind': s['kind'], 'chosen': best[2] if best else None, 'variant': best[1] if best else None,
                    'level': (best[3].get('level') or ('pass' if best[3].get('passed') else 'fail')) if best else 'unread',
                    'readers_ok': best[3]['readers_ok'] if best else None})
    return out


def main():
    a = sys.argv[1:]
    if len(a) < 3 or a[0] not in ('build', 'choose'): sys.exit(__doc__)
    spec = json.load(open(a[1], encoding='utf-8'))
    if a[0] == 'build':
        items, dropped, paths = build(spec, a[2])
        for i, n, p in dropped: print(f'dropped {i}~v{n}: {"; ".join(p)}')
        print(f'{len(items)} variants to read in {len(paths)} batch(es) in {a[2]}')
        return 0
    rp = a[a.index('--records') + 1] if '--records' in a else os.path.join(ROOT, 'content', 'comprehension.json')
    res = choose(spec, json.load(open(rp, encoding='utf-8')))
    for r in res: print(f'{r["id"]}: {r["level"]} ({r["readers_ok"]}/6) v{r["variant"]}: {r["chosen"]}')
    json.dump(res, open(os.path.join(a[2], 'chosen.json'), 'w'), indent=1, ensure_ascii=False)
    return 0


if __name__ == '__main__':
    sys.exit(main())
