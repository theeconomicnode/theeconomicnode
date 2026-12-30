#!/usr/bin/env python3
"""Cross-study consistency check (founder decision, Dec 13, 2026).

A number that comes from one study and is reused somewhere else must match its source. This check fails when a
figure reused from a published study does not appear on that study's page or in its study.json (allowing only the
reuse to round the source to fewer decimals).

Where reuse is looked for:
  1. Study pages and other site pages (content/): every sentence that links to a published study
     (/research/<slug>/) is checked against the linked study.
  2. Study metadata: study.json "related" and "connections" notes that name another published study by number.
  3. Posts: every figure in a queued post (distribution/queue/*/post.toml) and in a content bank
     (distribution/bank/<slug>.toml) is checked against the study its source page belongs to, plus any study the
     text links to.
  4. Explainers and other private material (optional, --research <checkout>): gates/study-NN/explainer*.html are
     checked against study NN; sentences that cite outside work (a link off our site) are skipped, since those
     figures belong to other authors.
  5. Anywhere in an HTML page: an element marked data-ten-from="<slug>" is checked strictly against that study.
     Mark a figure inside a checked sentence data-ten-own to exclude it (e.g. this page's own result beside a
     reused one).

Usage:  python3 tools/consistency_check.py [--research <private checkout>] [--study <slug>]
Exit 1 on any mismatch. --study limits the report to reuse of that study's figures and reuse inside it.
"""
import argparse, glob, html, json, os, re, sys
from decimal import Decimal, InvalidOperation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = re.compile(r'(?<![\w.:])\$?\d[\d,]*(?:\.\d+)?%?(?!:\d)')
LINK = re.compile(r'''<a\b[^>]*\bhref=["'](?:https://theeconomicnode\.com)?/research/([a-z0-9-]+)/[^"']*["'][^>]*>''', re.I)
OUT_LINK = re.compile(r'''<a\b[^>]*\bhref=["']https?://(?!theeconomicnode\.com)[^"']+["']''', re.I)
BLOCK = re.compile(r'(?is)<(p|li|td|th|figcaption|h[1-6]|dd|dt|blockquote|summary)\b[^>]*>(.*?)</\1>')
FROM = re.compile(r'''(?is)<(\w+)\b[^>]*\bdata-ten-from=["']([a-z0-9-]+)["'][^>]*>(.*?)</\1>''')
OWN = re.compile(r'''(?is)<(\w+)\b[^>]*\bdata-ten-own\b[^>]*>.*?</\1>''')
SENT = re.compile(r'(?<=[.!?])\s+(?=[A-Z“"(])')
MARK = '⟦{}⟧'


def studies():
    """slug -> {'id', 'dir', 'values'} for every study in studies/."""
    out = {}
    for sj in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        d = os.path.dirname(sj)
        meta = json.load(open(sj, encoding='utf-8'))
        slug = meta.get('slug') or os.path.basename(d)
        page = os.path.join(d, 'index.html')
        text = text_of(open(page, encoding='utf-8').read()) if os.path.exists(page) else ''
        # earlier published versions count as sources too (a reuse may quote the version it was written against)
        for old in sorted(glob.glob(os.path.join(ROOT, 'versions', slug, '*', 'index.html'))):
            text += ' ' + text_of(open(old, encoding='utf-8').read())
        for old in sorted(glob.glob(os.path.join(ROOT, 'versions', slug, '*', 'study.json'))):
            text += ' ' + ' '.join(strings(json.load(open(old, encoding='utf-8'))))
        out[slug] = {'id': str(meta.get('id', '')), 'dir': d, 'meta': meta, 'page_values': values(text),
                     'values': values(text + ' ' + ' '.join(strings(meta)))}
    return out


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)


def text_of(h):
    h = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', h)
    return html.unescape(re.sub(r'<[^>]+>', ' ', h))


def figures(text):
    """Figures worth checking: amounts, percentages, decimals, years. Single digits 1-9 (counting words) are left out."""
    out = []
    for m in NUM.findall(text):
        n = m.replace('$', '').replace(',', '').rstrip('%').rstrip('.')
        if not n or (n.isdigit() and int(n) < 10 and '%' not in m):
            continue
        if n.isdigit() and 1800 <= int(n) <= 2100 and m == n:
            continue  # a year or decade, not a measured figure
        out.append(m)
    return out


def dec(m):
    try:
        return Decimal(m.replace('$', '').replace(',', '').rstrip('%').rstrip('.'))
    except InvalidOperation:
        return None


def values(text):
    return {v for v in (dec(m) for m in NUM.findall(text)) if v is not None}


def matches(m, source):
    v = dec(m)
    if v is None or v in source:
        return True
    places = -v.as_tuple().exponent if v.as_tuple().exponent < 0 else 0
    q = Decimal(1).scaleb(-places)
    if any(s.quantize(q) == v for s in source if abs(s - v) < 1):
        return True
    if m.endswith('%'):  # 82% reused from a source that writes 0.82
        f, qf = v / 100, Decimal(1).scaleb(-places - 2)
        return any(s.quantize(qf) == f for s in source if abs(s - f) < 1)
    return False


def mismatches(text, sources, S):
    allowed = set().union(*(S[s]['values'] for s in sources)) if sources else set()
    return sorted({m for m in figures(text) if not matches(m, allowed)})


def html_reuse(h, where, S, self_slug=None):
    """Sentences linking to another published study, and data-ten-from elements, in one HTML document."""
    problems = []
    for _, slug, inner in FROM.findall(h):
        if slug not in S:
            problems.append(f'{where}: data-ten-from="{slug}" names no study in studies/')
            continue
        bad = mismatches(text_of(inner), [slug], S)
        if bad:
            problems.append(f'{where}: {", ".join(bad)} marked as from {slug} but not in that study ({snip(inner)})')
    h = FROM.sub(' ', h)
    h = OWN.sub(' ', h)
    for _, block in BLOCK.findall(h):
        if not LINK.search(block):
            continue
        marked = LINK.sub(lambda mt: MARK.format(mt.group(1)) + ' ', block)
        for sent in SENT.split(text_of(marked)):
            linked = {s for s in re.findall('⟦([a-z0-9-]+)⟧', sent) if s in S and s != self_slug}
            if not linked or OUT_LINK.search(sent):
                continue
            plain = re.sub('⟦[a-z0-9-]+⟧', ' ', sent)
            bad = mismatches(plain, linked, S)
            if bad:
                problems.append(f'{where}: {", ".join(bad)} not found in {", ".join(sorted(linked))} ({snip(plain)})')
    return problems


def snip(t, n=110):
    t = re.sub(r'\s+', ' ', text_of(t) if '<' in t else t).strip()
    return t if len(t) <= n else t[:n - 1] + '…'


def check(research=None, only=None):
    S = studies()
    by_id = {v['id']: k for k, v in S.items() if v['id']}
    P = []
    # 1. study pages and site pages
    pages = [(os.path.join(v['dir'], 'index.html'), k) for k, v in S.items()]
    pages += [(p, None) for p in sorted(glob.glob(os.path.join(ROOT, 'content', '**', '*.html'), recursive=True))]
    for path, own in pages:
        if os.path.exists(path):
            P += html_reuse(open(path, encoding='utf-8').read(), os.path.relpath(path, ROOT), S, own)
    # 2. related / connections notes naming another study by number
    for slug, v in S.items():
        for key in ('related', 'connections'):
            for item in v['meta'].get(key) or []:
                other = by_id.get(str(item.get('study', '')))
                if not other or other == slug:
                    continue
                for field in ('note', 'question'):
                    # the note's own study counts by its page only (its study.json holds this very note)
                    bad = [m for m in mismatches(item.get(field) or '', [other], S) if not matches(m, v['page_values'])]
                    if bad:
                        P.append(f'studies/{slug}/study.json {key} (study {item.get("study")}): '
                                 f'{", ".join(bad)} not found in {other}')
    # 3. posts
    for post in sorted(glob.glob(os.path.join(ROOT, 'distribution', 'queue', '*', 'post.toml'))):
        P += toml_reuse(post, S)
    for bank in sorted(glob.glob(os.path.join(ROOT, 'distribution', 'bank', '*.toml'))):
        P += toml_reuse(bank, S, os.path.basename(bank)[:-5])
    # 4. private explainers
    if research:
        for ex in sorted(glob.glob(os.path.join(research, 'gates', 'study-*', 'explainer*.html'))):
            num = re.search(r'study-0*(\d+)', ex).group(1)
            slug = by_id.get(num)
            if not slug:
                continue  # study not published (yet)
            P += explainer_reuse(open(ex, encoding='utf-8').read(), os.path.relpath(ex, research), slug, S)
    if only:
        P = [p for p in P if only in p]
    return P


SKIP_KEYS = {'standard', 'slug', 'id', 'source', 'scheduled', 'platforms', 'labels', 'chart', 'file', 'image', 'video', 'url', 'x_reply_to'}


def toml_text(path):
    """Every reader-facing string in a post or bank file (texts, alt text, cards, claims), not ids, files or dates."""
    import tomllib
    data = tomllib.load(open(path, 'rb'))
    texts = []

    def walk(x, key=''):
        if key in SKIP_KEYS:
            return
        if isinstance(x, str):
            texts.append(x)
        elif isinstance(x, dict):
            for k, v in x.items():
                walk(v, k)
        elif isinstance(x, list):
            for v in x:
                walk(v, key)
    walk(data)
    return data, texts


def toml_reuse(path, S, slug=None):
    data, texts = toml_text(path)
    if slug is None:
        m = re.search(r'/research/([a-z0-9-]+)/', data.get('source') or '')
        slug = m.group(1) if m else None
    if slug not in S:
        return []
    out = []
    for t in texts:
        linked = {s for s in re.findall(r'/research/([a-z0-9-]+)/', t) if s in S}
        bad = mismatches(re.sub(r'https?://\S+', ' ', t), {slug} | linked, S)
        if bad:
            out.append(f'{os.path.relpath(path, ROOT)}: {", ".join(bad)} not found in {", ".join(sorted({slug} | linked))} ({snip(t)})')
    return out


def explainer_reuse(h, where, slug, S):
    """Figures in an explainer must come from its study, except in sentences that cite outside work."""
    out = []
    h = re.sub(r'(?is)<(script|style|svg)\b.*?</\1>', ' ', h)
    h = OWN.sub(' ', h)
    for _, block in BLOCK.findall(h):
        marked = OUT_LINK.sub('⟦ext⟧<a ', block)
        for sent in SENT.split(text_of(marked)):
            if '⟦ext⟧' in sent:
                continue
            linked = {s for s in re.findall(r'/research/([a-z0-9-]+)/', sent) if s in S}
            bad = mismatches(sent, {slug} | linked, S)
            if bad:
                out.append(f'{where}: {", ".join(bad)} not found in {slug} ({snip(sent)})')
    return out


def main():
    ap = argparse.ArgumentParser(description='Cross-study consistency check: reused figures must match their source.')
    ap.add_argument('--research', help='private research checkout: also check explainers in gates/study-NN/')
    ap.add_argument('--study', help='only report problems mentioning this study slug')
    o = ap.parse_args()
    P = check(o.research, o.study)
    for p in P:
        print('FAIL', p)
    print(f'consistency check: {len(P)} mismatch(es)')
    sys.exit(1 if P else 0)


if __name__ == '__main__':
    main()
