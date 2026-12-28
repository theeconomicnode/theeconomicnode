#!/usr/bin/env python3
"""
vocabulary_check.py: a study's own words everywhere its results travel (founder, December 27-28, 2026).

A study's protocol says which words it does not use for what it measures (study #1: "Payments" is not used for any
group). The chart titles, chart images, captions, alt text, search text, cards, posts and outreach texts are written
elsewhere (code/standalone.py, content/chart-titles.json, distribution/bank, outreach) and drifted: a chart said
"small payments" over a study that measures outputs. This check reads each study's avoid list from
content/study-vocabulary.json and looks for those words in every text that carries the study's results:

  chart-titles.json entries, chart SVG text, study.json chart captions and alts, the reused fields (title,
  search title and description, finding sentence, reader question, summary, short answer, search card, quote line),
  cards text in study.json, queued posts and bank files for the study, and any outreach text file you pass in.

Sentences that state the boundary ("Outputs, not payments") are allowed (`_allow` in the list). A hit that was already
live on December 28, 2026 is a WARNING (content/vocabulary-grandfathered.json, by hash); a new or changed hit FAILS.
Page prose is not scanned: "payments" is right in places (Lightning payments, "Outputs, not payments").

  python3 tools/vocabulary_check.py                      all studies (build.py --check and release_check run it)
  python3 tools/vocabulary_check.py --text FILE [...]    outreach or other text: studies are found by their slug or title
  python3 tools/vocabulary_check.py --list               every hit with its hash (to refresh the grandfather list: --write-baseline)
"""
import glob, hashlib, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOCAB = os.path.join(ROOT, 'content', 'study-vocabulary.json')
BASE = os.path.join(ROOT, 'content', 'vocabulary-grandfathered.json')
FIELDS = ('title', 'search_title', 'search_description', 'finding_sentence', 'reader_question', 'summary', 'short_answer',
          'quote_line', 'search_card', 'does_not_show', 'for_you')


def load_vocab(path=VOCAB):
    v = json.load(open(path, encoding='utf-8'))
    allow = [re.compile(p, re.I) for p in v.get('_allow', [])]
    rules = {k: [(re.compile(r'\b(?:' + a['pattern'] + r')\b', re.I), a['say'], a.get('source', '')) for a in x.get('avoid', [])]
             for k, x in v.items() if not k.startswith('_')}
    return rules, allow


def hits_in(text, rules, allow):
    """[(word, say, source, context)] for the avoid words in text that no allow phrasing covers."""
    out = []
    for rx, say, src in rules:
        for m in rx.finditer(text or ''):
            lo = max(0, m.start() - 80)
            if any(x.start() + lo <= m.start() < x.end() + lo for a in allow for x in a.finditer(text[lo:m.end() + 30])):
                continue
            out.append((m.group(0), say, src, text[max(0, m.start() - 40):m.end() + 40].replace('\n', ' ')))
    return out


def svg_text(svg):
    """One line per drawn text element, so a sentence check reads the title, the subtitle and each label on their own."""
    t = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', svg)
    t = re.sub(r'</text>|</tspan>\s*(?=<tspan)', '\n', t)
    return html.unescape('\n'.join(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ln)).strip() for ln in t.split('\n')))


def flat(v):
    if isinstance(v, dict): return ' '.join(flat(x) for x in v.values())
    if isinstance(v, list): return ' '.join(flat(x) for x in v)
    return v if isinstance(v, str) else ''


def key(slug, where, ctx):
    return hashlib.sha256(f'{slug}|{where}|{ctx}'.encode()).hexdigest()[:16]


def study_texts(slug, root=ROOT):
    """[(where, text)] for one study: every text that carries its results away from the article."""
    d = os.path.join(root, 'studies', slug)
    out = []
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return out
    for f in FIELDS:
        v = flat(sj.get(f))
        if v: out.append((f'study.json [{f}]', v))
    for c in sj.get('charts', []) or []:
        for f in ('caption', 'alt', 'title'):
            if isinstance(c.get(f), str): out.append((f'study.json chart {c.get("file")} [{f}]', c[f]))
        p = os.path.join(d, 'outputs', c.get('file', ''))
        if p.endswith('.svg') and os.path.exists(p):
            out.append((f'chart image {c["file"]}', svg_text(open(p, encoding='utf-8').read())))
    try:
        ct = json.load(open(os.path.join(root, 'content', 'chart-titles.json'), encoding='utf-8')).get(slug, {})
        for k, v in ct.items(): out.append((f'chart-titles.json [{k}]', v))
    except Exception: pass
    bank = os.path.join(root, 'distribution', 'bank', slug + '.toml')
    if os.path.exists(bank): out.append(('distribution/bank', open(bank, encoding='utf-8').read()))
    for p in sorted(glob.glob(os.path.join(root, 'distribution', 'queue', '*', 'post.toml'))):
        t = open(p, encoding='utf-8').read()
        if f'/{slug}/' in t or os.path.basename(os.path.dirname(p)).split('-', 3)[-1].startswith(slug):
            out.append(('queued post ' + os.path.basename(os.path.dirname(p)), re.sub(r'(?m)^(?:source|id)\s*=.*$', '', t)))
    for p in sorted(glob.glob(os.path.join(d, 'cards', '*.txt')) + glob.glob(os.path.join(d, 'cards', '*.md'))):
        out.append(('cards/' + os.path.basename(p), open(p, encoding='utf-8').read()))
    return out


def scan_studies(root=ROOT):
    """[(level, slug, where, word, say, source, context, hash)]"""
    rules, allow = load_vocab(os.path.join(root, 'content', 'study-vocabulary.json'))
    try: base = set(json.load(open(os.path.join(root, 'content', 'vocabulary-grandfathered.json'))).get('hashes', []))
    except Exception: base = set()
    out = []
    for slug, rs in rules.items():
        for where, text in study_texts(slug, root):
            for w, say, src, ctx in hits_in(text, rs, allow):
                h = key(slug, where, ctx)
                out.append(('WARN' if h in base else 'FAIL', slug, where, w, say, src, ctx, h))
    return out


def scan_text(text, root=ROOT):
    """Outreach and other free text: apply the avoid list of every study the text names (slug, or a study title)."""
    rules, allow = load_vocab(os.path.join(root, 'content', 'study-vocabulary.json'))
    out = []
    low = text.lower()
    for slug, rs in rules.items():
        try: title = json.load(open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8')).get('title', '')
        except Exception: title = ''
        if slug in low or (title and title.lower() in low):
            for w, say, src, ctx in hits_in(text, rs, allow):
                out.append(('FAIL', slug, 'text', w, say, src, ctx, ''))
    return out


def fmt(h):
    lvl, slug, where, w, say, src, ctx, _ = h
    return f'{slug}: {where}: "{w}" in "...{ctx}...": say {say} (study vocabulary: {src})'


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--text']:
        found = [h for f in a[1:] for h in scan_text(open(f, encoding='utf-8').read())]
    else:
        found = scan_studies()
    if '--write-baseline' in a:
        json.dump({'_about': 'Hits already live on Dec 28, 2026 (warning only). Never add a hash by hand; fix the text instead.',
                   'hashes': sorted({h[7] for h in found})}, open(BASE, 'w'), indent=1)
    for h in found: print(h[0], fmt(h), h[7] if '--list' in a else '')
    print(f'{len(found)} study-vocabulary hits ({sum(h[0] == "FAIL" for h in found)} new)')
    sys.exit(1 if any(h[0] == 'FAIL' for h in found) else 0)
