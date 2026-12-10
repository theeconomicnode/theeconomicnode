"""
postqueue.py: loads and checks the distribution post queue (distribution/queue/<id>/post.toml).

Standard library only, so the pull-request check needs no installs. See distribution/queue/README.md for the format
and distribution/PLAYBOOK.md for the rules these checks enforce.
"""
import datetime as dt, json, os, re, struct, tomllib, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, 'distribution', 'queue')
SITE = 'https://theeconomicnode.com'
PLATFORMS = ('bluesky', 'mastodon', 'nostr', 'x', 'youtube', 'email')
KINDS = ('test', 'study', 'note', 'statistics', 'correction', 'announcement', 'video')
MAX_VIDEO_BYTES = 95_000_000      # Bluesky accepts 100 MB; keep a margin
VIDEO_PLATFORMS = ('bluesky', 'x', 'youtube')   # where [video] is sent; email and Nostr never carry it
MAX_IMAGE_BYTES = 950_000          # Bluesky's documented limit is 1,000,000 bytes; keep a margin
MAX_IMAGES = 4
# Labels describe presentation only (PLAYBOOK.md section 13): they feed the metrics report, never topic choice.
LABEL_KEYS = {'format', 'hook', 'visual', 'link_position', 'experiment', 'arm'}
MAX_PARTS = 8                      # the playbook asks for 6 or fewer; more is an error
URL_RE = re.compile(r'https?://[^\s<>"\')\]]+[^\s<>"\')\].,;:!?]')

# Wording a post in the institution's name must never use (PLAYBOOK.md, "What a post may not claim").
FORBIDDEN = [
    (r'\bpeer[- ]review', 'AI or internal review is never called peer review'),
    (r'\bfirst[- ]ever\b|\bthe first (?:to|organi[sz]ation|study|institution)\b', 'never claim to be first'),
    (r'\bonly (?:organi[sz]ation|institution|research)', 'never claim to be the only one'),
    (r'\bprice (?:target|prediction|forecast)', 'no price predictions'),
    (r'\bwill (?:hit|reach|go to) \$', 'no price predictions'),
    (r'\b(?:buy|sell|accumulate|dump) (?:bitcoin|btc|now)\b', 'no trading advice'),
    (r'\bto the moon\b|\bnot a drill\b|\bhuge if true\b', 'not our voice'),
    (r'\bguarantee[sd]?\b', 'never manufacture certainty'),
]
# Wording that is sometimes legitimate but usually overclaims: a warning the founder sees in the check output.
CAUTION = [
    (r'\bprove[sdn]?\b|\bproof\b', 'say what the evidence shows, at its evidence stage; "proves" almost always overclaims'),
    (r'\bAI[- ]native\b', 'do not lead with AI in public; the About page discloses how the work is made'),
    (r'\bbreaking\b|\bshocking\b|\bstunning\b|\bmassive\b', 'not our voice'),
    (r'\bpayments?\b', 'outputs, transactions and payments are different things; check this is the right term'),
    (r'#\w', 'hashtags: at most one, and only where the platform uses them for discovery'),
    (r'\bthread\b.*🧵|🧵', 'no thread emoji'),
]
ADDRESS_RE = re.compile(r'\b(?:bc1|tb1)[02-9ac-hj-np-z]{8,87}\b|\b[13][a-km-zA-HJ-NP-Z1-9]{25,34}\b', re.I)
HEX64_RE = re.compile(r'\b[0-9a-fA-F]{64}\b')
IPV4_RE = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
XPUB_RE = re.compile(r'\b[xyzt]pub[1-9A-HJ-NP-Za-km-z]{20,}\b')


class Post:
    def __init__(self, path, data):
        self.dir = os.path.dirname(path)
        self.path = path
        self.data = data
        self.id = data.get('id')
        self.kind = data.get('kind')
        self.scheduled = data.get('scheduled')
        self.platforms = list(data.get('platforms', []))
        self.source = data.get('source')
        self.expires_after_hours = data.get('expires_after_hours', 72)
        self.labels = dict(data.get('labels', {}))

    def parts(self, platform):
        """The parts (thread posts) for one platform: its variant if there is one, else the default parts."""
        v = self.data.get('variants', {}).get(platform)
        return v['parts'] if v and 'parts' in v else self.data.get('parts', [])

    def due(self, now):
        return self.scheduled <= now

    def expired(self, now):
        h = self.expires_after_hours
        return bool(h) and now > self.scheduled + dt.timedelta(hours=h)

    def image_path(self, img):
        return os.path.join(self.dir, img['file'])


def load_all(queue=QUEUE):
    """Returns (posts, errors). A post that cannot be parsed is reported as an error, never skipped silently."""
    posts, errors = [], []
    if not os.path.isdir(queue):
        return posts, errors
    for name in sorted(os.listdir(queue)):
        d = os.path.join(queue, name)
        if not os.path.isdir(d):
            continue
        p = os.path.join(d, 'post.toml')
        if not os.path.isfile(p):
            errors.append(f'{name}: no post.toml')
            continue
        try:
            with open(p, 'rb') as f:
                posts.append(Post(p, tomllib.load(f)))
        except tomllib.TOMLDecodeError as e:
            errors.append(f'{name}/post.toml: not valid TOML: {e}')
    return posts, errors


# ---- length rules -------------------------------------------------------------------------------------------------

def _weighted_x(text):
    """X's weighted length (twitter-text v3): URLs count 23; most Latin text 1 per character, other scripts and emoji 2."""
    n, last = 0, 0
    for m in URL_RE.finditer(text):
        n += _x_chars(text[last:m.start()]) + 23
        last = m.end()
    return n + _x_chars(text[last:])


def _x_chars(s):
    n = 0
    for ch in unicodedata.normalize('NFC', s):
        c = ord(ch)
        n += 1 if (c <= 4351 or 8192 <= c <= 8205 or 8208 <= c <= 8223 or 8242 <= c <= 8247) else 2
    return n


def _mastodon_len(text):
    """Mastodon counts code points, with every URL counted as 23."""
    n, last = 0, 0
    for m in URL_RE.finditer(text):
        n += len(text[last:m.start()]) + 23
        last = m.end()
    return n + len(text[last:])


def text_length(platform, text):
    if platform == 'x':
        return _weighted_x(text)
    if platform == 'mastodon':
        return _mastodon_len(text)
    # Bluesky counts graphemes; code points are never fewer, so checking code points is safe.
    return len(text)


# youtube: the video description; email: sent from [article], parts are not used
LIMITS = {'bluesky': 300, 'mastodon': 500, 'x': 280, 'nostr': 2000, 'youtube': 5000, 'email': 100000}


# ---- images -------------------------------------------------------------------------------------------------------

def image_info(path):
    """(mime, width, height) for a PNG or JPEG, read from the file header. Raises ValueError for anything else."""
    with open(path, 'rb') as f:
        head = f.read(32)
        if head[:8] == b'\x89PNG\r\n\x1a\n':
            w, h = struct.unpack('>II', head[16:24])
            return 'image/png', w, h
        if head[:2] == b'\xff\xd8':
            f.seek(2)
            while True:
                marker = f.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    break
                size = struct.unpack('>H', f.read(2))[0]
                if marker[1] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    h, w = struct.unpack('>xHH', f.read(5))
                    return 'image/jpeg', w, h
                f.seek(size - 2, 1)
    raise ValueError('not a PNG or JPEG')


# ---- checks -------------------------------------------------------------------------------------------------------

def published_slugs():
    with open(os.path.join(ROOT, 'studies.json')) as f:
        reg = json.load(f)
    return {s['slug'] for s in reg.get('studies', []) if s.get('published')}


def check_post(post, published=None):
    """Returns (errors, warnings) for one post. Errors block the merge check; warnings are for the founder to read."""
    E, W = [], []
    d = post.data
    name = os.path.basename(post.dir)
    if published is None:
        published = published_slugs()

    if post.id != name:
        E.append(f'id "{post.id}" must equal the folder name "{name}"')
    if post.kind not in KINDS:
        E.append(f'kind must be one of {", ".join(KINDS)}')
    if not isinstance(post.scheduled, dt.datetime) or post.scheduled.tzinfo is None:
        E.append('scheduled must be a date and time with a time zone, e.g. 2027-01-14T15:00:00Z')
    if not post.platforms or any(p not in PLATFORMS for p in post.platforms):
        E.append(f'platforms must be a non-empty list drawn from {", ".join(PLATFORMS)}')
    if not isinstance(post.expires_after_hours, int) or post.expires_after_hours < 0:
        E.append('expires_after_hours must be a whole number of hours (0 = never)')
    elif post.expires_after_hours == 0 and post.kind != 'test':
        E.append('only test posts may never expire')
    unknown = set(d) - {'id', 'kind', 'scheduled', 'platforms', 'source', 'expires_after_hours', 'parts', 'variants',
                        'allow_hex', 'claims', 'labels', 'article', 'video'}
    if unknown:
        E.append(f'unknown fields: {", ".join(sorted(unknown))}')
    labels = d.get('labels', {})
    if not isinstance(labels, dict) or set(labels) - LABEL_KEYS or not all(isinstance(v, str) for v in labels.values()):
        E.append(f'labels must be a table of text values with keys from {", ".join(sorted(LABEL_KEYS))}')
    elif ('experiment' in labels) != ('arm' in labels):
        E.append('an experiment label needs an arm label (and an arm needs an experiment)')
    for v in d.get('variants', {}):
        if v not in PLATFORMS:
            E.append(f'variant for unknown platform "{v}"')

    # Source: every post except a test or a plain announcement points to a published page on the site.
    src = post.source
    if post.kind in ('study', 'note', 'statistics', 'correction'):
        if not src:
            E.append(f'a {post.kind} post needs source = "<the published page on {SITE}>"')
    if src:
        if not src.startswith(SITE + '/'):
            E.append(f'source must be a page on {SITE}')
        m = re.match(re.escape(SITE) + r'/research/([^/]+)/', src or '')
        if m and m.group(1) not in published:
            E.append(f'source points to study "{m.group(1)}", which is not published (studies.json); '
                     'posts may only draw on published work')
    if post.kind in ('study', 'note', 'correction') and not d.get('claims'):
        E.append('list each factual claim and the sentence of the source that supports it under [[claims]] '
                 '(claim = "...", support = "..."), so the founder can check them before merging')

    art = d.get('article')
    if art is not None:
        E += check_article(post, art)
    if 'email' in (post.platforms or []):
        if art is None:
            E.append('email sends the [article] (title as subject, body as the email): add one, or remove "email"')
        if post.kind not in ('study', 'note', 'correction'):
            E.append('email is only for study, note and correction posts')
    vid = d.get('video')
    if vid is not None or post.kind == 'video' or 'youtube' in (post.platforms or []):
        E += check_video(post, vid)

    allow_hex = set(d.get('allow_hex', []))
    for platform in post.platforms or []:
        parts = post.parts(platform)
        if not parts:
            E.append(f'{platform}: no parts')
            continue
        if len(parts) > MAX_PARTS:
            E.append(f'{platform}: {len(parts)} parts; at most {MAX_PARTS}')
        elif len(parts) > 6:
            W.append(f'{platform}: {len(parts)} parts; the playbook asks for 6 or fewer')
        for i, part in enumerate(parts, 1):
            where = f'{platform} part {i}'
            text = part.get('text', '')
            if not text.strip() and not part.get('images'):
                E.append(f'{where}: empty')
            n, lim = text_length(platform, text), LIMITS[platform]
            if n > lim:
                E.append(f'{where}: {n} characters as {platform} counts them; the limit is {lim}')
            if platform == 'bluesky' and len(text.encode()) > 3000:
                E.append(f'{where}: over 3,000 bytes')
            imgs = part.get('images', [])
            if len(imgs) > MAX_IMAGES:
                E.append(f'{where}: {len(imgs)} images; at most {MAX_IMAGES}')
            if imgs and platform == 'x':
                W.append(f'{where}: X posts are sent as text only for now; its images will be left off')
            for img in imgs:
                _check_image(post, img, platform, where, E)
    # Content rules: the same text is checked once per platform variant, but each problem is reported once.
    seen = set()
    texts = [(p, i, part.get('text', '')) for p in (post.platforms or []) for i, part in enumerate(post.parts(p), 1)]
    texts += [(p, i, img.get('alt', '')) for p in (post.platforms or []) for i, part in enumerate(post.parts(p), 1)
              for img in part.get('images', [])]
    if isinstance(art, dict):
        texts += [('nostr', 'article', str(art.get(k, ''))) for k in ('title', 'summary', 'body')]
    if isinstance(vid, dict):
        texts += [('video', 'video', str(vid.get(k, ''))) for k in ('title', 'alt')]
    for platform, i, text in texts:
        stripped = URL_RE.sub(' ', text)
        for pat, why in FORBIDDEN:
            for m in re.finditer(pat, stripped, re.I):
                key = ('E', m.group(0).lower(), why)
                if key not in seen:
                    seen.add(key)
                    E.append(f'"{m.group(0)}": {why}')
        for pat, why in CAUTION:
            for m in re.finditer(pat, stripped, re.I):
                key = ('W', m.group(0).lower(), why)
                if key not in seen:
                    seen.add(key)
                    W.append(f'"{m.group(0)}": {why}')
        for rx, why in ((ADDRESS_RE, 'looks like a Bitcoin address; aggregates only, never addresses'),
                        (XPUB_RE, 'looks like an extended public key'),
                        (IPV4_RE, 'looks like an IP address')):
            for m in rx.finditer(stripped):
                key = ('E', m.group(0), why)
                if key not in seen:
                    seen.add(key)
                    E.append(f'"{m.group(0)}": {why}')
        for m in HEX64_RE.finditer(stripped):
            if m.group(0).lower() not in {h.lower() for h in allow_hex}:
                key = ('E', m.group(0), 'hex')
                if key not in seen:
                    seen.add(key)
                    E.append(f'"{m.group(0)[:12]}...": 64 hex characters could be a transaction id; if it is a '
                             'file hash that the post is meant to show, list it in allow_hex')
        for m in URL_RE.finditer(text):
            if not m.group(0).startswith(SITE):
                key = ('W', m.group(0), 'url')
                if key not in seen:
                    seen.add(key)
                    W.append(f'link outside our site: {m.group(0)} (link to our own pages; cite others there)')
    return E, W


VIDEO_KEYS = {'file', 'title', 'alt', 'release', 'sha256', 'synthetic'}


def release_asset(release, name):
    """The media/<id>/episode.json entry for a video kept in a GitHub release (tools/media/make_media.py), or None."""
    d = os.path.join(ROOT, 'media')
    for ep_id in (os.listdir(d) if os.path.isdir(d) else []):
        f = os.path.join(d, ep_id, 'episode.json')
        if os.path.isfile(f):
            ep = json.load(open(f, encoding='utf-8'))
            if ep.get('release') == release:
                return ep.get('assets', {}).get(name)
    return None


def check_video(post, vid):
    """[video]: one captioned MP4 made by tools/distribute/video.py from published chart cards. It is attached to part 1
    on Bluesky and X, and uploaded to YouTube with part 1's text as the description. Sent only when VIDEO_ENABLED is true."""
    E = []
    if not isinstance(vid, dict):
        return ['a video post needs a [video] table (file, title, alt)']
    if post.kind != 'video':
        E.append('a [video] belongs in a post of kind = "video"')
    if set(vid) - VIDEO_KEYS:
        E.append(f'video: unknown fields {", ".join(sorted(set(vid) - VIDEO_KEYS))}')
    bad = [p for p in post.platforms or [] if p not in VIDEO_PLATFORMS]
    if bad:
        E.append(f'video posts go only to {", ".join(VIDEO_PLATFORMS)}, not {", ".join(bad)}')
    f = vid.get('file', '')
    if vid.get('release'):
        # A long narrated video (tools/media/make_media.py) lives in a GitHub release, not in the queue; publish.py fetches
        # it and checks its sha256 before sending. Too long for Bluesky and X, so YouTube only, flagged as synthetic.
        a = release_asset(vid['release'], f)
        if not a:
            E.append(f'video {f} is not listed in any media/<id>/episode.json with release {vid["release"]}')
        elif a.get('sha256') != vid.get('sha256'):
            E.append(f'video.sha256 does not match media episode.json for {vid["release"]}/{f}')
        if [p for p in post.platforms or [] if p != 'youtube']:
            E.append('a release (long-form) video goes to youtube only')
        if vid.get('synthetic') is not True:
            E.append('a narrated video must set synthetic = true (AI voice, disclosed to YouTube)')
    elif not f or '/' in f or not f.endswith('.mp4'):
        E.append('video.file must be an .mp4 file name in the post folder')
    elif not os.path.isfile(os.path.join(post.dir, f)):
        E.append(f'video {f} not found')
    elif os.path.getsize(os.path.join(post.dir, f)) > MAX_VIDEO_BYTES:
        E.append(f'video {f} is over {MAX_VIDEO_BYTES:,} bytes')
    t = vid.get('title', '')
    if not t.strip() or len(t) > 100 or '<' in t or '>' in t:
        E.append('video.title is required: at most 100 characters, no < or > (YouTube rules)')
    if len((vid.get('alt') or '').strip()) < 40:
        E.append('video.alt: describe the video for someone who can\'t see it (at least 40 characters)')
    if 'youtube' in (post.platforms or []) and len(post.parts('youtube')) != 1:
        E.append('youtube takes exactly one part (the description)')
    return E


ARTICLE_KEYS = {'title', 'summary', 'body', 'image', 'slug'}


def check_article(post, art):
    """[article]: a Nostr long-form copy (NIP-23, kind 30023) of a published page, sent before the Nostr thread."""
    E = []
    if not isinstance(art, dict):
        return ['article must be a table']
    if 'nostr' not in (post.platforms or []):
        E.append('an [article] is sent on Nostr only: add "nostr" to platforms or remove it')
    if post.kind not in ('study', 'note', 'correction'):
        E.append('an [article] is only for study, note and correction posts')
    if set(art) - ARTICLE_KEYS:
        E.append(f'article: unknown fields {", ".join(sorted(set(art) - ARTICLE_KEYS))}')
    for k, lim in (('title', 200), ('summary', 500), ('body', 60000)):
        v = art.get(k)
        if not isinstance(v, str) or not v.strip():
            E.append(f'article.{k} is required')
        elif len(v) > lim:
            E.append(f'article.{k}: {len(v)} characters; at most {lim}')
    if 'image' in art and not str(art['image']).startswith(SITE + '/'):
        E.append(f'article.image must be a URL on {SITE}')
    if 'slug' in art and not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,80}', str(art['slug'])):
        E.append('article.slug: lower-case letters, digits and hyphens only')
    nparts = post.parts('nostr') if 'nostr' in (post.platforms or []) else []
    if nparts and len(nparts[0].get('text', '')) > LIMITS['nostr'] - 120:
        E.append(f'nostr part 1: keep it under {LIMITS["nostr"] - 120} characters; the article link is added to it')
    if isinstance(art.get('body'), str) and post.source and post.source not in art['body']:
        E.append(f'article.body must link to the published page ({post.source})')
    return E


def article_slug(post):
    """The NIP-23 "d" identifier: stable per page, so a corrected copy replaces the earlier one on relays."""
    art = post.data['article']
    if art.get('slug'):
        return art['slug']
    path = (post.source or '')[len(SITE):].strip('/')
    return re.sub(r'[^a-z0-9-]+', '-', path.lower()).strip('-') or post.id


def _check_image(post, img, platform, where, E):
    f = img.get('file')
    if not f or '/' in f or '\\' in f or f.startswith('.'):
        E.append(f'{where}: image file must be a file name in the post folder')
        return
    path = post.image_path(img)
    if not os.path.isfile(path):
        E.append(f'{where}: image {f} not found')
        return
    size = os.path.getsize(path)
    if size > MAX_IMAGE_BYTES:
        E.append(f'{where}: {f} is {size:,} bytes; at most {MAX_IMAGE_BYTES:,}')
    try:
        image_info(path)
    except ValueError as e:
        E.append(f'{where}: {f}: {e}')
    alt = (img.get('alt') or '').strip()
    if len(alt) < 40:
        E.append(f'{where}: {f} needs alt text of at least 40 characters (PLAYBOOK.md, "Charts and alt text")')
    if len(alt) > 1000:
        E.append(f'{where}: {f} alt text is {len(alt)} characters; at most 1,000')
    if platform == 'nostr':
        url = img.get('url', '')
        if not url.startswith(SITE + '/'):
            E.append(f'{where}: Nostr has no image upload, so {f} needs url = "<the same image published on {SITE}>"')
