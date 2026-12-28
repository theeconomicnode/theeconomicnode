#!/usr/bin/env python3
"""
review_fix_check.py: a review response that says "fixed" is checked by search (founder, December 28, 2026, triage pattern 4:
responses.md said a wording was removed while the same wording still stood in the package or came back from a second script).

For each sentence of studies/<slug>/reviews/responses.md that says a wording was removed, replaced, dropped, retired or
changed ("X" removed everywhere; "X" replaced by "Y"), the old wording is the first quoted phrase of 12 or more characters before
the verb. The check searches every reader-facing text of the study for it (study.json fields, chart captions and alt, chart
image text, chart-titles.json, the page's visible text, bank and queued posts, cards text files) and reports each place it
still stands. A phrase quoted only to describe what a reviewer saw ("the review said ...") has no removal verb and is not read.

A sentence that says "kept" / "stays" / "still" / "left as written" is skipped. Older studies warn; studies dated from
2026-12-28 fail.  python3 tools/review_fix_check.py [studies/<slug> ...]
"""
import glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import vocabulary_check as vc

FROM = '2026-12-28'
VERB = re.compile(r"\b(?:removed|replaced|dropped|deleted|retired|no longer|changed to|changed from|reworded|cut)\b", re.I)
KEEP = re.compile(r"\b(?:kept|stays|stay|still|left as written|unchanged|append-only)\b", re.I)
QUOTE = re.compile(r"""[“"]([^“”"\n]{12,160})[”"]""")


def old_phrases(sentence):
    """Quoted phrases that sit before the first removal verb: the wording that was supposed to go."""
    m = VERB.search(sentence)
    if not m or KEEP.search(sentence): return []
    before = [q.group(1).strip() for q in QUOTE.finditer(sentence[:m.start()])]
    if before: return before
    # verb first: 'Removed "X" from the caption', 'Replaced "X" with "Y"': the old wording is the first quote after the verb
    after = QUOTE.search(sentence[m.end():])
    return [after.group(1).strip()] if after else []


def page_text(d):
    p = os.path.join(d, 'index.html')
    if not os.path.exists(p): return ''
    t = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', open(p, encoding='utf-8', errors='ignore').read())
    t = re.sub(r'(?s)<h3 id="revisions">.*?</table></div>', ' ', t)   # the revision log quotes old wording on purpose
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))


def norm(t): return re.sub(r'\s+', ' ', t.replace('’', "'").replace('“', '"').replace('”', '"')).lower()


def check_study(d, root=ROOT):
    slug = os.path.basename(os.path.normpath(d))
    rp = os.path.join(d, 'reviews', 'responses.md')
    if not os.path.exists(rp): return []
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return []
    lvl = 'FAIL' if str(sj.get('date') or '') >= FROM else 'WARN'
    texts = [('page', page_text(d))] + vc.study_texts(slug, root)
    texts = [(w, norm(t)) for w, t in texts]
    out, seen = [], set()
    for line in open(rp, encoding='utf-8').read().splitlines():
        for sent in re.split(r'(?<=[.;])\s+', line):
            for ph in old_phrases(sent):
                n = norm(ph)
                if n in seen: continue
                seen.add(n)
                where = [w for w, t in texts if n in t]
                if where:
                    out.append((lvl, f'reviews/responses.md says "{ph[:70]}" was removed or replaced, but it still stands in: {", ".join(where[:3])}'))
    return out


if __name__ == '__main__':
    bad = 0
    for d in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob('studies/*/study.json')):
        for lvl, msg in check_study(d):
            print(f'{lvl} {os.path.basename(d)}: {msg}'); bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)
