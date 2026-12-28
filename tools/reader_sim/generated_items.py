#!/usr/bin/env python3
"""Generated and templated public texts for the newcomer-comprehension gate (founder, Dec 21, 2026: "it should be all").

short_items.collect() adds these to the study, page and glossary items: queued and banked posts, card sentences, video
captions, podcast and feed descriptions, account bios, outside-listing entries, llms.txt, the welcome email, and the
weekly digest (its fixed lines and the study fields it copies). Each collector reads the file that generates or holds
the text, so a new post or a regenerated feed is read the next time the gate runs. tools/comprehension_coverage.py
lists every text-bearing file that no collector claims.
"""
import datetime as dt, glob, json, os, re, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)


def _toml(p):
    try: return tomllib.load(open(p, 'rb'))
    except Exception: return {}


def _add(items, add, id_, kind, text, meaning=None):
    add(items, id_, kind, text, meaning or text)


def posts(root, add):
    items = []
    sys.path.insert(0, os.path.join(root, 'tools', 'distribute'))
    import postqueue as q   # the parsed queue, so the texts are exactly what each platform would send
    # Founder, Dec 24, 2026 (compute audit): the gate counts only texts that can still change. A post whose slot has expired
    # was sent or will never be sent with this text (publish.py skips it), and a bank wording has no slot: it is rewritten
    # and read when it is queued, and check.py blocks an unread queued post. Their old records stay in comprehension.json.
    now = dt.datetime.now(dt.timezone.utc)
    for post in q.load_all()[0]:
        if post.expired(now): continue
        for platform in post.platforms:
            for i, part in enumerate(post.parts(platform), 1):
                _add(items, add, f'post:{post.id}:{platform}:{i}', 'post', __import__('short_items').post_text(part.get('text')))
    for c in _toml(os.path.join(root, 'distribution', 'postcards.toml')).get('card') or []:
        _add(items, add, f'card:{c.get("id")}', 'card_sentence', c.get('sentence'))
    return items


def media(root, add):
    items = []
    for p in sorted(glob.glob(os.path.join(root, 'distribution', 'queue', '*', 'video.json'))):
        try: d = json.load(open(p, encoding='utf-8'))
        except Exception: continue
        vid = os.path.basename(os.path.dirname(p))
        _add(items, add, f'video-json:{vid}:title', 'media_text', d.get('title'))
        for i, sl in enumerate(d.get('slides') or [], 1): _add(items, add, f'video-json:{vid}:{i}', 'media_text', sl.get('caption'))
    for p in sorted(glob.glob(os.path.join(root, 'distribution', 'media', '*.toml'))):
        d, slug = _toml(p), os.path.basename(p)[:-5]
        for i, s in enumerate((d.get('video') or {}).get('slides') or [], 1):
            _add(items, add, f'video:{slug}:{i}', 'media_text', s.get('caption'))
        for k, v in (d.get('podcast') or {}).items():
            if isinstance(v, str): _add(items, add, f'podcast:{slug}:{k}', 'media_text', v)
    return items


def bios(root, add):
    items = []
    for sect, d in _toml(os.path.join(root, 'distribution', 'profile.toml')).items():
        if not isinstance(d, dict): continue
        for k in ('text', 'description', 'about'):
            _add(items, add, f'bio:{sect}:{k}', 'bio', d.get(k))
    return items


def listings(root, add):
    items = []
    for p in sorted(glob.glob(os.path.join(root, 'distribution', 'submissions', '*.toml'))):
        d = _toml(p)
        _add(items, add, f'listing:{os.path.basename(p)[:-5]}', 'listing', re.sub(r'^[-*]\s*\[[^\]]*\]\([^)]*\)\s*[–-]\s*', '', d.get('entry') or ''))
    # llms-full.txt is long machine-readable text (URLs, hashes, version numbers), outside the six-reader gate by the founder-side
    # coordinator's ruling of Dec 23, 2026 (reader-runs-dec23); only the short llms.txt is read. A version bump changes its method line.
    for name in ('llms.txt',):
        p = os.path.join(root, 'dist', name)
        if os.path.isfile(p):
            for i, para in enumerate(re.split(r'\n\s*\n', open(p, encoding='utf-8').read())[:12]):
                if not para.lstrip().startswith(('#', '-', '[', '>')): _add(items, add, f'llms:{name}:{i}', 'listing', para)
    fj = os.path.join(root, 'dist', 'feed.json')
    if os.path.isfile(fj):
        for it in json.load(open(fj, encoding='utf-8')).get('items', []):
            _add(items, add, f'feed:{it.get("id")}', 'feed_text', it.get('summary'))
    pf = os.path.join(root, 'dist', 'podcast', 'feed.xml')
    if os.path.isfile(pf):
        for i, m in enumerate(re.findall(r'<item>.*?</item>', open(pf, encoding='utf-8').read(), re.S)):
            d = re.search(r'<description>(.*?)</description>', m, re.S)
            if d: _add(items, add, f'podcast-feed:{i}', 'feed_text', re.sub(r'<!\[CDATA\[|\]\]>', '', d.group(1)))
    return items


def layer_leads(root, add):
    items = []
    for k, text in (json.load(open(os.path.join(root, 'site.json'), encoding='utf-8')).get('layer_leads') or {}).items():
        if not k.startswith('_'): _add(items, add, f'site:layer-lead:{k}', 'page_lede', text)
    return items


def emails(root, add):
    items = []
    p = os.path.join(root, 'distribution', 'welcome-email.md')
    if os.path.isfile(p):
        for i, para in enumerate(re.split(r'\n\s*\n', open(p, encoding='utf-8').read())):
            if para.strip() and not para.startswith(('Subject:', '{{')): _add(items, add, f'welcome:{i}', 'email_text', re.sub(r'[*\[\]]|\(http[^)]*\)', '', para))
    try:
        sys.path.insert(0, os.path.join(root, 'tools', 'distribute')); sys.path.insert(0, os.path.join(root, 'tools'))
        import digest
        for n in ('ONE_LEAD', 'REPLY_LINE', 'EMAIL_PROMISE', 'FOOTER_START'):
            _add(items, add, f'digest:{n}', 'email_text', getattr(digest, n, ''))
        for it in digest.publications(root):   # the study fields the digest copies, as it copies them
            for k in ('question', 'finding', 'short_answer', 'for_you', 'why', 'limitation', 'description'):
                _add(items, add, f'digest:{it.get("url", "")}:{k}', 'email_text', it.get(k), it.get('finding') or '')
    except Exception as e:   # noqa: BLE001
        print(f'  note: digest texts not collected ({type(e).__name__}: {e})', file=sys.stderr)
    return items


COLLECTORS = {   # source id -> (collector, files it claims: globs from the repo root)
    'posts, banks, cards': (posts, ['distribution/queue/*/post.toml', 'distribution/bank/*.toml', 'distribution/postcards.toml', 'distribution/held/*/post.toml*']),
    'video and podcast text': (media, ['distribution/media/*.toml', 'distribution/queue/*/video.json']),
    'account bios': (bios, ['distribution/profile.toml']),
    'listings, llms.txt, feeds': (listings, ['distribution/submissions/*.toml', 'dist/llms*.txt', 'dist/feed.json', 'dist/feed.xml', 'dist/podcast/feed.xml']),
    'study section leads': (layer_leads, ['site.json']),
    'welcome email and digest': (emails, ['distribution/welcome-email.md', 'tools/distribute/digest.py', 'tools/distribute/welcome.py']),
}


def collect(root, add, strict=False):
    """strict (the gate's --all, release checks): a collector that raises, or returns nothing, is an error, never fewer texts."""
    out = []
    for name, (fn, _) in COLLECTORS.items():
        try: got = fn(root, add)
        except Exception as e:
            if strict: raise RuntimeError(f'comprehension collector "{name}" failed: {type(e).__name__}: {e}') from e
            print(f'  note: {name} not collected ({type(e).__name__}: {e})', file=sys.stderr); continue
        if strict and not got: raise RuntimeError(f'comprehension collector "{name}" found no texts (is dist/ built?)')
        out += got
    return out
