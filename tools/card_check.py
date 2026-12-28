#!/usr/bin/env python3
"""
card_check.py: a share card must come from the text it shows (founder, December 28, 2026, triage pattern 3: in ten studies the
PNG cards were not redrawn after the text or chart changed, so the share image carried a withdrawn headline or an old number;
four printed the link "/s/None").

A card is a picture, so its words cannot be read back. The check works from provenance instead:
  * studies/<slug>/cards/sources.json records, for each card, the SHA-256 of what it was drawn from: <stem>.png from
    outputs/<stem>.svg (and its CSV), discovery.png from the study's title and discovery sentence in study.json.
    Write it right after the cards are rebuilt:  python3 tools/card_check.py --stamp studies/<slug>
    (stamping a card you did not just rebuild hides the staleness it exists to show).
  * A card whose source changed since the stamp is STALE; a card with no record has no provenance. Studies dated from
    2026-12-28 fail on either; older studies warn (one line per study).
  * No text file of the site, the queue, the bank or the cards may contain the link "/s/None" (a study with no short
    address yet); that fails for every study.
  python3 tools/card_check.py [studies/<slug> ...]
"""
import glob, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FROM = '2026-12-28'


def source_hash(d, stem):
    h = hashlib.sha256()
    if stem == 'discovery':
        sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
        h.update(json.dumps([sj.get('title'), sj.get('discovery'), sj.get('finding_sentence'), sj.get('quote_line')], sort_keys=True, ensure_ascii=False).encode())
        return h.hexdigest()
    found = False
    for f in (stem + '.svg', stem + '.csv'):
        p = os.path.join(d, 'outputs', f)
        if os.path.isfile(p): h.update(open(p, 'rb').read()); found = True
    if found: return h.hexdigest()
    sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))   # a card with no chart of its own (quote, finding): drawn from the study's headline texts
    h.update(json.dumps([sj.get('title'), sj.get('finding_sentence'), sj.get('quote_line'), sj.get('short_answer')], sort_keys=True, ensure_ascii=False).encode())
    return h.hexdigest()


def cards(d):
    return sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(d, 'cards', '*.png')) if not os.path.basename(p).startswith('bank-'))


def check_study(d):
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return []
    lvl = 'FAIL' if str(sj.get('date') or '') >= FROM else 'WARN'
    try: rec = json.load(open(os.path.join(d, 'cards', 'sources.json'), encoding='utf-8'))
    except (OSError, ValueError): rec = {}
    out, missing = [], []
    for stem in cards(d):
        cur = source_hash(d, stem)
        if stem not in rec: missing.append(stem)
        elif rec[stem] != cur: out.append((lvl, f'cards/{stem}.png is stale: its source changed since the card was drawn; redraw it, then python3 tools/card_check.py --stamp studies/<slug>'))
    if missing:
        out.append((lvl, f'{len(missing)} card(s) have no provenance record ({", ".join(missing[:5])}); after redrawing them run python3 tools/card_check.py --stamp studies/<slug>'))
    return out


def none_links(root=ROOT):
    out = []
    for pat in ('distribution/**/*', 'content/**/*', 'studies/*/study.json', 'studies/*/cards/*.svg', 'studies.json'):
        for p in glob.glob(os.path.join(root, pat), recursive=True):
            if os.path.isfile(p) and p.rsplit('.', 1)[-1] in ('toml', 'json', 'md', 'html', 'svg', 'txt'):
                try:
                    if '/s/None' in open(p, encoding='utf-8').read(): out.append(os.path.relpath(p, root))
                except UnicodeDecodeError: pass
    return out


def stamp(d):
    rec = {s: source_hash(d, s) for s in cards(d) if source_hash(d, s)}
    json.dump(rec, open(os.path.join(d, 'cards', 'sources.json'), 'w'), indent=1, sort_keys=True); open(os.path.join(d, 'cards', 'sources.json'), 'a').write('\n')
    print(f'stamped {len(rec)} card(s) in {d}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--stamp']:
        for d in a[1:]: stamp(d)
        sys.exit(0)
    bad = 0
    for d in a or sorted(os.path.dirname(p) for p in glob.glob('studies/*/study.json')):
        for lvl, msg in check_study(d):
            print(f'{lvl} {os.path.basename(d)}: {msg}'); bad += lvl == 'FAIL'
    for p in none_links():
        print(f'FAIL {p}: prints the link "/s/None" (no short address for the study yet)'); bad += 1
    sys.exit(1 if bad else 0)
