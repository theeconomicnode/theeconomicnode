#!/usr/bin/env python3
"""
narration.py: the one narration script behind every audio and video asset of a publication (standard library only).

  python3 tools/media/narration.py list                     published sources and the state of their media
  python3 tools/media/narration.py script <source> [--top]  print the narration a source would get (--top: the video's)

A source is a published page: a study (/research/<slug>/, from studies/<slug>/index.html, listed as
published in studies.json) or a methods note (/methods/notes/<slug>/, from content/methods-notes/<slug>.html).
<source> may be that path, the slug, or the folder or file.

The narration is the page's own text, read in order: the title, then every heading, paragraph and list item of the
article. Nothing is reworded or summarised, so the podcast, the long video, its subtitles and the transcript can only
say what the approved page says, numbers, caveats and limitations included. Left out: code blocks, tables, figures,
navigation, and anything inside an element marked data-audio="skip" (use it on a page whose full text would run much
longer than about ten minutes, or on a passage that only works on screen). A fixed spoken disclosure opens and closes
every narration: the voice is AI-generated, and the text is the published text (Apple Podcasts content rule 1.11;
founder rule: AI voice only if disclosed).

Video/audio audit (founder, Dec 20, 2026): a study with a published `hook` (study.json, word for word on the page) gets a podcast that opens
on the hook and the finding sentence before the disclosure, and a narrated video of three published sentences (hook, finding
sentence, "What it doesn't show") of about 30 to 40 seconds. A study without a hook keeps the cuts below.

Two cuts of the same text (founder, Dec 13, 2026):
  full  the podcast episode, the page's Listen line, the transcript and captions: the whole article (layer 1), about 15
        minutes for a study.
  top   the narrated YouTube video of a study: only the top of the page, about 3 minutes: the title, "The finding in one
        sentence", "In 30 seconds" and "What it means" (VIDEO_SECTIONS), each read whole and in page order. Video viewers
        drop off fast, so the short cut gets watched to the end; the podcast keeps the full story with its caveats.
  python3 tools/media/narration.py script <source> --top    prints the video's narration

Spoken-form rewrites (SPEAK) change only how a term is pronounced, never what the text says; the transcript and
subtitles keep the written form.
"""
import hashlib, html, json, os, re, sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MEDIA = os.path.join(ROOT, 'media')
S = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'cards'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

KIND_LABEL = {'study': 'study', 'methods-note': 'methods note'}
# What the closing line says the page offers, by publication type.
KIND_OFFERS = {'study': 'with its frozen protocol, data, code and reviews',
               'methods-note': 'with its sources and links'}
SKIP_TAGS = {'pre', 'table', 'figure', 'script', 'style', 'nav', 'header', 'footer', 'svg', 'details', 'form', 'button',
             'audio', 'video', 'noscript', 'math'}
BLOCK_TAGS = {'h1': 'title', 'h2': 'heading', 'h3': 'subheading', 'p': 'para', 'li': 'para', 'dt': 'para', 'dd': 'para'}
# Sections the site template adds around a page (type label, "About this note"): not part of the article text.
SKIP_CLASSES = {'pubmeta', 'kind-note', 'kicker', 'listen', 'no-audio'}

# Pronunciation only. (pattern, spoken form). Applied to the text sent to the voice, never to transcripts or subtitles.
SPEAK = [
    (r'theeconomicnode\.com', 'the economic node dot com'),
    (r'\bsat/vB\b', 'sats per virtual byte'),
    (r'\bsats/vB\b', 'sats per virtual byte'),
    (r'\bSHA-?256\b', 'S H A 256'),
    (r'\.ots\b', ' dot O T S'),
    (r'\bOpenTimestamps\b', 'Open Timestamps'),
    (r'\bUTXOs\b', 'U T X Os'), (r'\bUTXO\b', 'U T X O'),
    (r'\bBTC\b', 'bitcoin'), (r'\bUSD\b', 'US dollars'),
    (r'\bRPC\b', 'R P C'), (r'\bAPI\b', 'A P I'), (r'\bCSV\b', 'C S V'), (r'\bJSON\b', 'jason'), (r'\bDOI\b', 'D O I'),
    (r'\bBIP-?(\d+)', r'BIP \1'), (r'\bAI\b', 'A I'),
    (r'\be\.g\.,?', 'for example,'), (r'\bi\.e\.,?', 'that is,'), (r'\bvs\.?(?=\s)', 'versus'), (r'\betc\.', 'et cetera'),
    (r'#(\d+)', r'number \1'),
    (r'\b((?:19|20)\d\d)\s*–\s*(\d\d)\b(?!\s*(?:basis|percent|%|BTC|sats))', lambda m: f'{m.group(1)} to {m.group(1)[:2]}{m.group(2)}' if int(m.group(2)) > int(m.group(1)[2:]) else m.group(0)),   # 2014–19 is said "2014 to 2019" (video/audio audit Dec 20)
    (r'(\d)\s*–\s*(\d)', r'\1 to \2'),
    (r'≈', 'about '), (r'×', ' times '), (r'±', ' plus or minus '), (r'→', ', then '),
    (r'\s*[—–]\s*', ', '),
]


def speak(text):
    for pat, rep in SPEAK:
        text = re.sub(pat, rep, text)
    return re.sub(r'\s+', ' ', text).strip()


class _Extract(HTMLParser):
    """Collects (kind, text) blocks from an article, in document order."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.cur, self.kind = [], [], None
        self.skip = 0          # depth inside skipped elements
        self.stack = []        # (tag, skipped?)
        self.in_main = None    # None until we know whether the document has a <main>

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('br', 'img', 'hr', 'meta', 'link', 'input', 'source', 'wbr'):
            if tag == 'br' and self.kind: self.cur.append(' ')
            return
        classes = set((a.get('class') or '').split())
        skipped = tag in SKIP_TAGS or a.get('data-audio') == 'skip' or bool(classes & SKIP_CLASSES) or 'hidden' in a \
            or a.get('aria-hidden') == 'true'
        self.stack.append((tag, skipped))
        if skipped:
            self.skip += 1
            return
        if self.skip == 0 and tag in BLOCK_TAGS:
            if self.kind and tag == 'li':   # nested list inside a list item: flush the outer text first
                self.flush()
            self.kind = BLOCK_TAGS[tag]

    def handle_endtag(self, tag):
        while self.stack:
            t, skipped = self.stack.pop()
            if skipped: self.skip -= 1
            if self.skip == 0 and t in BLOCK_TAGS and self.kind:
                self.flush()
            if t == tag: break

    def handle_data(self, data):
        if self.skip == 0 and self.kind:
            self.cur.append(data)

    def flush(self):
        text = re.sub(r'\s+', ' ', ''.join(self.cur)).strip()
        if text:
            self.blocks.append((self.kind, text))
        self.cur, self.kind = [], None


def extract(doc):
    """Article blocks of a page: inside <main> (or <article>) when the document has one, else the whole body."""
    for tag in ('main', 'article'):
        m = re.search(rf'<{tag}\b[^>]*>(.*)</{tag}>', doc, re.S | re.I)
        if m:
            doc = m.group(1); break
    else:
        doc = re.sub(r'(?is)^.*?<body[^>]*>', '', doc)
    p = _Extract()
    p.feed(doc); p.close()
    if p.kind: p.flush()
    return p.blocks


def split_sentences(text):
    """Sentence split for timing and subtitles. Conservative: keeps abbreviations and decimals whole."""
    protected = re.sub(r'\b(e\.g|i\.e|etc|vs|Dr|Mr|Ms|No|Fig|approx|cf)\.', lambda m: m.group(0).replace('.', '․'), text)
    parts = re.split(r'(?<=[.!?…])["”’)]?\s+(?=[A-Z0-9"“‘(])', protected)
    return [s.replace('․', '.').strip() for s in parts if s.strip()]


NARRATE_METHODS_NOTES = False


def sources():
    """Every published page that gets a narration, newest first."""
    out = []
    reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    for s in reg['studies']:
        page = os.path.join(ROOT, 'studies', s['slug'], 'index.html')
        if not (s.get('published') and os.path.isfile(page)):
            continue
        kind = s.get('kind') or 'study'
        ver = str(s.get('version') or '1')
        out.append({'id': f'{s["slug"]}-v{ver}', 'slug': s['slug'], 'kind': kind, 'title': s['title'],
                    'description': s.get('summary') or '', 'date': s.get('date'), 'version': ver,
                    'path': f'/research/{s["slug"]}/', 'file': os.path.relpath(page, ROOT),
                    'study_dir': os.path.relpath(os.path.dirname(page), ROOT)})
    # Methods notes are reference pages on the site only: no narration, podcast episode or video (founder, Dec 12, 2026).
    notes = os.path.join(ROOT, 'content', 'methods-notes')
    for fn in (sorted(os.listdir(notes)) if os.path.isdir(notes) and NARRATE_METHODS_NOTES else []):
        if not fn.endswith('.html'): continue
        raw = open(os.path.join(notes, fn), encoding='utf-8').read()
        m = re.match(r'<!--(\{.*?\})-->\n', raw, re.S)
        meta = json.loads(m.group(1)) if m else {}
        if meta.get('kind') != 'methods-note' or meta.get('noindex'): continue
        slug = meta['path'].strip('/').split('/')[-1]
        out.append({'id': slug, 'slug': slug, 'kind': 'methods-note', 'title': meta['title'],
                    'description': meta['description'], 'date': meta.get('updated') or meta['date'], 'version': None,
                    'path': meta['path'], 'file': os.path.relpath(os.path.join(notes, fn), ROOT)})
    return sorted(out, key=lambda x: (x['date'] or '', x['id']), reverse=True)


def find(arg):
    a = arg.rstrip('/')
    # A path is compared as a path relative to the repository. (Until Dec 16, 2026 the argument's own relative path was
    # in the list it was compared against, so every argument matched the first source: #9's narrated post got #20's video.)
    keys = {a, os.path.relpath(os.path.abspath(a), ROOT).rstrip('/')} if os.path.exists(a) else {a}
    for s in sources():
        if keys & {s['id'], s['slug'], s['path'].rstrip('/'), s['file'], (s.get('study_dir') or '').rstrip('/')} - {''}:
            return s
    sys.exit(f'{arg}: not a published study or methods note')


def long_date(iso):
    import datetime as dt
    d = dt.date.fromisoformat(iso); return f'{d:%B} {d.day}, {d.year}'


# The sections the narrated video reads (cut "top"), matched on the h2 text; a page's other sections are left out.
VIDEO_SECTIONS = ('The finding in one sentence', 'In 30 seconds', 'What it means', 'What this means for you')
# 'What it means' is the older heading of the same section (VOICE.md renamed it); a page carries one of the two.


def top_blocks(blocks):
    """The VIDEO_SECTIONS of a page, whole (their paragraphs, list items and any h3 inside), in page order. None when
    the page lacks "The finding in one sentence" or "In 30 seconds"; the video then reads the full text."""
    want = {x.lower() for x in VIDEO_SECTIONS}
    out, keep, found = [], False, set()
    for k, t in blocks:
        if k == 'heading':
            keep = t.strip().lower() in want
            if keep: found.add(t.strip().lower())
        if keep:
            out.append((k, t))
    return out if {x.lower() for x in VIDEO_SECTIONS[:2]} <= found else None


def plain_line(slug):
    """The study's plain one-line answer from the register (studies.json `plain`, shown on the Research page), or ''."""
    try:
        with open(os.path.join(ROOT, 'studies.json'), encoding='utf-8') as fh:
            return next((x.get('plain') or '' for x in json.load(fh).get('studies', []) if x.get('slug') == slug), '').strip()
    except OSError:
        return ''


def _para_after(blocks, heading):
    """The first paragraph under the h2 `heading`, or ''."""
    on = False
    for k, t in blocks:
        if k == 'heading':
            on = t.strip().lower() == heading.lower()
        elif on and k == 'para':
            return t
    return ''


def study_hook(src, blocks):
    """The study's published everyday comparison (study.json `hook`, word for word on the page, layer 1), or ''. Studies
    that have one use the video/audio audit's rules (Dec 20, 2026): comparison-first Shorts, a 35 to 40 second narrated
    video and a podcast cold open. Studies without one keep the older forms until their page gets a hook."""
    page = ' '.join(t for _, t in blocks)
    try:
        with open(os.path.join(ROOT, os.path.dirname(src['file']), 'study.json'), encoding='utf-8') as fh:
            hook = (json.load(fh).get('hook') or '').strip()
    except (OSError, KeyError, ValueError):
        return ''
    return hook if hook and hook in page else ''


def short_cut(src, blocks):
    """The narrated video's script blocks for a study with a published hook (founder, Dec 20, 2026, video/audio audit;
    replaces the Dec 13 page top for such studies): the comparison, the finding sentence and "What it doesn't show", each a published sentence, about 35 to 40 seconds.
    None when the page lacks them (the video then reads the page top, or the full text)."""
    fs = _para_after(blocks, 'The finding in one sentence')
    dns = next((t for k, t in blocks if k == 'para' and t.lower().replace('\u2019', "'").startswith("what it doesn't show")), '')
    first = study_hook(src, blocks)
    if not (fs and dns and first):
        return None
    return [(k, t) for k, t in (('para', first), ('para', fs), ('para', dns)) if t]


AUDIO_TRIPS = ('beyond chance', 'for the amount held', 'recorded times were barely pushed', 'Result: Confirmed')


def audio_warnings(blocks):
    """WARN-only checks on a narration's spoken form (spoken-form WARN): ear-trips named by simulated listeners, sentences over 30
    words, and bracketed asides. Returns a list of short strings."""
    text = ' '.join(b['text'] if b['text'].rstrip()[-1:] in '.!?:' else b['text'] + '.' for b in blocks if b['kind'] in ('para', 'heading'))
    out = [f'"{w}" is hard to follow by ear: say it as a plain claim' for w in AUDIO_TRIPS if w.lower() in text.lower()]
    long = [x for x in re.split(r'(?<=[.!?])\s+', text) if len(x.split()) > 30]
    if long:
        out.append(f'{len(long)} sentence(s) over 30 words ("{long[0][:50]}...")')
    n = len(re.findall(r'\([^)]{1,120}\)', text))
    if n > 6:
        out.append(f'{n} bracketed asides (listeners lose the thread; keep the definition, move the rest to layer 2)')
    return out


def script(src, cut='full'):
    """The narration: a list of {kind, text} blocks (kind: intro, title, heading, para, outro). The intro and outro are
    the fixed disclosure; everything between is the page's own text. cut="top" gives the narrated video's script: the
    page top only (VIDEO_SECTIONS), for studies; any other page, or one without that top, gets the full text."""
    doc = open(os.path.join(ROOT, src['file']), encoding='utf-8').read()
    if src['kind'] == 'methods-note':
        doc = doc.split('-->', 1)[1]
    blocks = extract(doc)
    title = src['title']
    label = KIND_LABEL[src['kind']]
    if blocks and blocks[0][0] == 'title':
        title = blocks[0][1]; blocks = blocks[1:]
    top = top_blocks(blocks) if cut == 'top' and src['kind'] == 'study' else None
    short = short_cut(src, blocks) if top is not None else None
    cold = []
    if cut == 'full' and src['kind'] == 'study':   # podcast: 15-second cold open before the disclosure (video/audio audit)
        fs0 = _para_after(blocks, 'The finding in one sentence'); h0 = study_hook(src, blocks)
        if fs0 and h0 and h0 != fs0:
            cold = [('para', h0), ('para', fs0)]
    if short is not None:
        blocks = short
    elif top is not None:
        blocks = top
    blocks = [(k if k not in ('title', 'subheading') else 'heading', t) for k, t in blocks]
    errs = forbidden(' '.join(t for _, t in blocks))
    if errs:
        sys.exit(f'{src["file"]}: refused: ' + '; '.join(errs))
    ver = f', version {src["version"]}' if src.get('version') else ''
    if short is not None:
        outro = (f'Read by an AI-generated voice from the published study, which a human editor approved. '
                 f'The full {label} is at theeconomicnode.com. Research, not financial advice.')
        return [{'kind': k, 'text': t} for k, t in blocks] + [{'kind': 'outro', 'text': outro}]
    if top is not None:
        intro = (f'From The Economic Node: the summary of a {label}, read by an AI-generated voice. '
                 f'Apart from this introduction and a closing note, what follows is the top of the published page{ver}, '
                 f'word for word: the finding, the short summary and what it means.')
        outro = (f'That was the summary of "{title}", a {label} published by The Economic Node on {long_date(src["date"])}. '
                 f'You heard an AI-generated voice reading the published text, which a human editor approved. '
                 f'The full {label}, with its limits, evidence, data and code, is at theeconomicnode.com, and on our podcast. '
                 f'Research, not financial advice.')
    else:
        intro = (f'From The Economic Node: a {label}, read by an AI-generated voice. '
                 f'Apart from this introduction and a closing note, what follows is the published text{ver}, without additions.')
        outro = (f'That was "{title}", a {label} published by The Economic Node on {long_date(src["date"])}. '
                 f'You heard an AI-generated voice reading the published text, which a human editor approved. '
                 f'The full {label}, {KIND_OFFERS[src["kind"]]}, is at theeconomicnode.com. Research, not financial advice.')
    return ([{'kind': k, 'text': t} for k, t in cold] + [{'kind': 'intro', 'text': intro}, {'kind': 'title', 'text': title}]
            + [{'kind': k, 'text': t} for k, t in blocks] + [{'kind': 'outro', 'text': outro}])


def forbidden(text):
    from card import FORBIDDEN
    return [f'"{m.group(0)}": {why}' for pat, why in FORBIDDEN for m in re.finditer(pat, text, re.I)]


def script_text(blocks):
    """The transcript: written form, one block per paragraph, headings on their own lines."""
    out = []
    for b in blocks:
        out.append(('## ' if b['kind'] == 'heading' else '# ' if b['kind'] == 'title' else '') + b['text'])
    return '\n\n'.join(out) + '\n'


def script_sha(blocks):
    return hashlib.sha256(script_text(blocks).encode('utf-8')).hexdigest()


def words(blocks):
    return sum(len(b['text'].split()) for b in blocks)


def episode(src):
    f = os.path.join(MEDIA, src['id'], 'episode.json')
    return json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else None


def state(src):
    """missing (no media yet), stale (the page's text changed since the media were made) or current."""
    ep = episode(src)
    if not ep: return 'missing'
    if ep.get('script_sha256') != script_sha(script(src)):
        return 'stale'
    # The narrated video reads only the page top (Dec 13, 2026): a video made from another script is remade.
    if 'video.mp4' in ep.get('assets', {}) and (ep.get('video') or {}).get('script_sha256') != script_sha(script(src, 'top')):
        return 'stale'
    import tts   # a new narrator remakes every episode
    return 'current' if ep.get('voice', {}).get('voice') == tts.VOICE else 'stale'


def main(a):
    if a[:1] == ['list']:
        for s in sources():
            b = script(s)
            v = script(s, 'top')
            print(f'{state(s):8} {s["id"]:50} {s["kind"]:13} {words(b):5} words, about {words(b) / 155:.1f} min'
                  f' (video {words(v) / 155:.1f} min)')
    elif len(a) in (2, 3) and a[0] == 'script' and a[2:] in ([], ['--top']):
        b = script(find(a[1]), 'top' if a[2:] else 'full')
        sys.stdout.write(script_text(b))
        print(f'\n[{words(b)} words, about {words(b) / 155:.1f} minutes]', file=sys.stderr)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
