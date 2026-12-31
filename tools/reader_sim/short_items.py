#!/usr/bin/env python3
"""Short public text items and their newcomer-comprehension briefs (founder, Dec 21, 2026; README.md "Newcomer comprehension gate").

    python3 tools/reader_sim/short_items.py collect [--root .] [--dist dist] [--study studies/<slug>] [--out items.json]
    python3 tools/reader_sim/short_items.py briefs items.json <folder> [--size 20] [--n 6] [--seed 20261220] [--kinds a,b] [--only-missing]

collect writes items.json: [{id, kind, text, intended_meaning, sha256}]. Every short text a newcomer meets on its own:
chart titles, subtitles, captions, alt texts and search titles, a study's title, finding sentence, short answer, reader
question, search title, its "In 30 seconds" bullets, page ledes and glossary first lines. intended_meaning is what the text
is meant to say (the chart's caption or the study's finding; the page's purpose), so a grader can compare a reader's
say-back with it. sha256 is of `text` exactly as stored (whitespace collapsed); an edit to the text changes it, which is
how tools/comprehension_gate.py knows a record no longer applies.

briefs writes batch_NNN.txt (up to --size items, charts first, the six fixed readers of personas.py), batch_NNN_items.json
(the item behind each Q number) and items.json. One fresh AI session per brief writes out_batch_NNN.json; then
short_tabulate.py.
"""
import argparse, glob, hashlib, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import personas

# Order the briefs are packed in (charts first), and how each kind is described to the readers.
KINDS = {
    'chart_title': 'the headline drawn above a chart (you cannot see the chart)',
    'chart_subtitle': 'the line under a chart headline saying what is measured (you cannot see the chart)',
    'chart_caption': "a chart's caption, shown beside the chart (you cannot see the chart)",
    'chart_alt': 'the description read aloud for someone who cannot see a chart',
    'chart_search_title': 'the title of a chart page in a list of search results',
    'study_title': 'the title of an article in a list of articles',
    'study_finding': 'the one-sentence finding at the top of an article',
    'study_short_answer': "a short answer to the article's question, shown by itself",
    'study_reader_question': 'a question shown on a card or in an email, to invite you to read an article',
    'study_search_title': 'the title of an article in search results',
    'study_30s': 'one bullet of the "In 30 seconds" box of an article',
    'page_lede': 'the opening paragraph of a page',
    'answer_ask': 'the question at the top of an answer page about Bitcoin (you see nothing else)',
    'answer_part': 'the short card of an answer about Bitcoin, shared on its own (you see nothing else)',
    'answer_page': 'a short answer page about Bitcoin: the question, then what the study found, what it does not establish and how to interpret it, read together',
    'glossary': 'the first line of a glossary entry (term, then plain explanation)',
    'post': 'a social media post, seen on its own in a feed',
    'card_sentence': 'the big sentence on a shareable picture',
    'media_text': 'a caption or description from a video or podcast',
    'bio': 'an account bio on a social profile',
    'listing': 'an entry in an outside list or directory, or a site summary for AI tools',
    'feed_text': 'a summary in an RSS, JSON or podcast feed',
    'email_text': 'a paragraph of an email from the project',
}
ORDER = list(KINDS)
# Who reads a kind (founder, Dec 23, 2026): answer pages are read by people who know a little Bitcoin, everything else by newcomers.
LITTLE, NEWCOMER = 'little', 'newcomer'
RULE = '2026-12-30'   # reads made under this rule: the grader decides misreads, and an incomplete run gives no record (short_tabulate.py)


def profile(kind): return LITTLE if kind == 'answer_page' else NEWCOMER


def _dump(obj, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, ensure_ascii=False); f.write('\n')


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t or '')
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def sha(t): return hashlib.sha256(t.encode('utf-8')).hexdigest()


def post_text(t):
    """A post part as the gate reads it: links removed; '' for a link-only part ("The study, with its data and limits: <url>"), which carries no claim to read."""
    c = clean(re.sub(r'https?://\S+', '', t or ''))
    return '' if len(c.split()) <= 10 and (c.endswith(':') or not c) else c


def _item(items, id_, kind, text, meaning):
    text, meaning = clean(text), clean(meaning)
    if len(text) < 3: return
    items.append({'id': id_, 'kind': kind, 'text': text, 'intended_meaning': meaning or text, 'sha256': sha(text)})


def _json(p, default=None):
    try: return json.load(open(p, encoding='utf-8'))
    except Exception: return default


def _spec(d):
    """standalone.py's SPEC table (file: (title, subtitle, note, labels)) read without running the study's code."""
    import ast
    p = os.path.join(d, 'code', 'standalone.py')
    if not os.path.isfile(p): return {}
    try:
        for n in ast.parse(open(p, encoding='utf-8').read()).body:
            if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'SPEC' for t in n.targets):
                return ast.literal_eval(n.value)
    except Exception: pass
    return {}


def study_items(d, root=ROOT):
    """Every short text of one study folder, from study.json, outputs/*.svg, code/standalone.py, content/chart-titles.json and index.html."""
    import standalone_check as sc
    meta = _json(os.path.join(d, 'study.json'), {})
    slug = meta.get('slug') or os.path.basename(os.path.abspath(d))
    finding = meta.get('finding_sentence') or ''
    items = []
    for field, kind in (('title', 'study_title'), ('finding_sentence', 'study_finding'), ('short_answer', 'study_short_answer'),
                        ('reader_question', 'study_reader_question'), ('search_title', 'study_search_title')):
        # A title and a question are met without the finding beside them; the finding is what they should lead to.
        _item(items, f'{slug}:{field}', kind, meta.get(field), finding if field != 'finding_sentence' else finding)
    page = open(os.path.join(d, 'index.html'), encoding='utf-8', errors='ignore').read() if os.path.isfile(os.path.join(d, 'index.html')) else ''
    m = re.search(r'<h2>In 30 seconds</h2>\s*<ul>(.*?)</ul>', page, re.S)
    for i, li in enumerate(re.findall(r'<li>(.*?)</li>', m.group(1), re.S) if m else []):
        _item(items, f'{slug}:30s:{i + 1}', 'study_30s', li, finding)
    titles = (_json(os.path.join(root, 'content', 'chart-titles.json'), {}) or {}).get(slug, {})
    spec, charts = _spec(d), {c.get('file'): c for c in meta.get('charts') or []}
    files = sorted({os.path.basename(p) for p in glob.glob(os.path.join(d, 'outputs', '*.svg'))} | set(charts) | set(spec))
    for f in files:
        stem, c = os.path.splitext(f)[0], charts.get(f, {})
        meaning = c.get('caption') or finding
        t = sub = ''
        sp = os.path.join(d, 'outputs', f)
        if os.path.isfile(sp):
            svg = open(sp, encoding='utf-8', errors='ignore').read()
            t, sub = sc.drawn_title(svg), sc.chart_texts(svg)[1]
        elif f in spec: t, sub = spec[f][0], spec[f][1]
        cid = f'{slug}/{stem}'
        _item(items, f'{cid}:title', 'chart_title', t, meaning)
        _item(items, f'{cid}:subtitle', 'chart_subtitle', sub, meaning)
        _item(items, f'{cid}:caption', 'chart_caption', c.get('caption'), finding)
        _item(items, f'{cid}:alt', 'chart_alt', c.get('alt'), meaning)
        _item(items, f'{cid}:search_title', 'chart_search_title', titles.get(stem), meaning)
        fig = c.get('figure')
        if fig:   # the title and subtitle the article page draws above the chart (they can differ from the image)
            mm = re.search(r'<figure\b[^>]*\bid="%s".*?</figure>' % re.escape(fig), page, re.S)
            if mm:
                for cls, kind, nm in (('ctitle', 'chart_title', 'page_title'), ('csub', 'chart_subtitle', 'page_subtitle')):
                    x = re.search(r'<p class="%s">(.*?)</p>' % cls, mm.group(0), re.S)
                    if x: _item(items, f'{cid}:{nm}', kind, x.group(1), meaning)
    return _dedupe(items)


def _dedupe(items):
    seen, out = set(), []
    for it in items:   # one record per distinct text of a kind: the same words need one reading, wherever they appear
        k = (it['kind'], it['sha256'])
        if it['id'] in seen or k in seen: continue
        seen.add(it['id']); seen.add(k); out.append(it)
    return out


def _page_purpose(page):
    m = re.search(r'<meta name="description" content="([^"]*)"', page) or re.search(r'<title>(.*?)</title>', page, re.S)
    return clean(m.group(1)) if m else ''


def page_items(root=ROOT, dist=None):
    """Page ledes. From dist/ when it is built (generated pages too, English only), else from content/*.html."""
    items = []
    dist = dist or os.path.join(root, 'dist')
    if os.path.isdir(dist):
        langs = set(_json(os.path.join(root, 'translations', 'languages.json'), {}) or {}) | {'es', 'pt', 'pt-br', 'zh', 'ja', 'ko', 'tr', 'vi', 'hi', 'id', 'de'}
        files = []
        for dp, dn, fs in os.walk(dist):
            rel = os.path.relpath(dp, dist)
            if rel.split(os.sep)[0] in langs: dn[:] = []; continue
            if 'index.html' in fs: files.append((rel, os.path.join(dp, 'index.html')))
        files += [('404', os.path.join(dist, '404.html'))] if os.path.isfile(os.path.join(dist, '404.html')) else []
        for rel, p in sorted(files):
            if rel.startswith(('research/', 'charts/', 'studies/', 'data/', 'brand', 'badge', 'chartbook/')) and rel.count(os.sep) >= 1: continue   # study and chart pages are covered by study_items
            page = open(p, encoding='utf-8', errors='ignore').read()
            m = re.search(r'<p class="lede">(.*?)</p>', page, re.S)
            if m: _item(items, 'page:/' + ('' if rel == '.' else rel.strip('/') + '/'), 'page_lede', m.group(1), _page_purpose(page))
    else:
        for p in sorted(glob.glob(os.path.join(root, 'content', '**', '*.html'), recursive=True)):
            page = open(p, encoding='utf-8', errors='ignore').read()
            m = re.search(r'<p class="lede">(.*?)</p>', page, re.S)
            if m: _item(items, 'page:content/' + os.path.relpath(p, os.path.join(root, 'content')), 'page_lede', m.group(1), _page_purpose(page))
    return items


def glossary_items(root=ROOT):   # entries without an id are keyed by their term
    items = []
    for e in (_json(os.path.join(root, 'glossary.json'), {}) or {}).get('entries', []):
        if e.get('term') and e.get('plain'):
            _item(items, 'glossary:' + (e.get('id') or re.sub(r'\W+', '-', e['term'].lower())), 'glossary', f"{e['term']}: {e['plain']}",
                  f"The meaning of \u201c{e['term']}\u201d as our studies use it: {e.get('how') or e['plain']}")
    return items


sys.path.insert(0, os.path.dirname(HERE))
from questions import INTRO as QINTRO  # noqa: E402  (the line every answer page shows under its question)


def question_items(root=ROOT):
    """Texts of the question and Answer pages (questions.json, tools/questions.py): each plain question, per study the card (read alone) and the
    answer page's three parts (read together), plus the list page's opening."""
    q = _json(os.path.join(root, 'questions.json'), {}) or {}
    items = []
    for slug, e in (q.get('studies') or {}).items():
        meta = _json(os.path.join(root, 'studies', slug, 'study.json'), {}) or {}
        finding, limit = meta.get('finding_sentence') or '', meta.get('does_not_show') or ''
        both = clean(f"{meta.get('short_answer') or ''} {limit}")
        qid = e.get('id', slug)
        _item(items, f'{qid}:ask', 'answer_ask', e.get('ask'), finding)
        _item(items, f'{qid}:card', 'answer_part', e.get('card'), both)
        # founder, Dec 23, 2026 (card "Yes for answer pages"): the three parts under the question are read TOGETHER, as the page shows
        # them; the card stays alone because it is shared alone
        page = (f"{e.get('ask')} {QINTRO} What the study found. {e.get('found')} What it does not establish. {e.get('not_established')} "
                f"How to interpret this finding. {e.get('interpret')}")
        _item(items, f'{qid}:page', 'answer_page', page,
              'The reader should be able to say what was measured, what was found, what cannot be concluded and what practical reading is justified. '
              f'Source: {finding} {both} {limit}')
    _item(items, 'page:/questions/:lede', 'page_lede',
          "We answer only from our own published tests of the Bitcoin blockchain. Each answer says what the study found, what it does not establish, and how to interpret it.",
          'A page of plain questions about Bitcoin, each answered only from our own studies, with what the study found and its limits.')
    return items


def collect(root=ROOT, dist=None, study=None, strict=False):
    """One study (a folder) or the whole site."""
    if study: return study_items(study, root)
    items = []
    for sj in sorted(glob.glob(os.path.join(root, 'studies', '*', 'study.json'))): items += study_items(os.path.dirname(sj), root)
    import generated_items
    return _dedupe(items + page_items(root, dist) + glossary_items(root) + generated_items.collect(root, _item, strict) + question_items(root))


def packed(items, size=20, kinds=None):
    items = [i for i in items if not kinds or i['kind'] in kinds]
    items.sort(key=lambda i: (ORDER.index(i['kind']) if i['kind'] in ORDER else 99, i['id']))
    out = []
    for p in (NEWCOMER, LITTLE):   # never both audiences in one brief: each batch has one kind of reader
        mine = [i for i in items if profile(i['kind']) == p]
        out += [mine[i:i + size] for i in range(0, len(mine), size)]
    return out


def approved_words():
    """Founder-approved everyday words (approved-words.json): the OK dictionary the reader gate does not flag."""
    return _json(os.path.join(HERE, 'approved-words.json'), {'words': []}).get('words', [])


def approved_note():
    ws = approved_words()
    if not ws: return ''
    return (' The founder has approved these as everyday words every reader knows, so never stop at them and never count them as hard: '
            + '; '.join(f'"{w["word"]}" ({w["meaning"]})' for w in ws) + '.')


def briefs(items, folder, size=20, n=6, seed=20261220, kinds=None):
    os.makedirs(folder, exist_ok=True)
    if glob.glob(os.path.join(folder, '*batch_*.json')) or glob.glob(os.path.join(folder, 'batch_*.txt')):
        raise ValueError(f'{folder} already holds a run: use an empty folder, so answers are never matched to other texts')
    tpl_main = open(os.path.join(HERE, 'brief_short.txt'), encoding='utf-8').read()
    tpl_little = open(os.path.join(HERE, 'brief_short_little.txt'), encoding='utf-8').read()
    readers = '\n'.join(personas.draw(n, seed))
    _dump(items, os.path.join(folder, 'items.json'))
    paths = []
    for b, chunk in enumerate(packed(items, size, kinds), 1):
        name = f'batch_{b:03d}'
        block = '\n\n'.join(f'Q{i}  [{KINDS.get(it["kind"], it["kind"])}]\n{it["text"]}' for i, it in enumerate(chunk, 1))
        prof = profile(chunk[0]['kind']); tpl = tpl_little if prof == LITTLE else tpl_main
        txt = tpl.replace('{APPROVED_WORDS}', approved_note() if tpl is tpl_main else '').replace('{READERS}', readers).replace('{NREADERS}', str(n)).replace('{ITEMS}', block) \
                 .replace('{OUT}', os.path.join(folder, f'out_{name}.json'))
        open(os.path.join(folder, name + '.txt'), 'w', encoding='utf-8').write(txt)
        _dump([dict(it, q=f'Q{i}', profile=prof) for i, it in enumerate(chunk, 1)], os.path.join(folder, name + '_items.json'))
        paths.append(os.path.join(folder, name + '.txt'))
    _dump({'rule': RULE, 'readers': [f'R{i}' for i in range(1, n + 1)], 'graded_reads': {}}, os.path.join(folder, 'run.json'))
    return paths


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('collect'); c.add_argument('--root', default=ROOT); c.add_argument('--dist'); c.add_argument('--study'); c.add_argument('--out', default='items.json')
    b = sub.add_parser('briefs'); b.add_argument('items'); b.add_argument('folder'); b.add_argument('--size', type=int, default=20)
    b.add_argument('--n', type=int, default=6); b.add_argument('--seed', type=int, default=20261220); b.add_argument('--kinds'); b.add_argument('--only-missing', action='store_true', help='skip texts that already have a passing record for their current wording')
    a = ap.parse_args()
    if a.cmd == 'collect':
        items = collect(a.root, a.dist, a.study)
        _dump(items, a.out)
        by = {}
        for i in items: by[i['kind']] = by.get(i['kind'], 0) + 1
        print(f'{len(items)} items -> {a.out}: ' + ', '.join(f'{k} {by[k]}' for k in ORDER if k in by))
    else:
        items = json.load(open(a.items, encoding='utf-8'))
        if a.only_missing:
            import comprehension_gate as cg
            recs = cg.load_records(); items = [i for i in items if not cg.record_ok(recs.get(i['sha256']), i['kind'])]
        ps = briefs(items, a.folder, a.size, a.n, a.seed, a.kinds.split(',') if a.kinds else None)
        print(f'{len(items)} items, {len(ps)} briefs in {a.folder}')


if __name__ == '__main__':
    main()
