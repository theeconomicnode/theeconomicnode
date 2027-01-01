"""
postqueue.py: loads and checks the distribution post queue (distribution/queue/<id>/post.toml).

Standard library only, so the pull-request check needs no installs. See distribution/queue/README.md for the format
and distribution/PLAYBOOK.md for the rules these checks enforce.
"""
import datetime as dt, json, os, re, struct, sys, tomllib, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, 'distribution', 'queue')
SITE = 'https://theeconomicnode.com'
# Founder rules set posting times in New York time: launches in the 9 to 10 AM release window, the daily post at 4 PM
# (Dec 18, 2026). Times are computed in America/New_York and written in UTC, so they stay right across daylight saving
# (release-process audit item 4, founder, Dec 19, 2026: fixed UTC times would drift an hour late from March 14, 2027).
from zoneinfo import ZoneInfo
NY = ZoneInfo('America/New_York')
LAUNCH_TIME = dt.time(9, 45)        # the launch thread, inside the 9-10 AM release window
VIDEO_TIME = dt.time(10, 0)         # videos and Shorts on later days
# Founder, Dec 19, 2026 18:47Z: THREE posts a day, staggered, replacing the provisional one a day. Morning (the release
# launch time), midday and the 4 PM post, New York time. Every platform gets all three; they are drawn from the study banks.
DAILY_POST_TIMES = (dt.time(9, 45), dt.time(12, 30), dt.time(16, 0))
DAILY_POST_TIME = DAILY_POST_TIMES[-1]   # the 4 PM post (unchanged: the rewritten queue already sits there)
MAX_SLOT_POSTS_PER_DAY = len(DAILY_POST_TIMES)
MIN_SLOT_GAP_HOURS = 2             # two slot posts the same day are at least this far apart


# ---------- distribution-only media data (founder, Dec 19, 2026, release-process audit item 6) ----------
# A study's social video slides ("video") and Shorts scripts ("shorts") live in distribution/media/<slug>.toml, outside
# the signed study package, so a media fix is a post-only change that needs no re-signing. Editorial research fields stay
# in the signed study.json. Older packages may still carry the two blocks in study.json: read as a fallback.
MEDIA_DIR = os.path.join(ROOT, 'distribution', 'media')
MEDIA_KEYS = ('video', 'shorts')

def media_file(slug): return os.path.join(MEDIA_DIR, f'{slug}.toml')

def with_media(st):
    """study.json data with its video and shorts blocks from distribution/media/<slug>.toml when that file exists."""
    f = media_file(st.get('slug', ''))
    if not os.path.isfile(f): return st
    try:
        with open(f, 'rb') as fh: m = tomllib.load(fh)
    except tomllib.TOMLDecodeError as e:
        raise SystemExit(f'distribution/media/{st["slug"]}.toml: not valid TOML: {e}')
    both = [k for k in MEDIA_KEYS if k in m and k in st]
    if both:
        raise SystemExit(f'{" and ".join(both)} defined both in distribution/media/{st["slug"]}.toml and in study.json: keep one')
    out = dict(st)
    out.update({k: m[k] for k in MEDIA_KEYS if k in m})
    return out

def limits_short(slug):
    """True when the study's media file asks for the second, limits Short (limits_short = true at the top of the file).
    A [[shorts]] block with angle "limits" only holds its lines; it does not ask for the Short (founder, Dec 30, 2026)."""
    f = media_file(slug)
    if not os.path.isfile(f): return False
    with open(f, 'rb') as fh: return tomllib.load(fh).get('limits_short') is True

def _toml_val(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return str(v)
    if isinstance(v, list): return '[' + ', '.join(_toml_val(x) for x in v) + ']'
    return json.dumps(str(v), ensure_ascii=False)   # a JSON string is a valid TOML basic string

def media_toml(slug, blocks):
    """TOML text for distribution/media/<slug>.toml from {'video': {'slides': [...]}, 'shorts': [...]}."""
    L = [f'# Distribution-only media data for studies/{slug}/ (outside the signed package; founder, Dec 19, 2026).',
         '# Every caption and line must be word for word on the published page (package.py and shorts.py check it).', '']
    v = blocks.get('video')
    if v:
        L += ['[video]'] + [f'{k} = {_toml_val(x)}' for k, x in v.items() if k != 'slides'] + ['']
        for sl in v.get('slides') or []:
            L += ['[[video.slides]]'] + [f'{k} = {_toml_val(x)}' for k, x in sl.items()] + ['']
    for sh in blocks.get('shorts') or []:
        L += ['[[shorts]]'] + [f'{k} = {_toml_val(x)}' for k, x in sh.items()] + ['']
    return '\n'.join(L).rstrip('\n') + '\n'

def move_media(study_dir):
    """Moves study.json's video and shorts blocks into distribution/media/<slug>.toml (keeping study.json's own
    formatting: one-space indent, a final newline). Returns the files written; the study must be re-signed after."""
    p = os.path.join(study_dir, 'study.json')
    with open(p, encoding='utf-8') as fh: raw = fh.read()
    st = json.loads(raw)
    blocks = {k: st[k] for k in MEDIA_KEYS if k in st}
    if not blocks: return []
    f = media_file(st['slug'])
    if os.path.isfile(f): raise SystemExit(f'{f} already exists: merge the study.json blocks into it by hand')
    os.makedirs(MEDIA_DIR, exist_ok=True)
    with open(f, 'w', encoding='utf-8') as fh: fh.write(media_toml(st['slug'], blocks))
    with open(f, 'rb') as fh:
        if {k: v for k, v in tomllib.load(fh).items()} != blocks: raise SystemExit(f'{f}: round trip differs; not moved')
    indent = 1 if raw.startswith('{\n "') else 2
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps({k: v for k, v in st.items() if k not in MEDIA_KEYS}, indent=indent, ensure_ascii=False) + '\n')
    return [f, p]

def ny(day, t):
    """A New York wall-clock time on `day`, as an aware UTC datetime."""
    return dt.datetime.combine(day, t, NY).astimezone(dt.timezone.utc)


def ny_stamp(day, t):
    """The same, as the TOML value a post's `scheduled` field takes (e.g. 2027-03-15T13:45:00Z)."""
    return ny(day, t).strftime('%Y-%m-%dT%H:%M:00Z')
PROMISE = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8')).get('promise', '')
# The closing line of every generated video description (founder decision, December 10, 2026: the promise line beside
# the Charter tagline; conversion path: a link to subscribe). Voice rules: distribution/VOICE.md.
SIGNOFF = (f'The Economic Node: {PROMISE[:1].lower() + PROMISE[1:]} Independent research into Bitcoin as an economic system. '
           f'New findings by email: {SITE}/subscribe/\nNot financial advice. CC BY 4.0.')
PLATFORMS = ('bluesky', 'mastodon', 'nostr', 'x', 'youtube', 'email')
KINDS = ('test', 'study', 'note', 'statistics', 'correction', 'announcement', 'video')
MAX_VIDEO_BYTES = 95_000_000      # Bluesky accepts 100 MB; keep a margin
VIDEO_PLATFORMS = ('bluesky', 'x', 'youtube', 'nostr')   # where a [video] post goes; email never carries it
# Nostr has no upload of its own, so its note carries the text and a link to the YouTube upload (founder, Dec 22, 2026:
# video versions go to Nostr, X and Bluesky too). The publisher sends the Nostr note only once YouTube has the video.
MAX_IMAGE_BYTES = 950_000          # Bluesky's documented limit is 1,000,000 bytes; keep a margin
MAX_IMAGES = 4
ANNOUNCEMENT_RULE_FROM = dt.datetime(2026, 12, 11, tzinfo=dt.timezone.utc)   # earlier announcements were already sent
MAX_ANNOUNCEMENT_PARTS = 3          # founder standard, Dec 10, 2026: a publication's announcement is at most three posts
# Labels describe presentation only (PLAYBOOK.md section 13): they feed the metrics report, never topic choice.
LABEL_KEYS = {'format', 'hook', 'visual', 'link_position', 'experiment', 'arm', 'slot', 'angle', 'reshare_of', 'approach'}  # approach: free text (a short name for a storytelling or presentation idea a writer is trying; LEARNINGS.md)
# Slots (founder decisions, December 10 and 11, 2026): one slot post a day. A post labelled slot = "launch" (a
# publication's first post), "follow-up" (a later angle on a published study) or "update" (an older study brought back
# because something real changed) takes that day. Follow-ups and updates use only days left free, so they never crowd
# out a new publication (PLAYBOOK.md section 10).
SLOTS = ('launch', 'follow-up', 'update')
MAX_SLOT_DAYS_PER_WEEK = 4          # publications (launches) a week; follow-ups and updates never count against it
# Fixed release days (founder decision, December 11, 2026, from Buffer and Sprout Social 2026 timing data): four a
# week, spread out so there is working time between them: Monday, Tuesday, Thursday and Saturday (X's strongest
# weekdays plus Bluesky's strongest day). Studies and methods notes all count as releases. The launch
# thread goes out at 9 to 10 AM New York (14:00 to 15:00 UTC in winter; the check allows 13:00 to 16:00 UTC for summer). Smaller posts (follow-ups, bank posts, updates) fill the other
# days, one a day, and never take a day reserved for a release. Approved studies wait in distribution/releases.toml.
RELEASE_WEEKDAYS = (0, 1, 3, 5)     # until Jan 3 2027
# Founder, Jan 1 2027: three releases a week in total from the week of Mon Jan 4 2027 (reviewed early April 2027);
# Mon, Thu, Sat is the most even spread of the existing days (gaps 3, 2, 2). Earlier dates keep the four-day rule.
RELEASE_WEEKDAYS_3 = (0, 3, 5)
THREE_A_WEEK_FROM = dt.date(2027, 1, 4)
MAX_SLOT_DAYS_PER_WEEK_3 = 3


def release_weekdays(d): return RELEASE_WEEKDAYS_3 if d >= THREE_A_WEEK_FROM else RELEASE_WEEKDAYS


def max_days_per_week(d): return MAX_SLOT_DAYS_PER_WEEK_3 if d >= THREE_A_WEEK_FROM else MAX_SLOT_DAYS_PER_WEEK


def release_day_names(d): return 'Monday, Thursday and Saturday' if d >= THREE_A_WEEK_FROM else 'Monday, Tuesday, Thursday and Saturday'
RELEASE_DAY_NAMES = "Monday, Tuesday, Thursday and Saturday"   # before Jan 4 2027; see release_day_names()
RELEASE_WINDOW_UTC = (13, 16)
# Launches the founder moved outside the usual rules by name (post id -> reason). Exempt from the release window and the
# one-slot-post-a-day rule only; everything else still applies.
FOUNDER_EXCEPTIONS = {
    '2026-12-19-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-thread-plain':
        'founder, Dec 18 2026 20:02Z: rewritten queue starts Dec 18 at 4 PM New York, then one post every day, release days included',
    '2026-12-13-small-bitcoin-coins-are-spent-more-often-bank-moving-less':
        'founder, Dec 18 2026 20:02Z: rewritten queue starts Dec 18 at 4 PM New York, then one post every day, release days included',
    '2026-12-20-does-anyone-price-in-bitcoin-thread-plain':
        'founder, Dec 18 2026 20:02Z: rewritten queue starts Dec 18 at 4 PM New York, then one post every day, release days included',
    '2026-12-13-small-bitcoin-coins-are-spent-more-often-bank-older-coins':
        'founder, Dec 18 2026 20:02Z: rewritten queue starts Dec 18 at 4 PM New York, then one post every day, release days included',
    '2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-bank-supply-drifts':
        'founder, Dec 18 2026 20:02Z: rewritten queue starts Dec 18 at 4 PM New York, then one post every day, release days included',
    '2026-12-12-bitcoins-big-coins-move-its-small-coins-sit-thread':
        'founder, Dec 12 2026 20:33Z: release #9 today at 4 PM New York, posts aligned with the page going live',
    '2026-12-10-does-anyone-price-in-bitcoin-bank-money-vs-unit':
        'sent at 14:50Z on Dec 12, before the founder moved #9 to that day',
    '2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-discovery':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-10-does-anyone-price-in-bitcoin-discovery':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-discovery':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-bank-shared-gain':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-10-does-anyone-price-in-bitcoin-bank-calm-day-test':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-14-big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-bank-construction':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-bank-day-by-day':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-bank-cheap-end':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-10-does-anyone-price-in-bitcoin-bank-size-paradox':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
    '2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-bank-time-warp':
        'founder, Dec 17 2026 17:18Z: "get all out": held posts rewritten and sent as a second post on a day at 20:50Z',
}
# One-off release days the founder ordered outside the fixed weekdays (by date, with his words). Never add one without him.
FOUNDER_RELEASE_DAYS = {
    dt.date(2026, 12, 13): 'founder, Dec 13 2026 13:37Z and 13:46Z: "i want to publish it today if we have another one for monday" / "#16 you can probably still post for 9am" (#16; #9 moved to Monday)',
}
RELEASE_RULE_FROM = dt.date(2026, 12, 12)   # launches before this date were scheduled under the old rule
RELEASES = os.path.join(ROOT, 'distribution', 'releases.toml')
SOCIAL = ('bluesky', 'mastodon', 'nostr', 'x')
# The five editorial formats (PLAYBOOK.md section 7a): the fixed angles a study's posts are drawn from.
ANGLES = ('finding', 'discovery', 'surprise', 'method', 'limits', 'next-question', 'update', 'secondary', 'change',
          'implication', 'cross-study', 'myth')
MAX_PARTS = 8                      # the playbook asks for 6 or fewer; more is an error
URL_RE = re.compile(r'https?://[^\s<>"\')\]]+[^\s<>"\')\].,;:!?]')

# Wording a post in the institution's name must never use (PLAYBOOK.md, "What a post may not claim").
FORBIDDEN = [
    (r'\bpeer[- ]review', 'AI or internal review is never called peer review'),
    (r'\bfirst[- ]ever\b|\bthe first (?:to|organi[sz]ation|study|institution)\b', 'never claim to be first'),
    (r'\bonly (?:organi[sz]ation|institution|research)', 'never claim to be the only one'),
    (r'(?<!\bno )\bprice (?:target|prediction|forecast)', 'no price predictions'),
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
    # Voice guide (distribution/VOICE.md, founder decision, December 10, 2026): advisory, never blocking.
    (r'\bgame[- ]?changer\b|\brevolutionary\b|\bgroundbreaking\b|\byou won\'t believe\b', 'not our voice (VOICE.md)'),
    (r"\bwe(?:'re| are) (?:so )?(?:excited|thrilled|proud)\b", 'lead with the finding, not with ourselves (VOICE.md)'),
    (r'\bthoughts\s*\?|\blike and share\b', 'no engagement bait (VOICE.md)'),
    (r'(?<![!=])!(?![=\[(])', 'no exclamation marks (VOICE.md)'),
    (r'\bdebunk(?:s|ed|ing)?\b', 'we describe what the evidence shows; we do not debunk (VOICE.md)'),
]
try:   # the evidence-boundary list (distribution/EVIDENCE-WORDS.md, founder, December 18, 2026), shared with build.py --check
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from evidence_words import RULES as _EVIDENCE_RULES
    CAUTION += [(p, f'evidence boundary (EVIDENCE-WORDS.md): say {w}') for p, w in _EVIDENCE_RULES]
except ImportError:
    pass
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
    # x_reply_to: tweet id of an already sent X post; the post's first X part is sent as a reply to it (a link follow-up
    # under a launch thread that went out without the article link, founder Dec 28, 2026).
    unknown = set(d) - {'id', 'kind', 'scheduled', 'platforms', 'source', 'expires_after_hours', 'parts', 'variants',
                        'allow_hex', 'claims', 'labels', 'article', 'video', 'pin', 'x_reply_to'}
    if unknown:
        E.append(f'unknown fields: {", ".join(sorted(unknown))}')
    labels = d.get('labels', {})
    if not isinstance(labels, dict) or set(labels) - LABEL_KEYS or not all(isinstance(v, str) for v in labels.values()):
        E.append(f'labels must be a table of text values with keys from {", ".join(sorted(LABEL_KEYS))}')
    elif labels.get('slot') and labels['slot'] not in SLOTS:
        E.append(f'labels.slot must be one of {", ".join(SLOTS)}')
    elif labels.get('angle') and labels['angle'] not in ANGLES:
        E.append(f'labels.angle must be one of {", ".join(ANGLES)}')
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
        if post.kind != 'correction':
            E.append('email is only for correction posts: subscribers get every study and methods note in the '
                     'weekly digest (tools/distribute/digest.py), which replaced per-publication emails (founder decision, '
                     'December 10, 2026)')
    vid = d.get('video')
    if vid is not None or post.kind == 'video' or 'youtube' in (post.platforms or []):
        E += check_video(post, vid)

    E2, W2 = check_review(post)
    E += E2
    W += W2
    W += check_mirrors(post)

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
            for img in imgs:
                _check_image(post, img, platform, where, E)
    if post.labels.get('slot') == 'launch' and isinstance(post.scheduled, dt.datetime) and post.scheduled >= ANNOUNCEMENT_RULE_FROM:
        for platform in post.platforms or []:
            if platform in SOCIAL and len(post.parts(platform)) > MAX_ANNOUNCEMENT_PARTS:
                E.append(f'{platform}: the announcement has {len(post.parts(platform))} posts; at most {MAX_ANNOUNCEMENT_PARTS} '
                         '(founder standard, December 10, 2026)')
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


VIDEO_KEYS = {'file', 'title', 'alt', 'release', 'sha256', 'synthetic', 'mirror', 'youtube_from'}


def release_episode(release):
    """The media/<id>/episode.json record whose current release this is, or None."""
    d = os.path.join(ROOT, 'media')
    for ep_id in (os.listdir(d) if os.path.isdir(d) else []):
        f = os.path.join(d, ep_id, 'episode.json')
        if os.path.isfile(f):
            ep = json.load(open(f, encoding='utf-8'))
            if ep.get('release') == release:
                return ep
    return None


def release_asset(release, name):
    """The entry of one file kept in a GitHub release (tools/media/make_media.py), or None."""
    return ((release_episode(release) or {}).get('assets') or {}).get(name)


def can_still_send(post, now=None):
    """False once a video's slot is more than 7 days past: it was sent or has expired (publish.py), so its text is only a record."""
    now = now or dt.datetime.now(dt.timezone.utc)
    return not isinstance(post.scheduled, dt.datetime) or now - post.scheduled <= dt.timedelta(days=7)


def _seconds(clock):
    n = 0
    for x in clock.split(':'):
        n = n * 60 + int(x)
    return n


def stale_video_text(post, vid):
    """A narrated video that was made again has a new length and new chapter times; the post must state the new ones (outside
    audit R3-03, Dec 29, 2026: a re-made video kept "1:54 long" for a 2:54 video). One second of rounding is allowed."""
    ep = release_episode(vid['release']) or {}
    v = ep.get('video') or {}
    said, real = re.match(r'Narrated video, ([\d:]+) long\.', vid.get('alt') or ''), v.get('duration_s', ep.get('duration_s'))
    E = []
    if said and real and abs(_seconds(said[1]) - real) > 1.5:
        E.append(f'video.alt says {said[1]} long, but the video is {int(real) // 60}:{int(real) % 60:02d} (it was made again): run package.py, or fix the text')
    if 'youtube' in (post.platforms or []):
        text = '\n'.join(p.get('text', '') for p in post.parts('youtube'))
        have = [ln.split(' ', 1) for ln in text.partition('\nChapters\n')[2].splitlines() if re.match(r'[\d:]+ ', ln)]
        want = v.get('chapters', ep.get('chapters', []))
        if len(want) < 3 or '\nChapters\n' not in text:      # package.py lists three chapters or more; a post may leave them out
            want = []
        if [t for _, t in have] != [t for _, t in want] or any(abs(_seconds(a) - b) > 1.5 for (a, _), (b, _) in zip(have, want)):
            E.append('the chapters in the description are not those of the current video (it was made again): run package.py, or fix the text')
    return E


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
    # youtube_from: the id of the post that uploads the same video to YouTube, when this post carries only its social copy
    yf = vid.get('youtube_from')
    if yf is not None and not os.path.isfile(os.path.join(QUEUE, str(yf), 'post.toml')):
        E.append(f'video.youtube_from names no queued post: {yf}')
    if 'nostr' in (post.platforms or []) and 'youtube' not in post.platforms and not yf:
        E.append('a video post on nostr links the YouTube upload: add "youtube" to platforms, set video.youtube_from, or remove "nostr"')
    f = vid.get('file', '')
    if vid.get('release'):
        # A long narrated video (tools/media/make_media.py) lives in a GitHub release, not in the queue; publish.py fetches
        # it and checks its sha256 before sending. Too long for Bluesky and X, so YouTube only, flagged as synthetic.
        a = release_asset(vid['release'], f)
        if not a:
            E.append(f'video {f} is not listed in any media/<id>/episode.json with release {vid["release"]}')
        elif a.get('sha256') != vid.get('sha256'):
            E.append(f'video.sha256 does not match media episode.json for {vid["release"]}/{f}')
        if can_still_send(post) and majors_block(post):      # from Dec 30 on; earlier ones are out
            E += stale_video_text(post, vid)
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


# ---- weekly slots -------------------------------------------------------------------------------------------------

def slot_posts(posts):
    """Posts that take a publication day: a slot label and at least one social platform."""
    return [p for p in posts if isinstance(p.scheduled, dt.datetime) and p.labels.get('slot') in SLOTS
            and any(x in SOCIAL for x in p.platforms)]


def week_of(day):
    y, w, _ = day.isocalendar()
    return (y, w)


def slot_days(posts, exclude=()):
    """{(iso year, week): {date: [post ids]}} for slot posts, leaving out the ids in exclude."""
    out = {}
    for p in slot_posts(posts):
        if p.id in exclude:
            continue
        d = p.scheduled.date()
        out.setdefault(week_of(d), {}).setdefault(d, []).append(p.id)
    return out


def load_releases(path=None):
    """Approved publications and their release days: distribution/releases.toml, [[release]] slug, title, date, status
    ("scheduled" until the page is live, then "released")."""
    path = path or RELEASES
    if not os.path.isfile(path):
        return []
    with open(path, 'rb') as f:
        rel = tomllib.load(f).get('release', [])
    # A study that is live (studies.json published) is released whatever the file says, so a missed
    # `release_slot.py done` can never leave a stale "scheduled" entry that fails unrelated checks.
    # `release_slot.py sync` writes the same fact back into the file.
    live = published_slugs()
    for r in rel:
        if r.get('slug') in live and r.get('status', 'scheduled') == 'scheduled':
            r['status'] = 'released'
    return rel


def reserved_days(releases=None, exclude_slugs=()):
    """Release days held for approved publications that are not live yet."""
    out = set()
    for r in (load_releases() if releases is None else releases):
        if r.get('status', 'scheduled') == 'scheduled' and r.get('slug') not in exclude_slugs:
            d = r.get('date')
            out.add(d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d)))
    return out


def launch_days(posts):
    return {p.scheduled.date() for p in slot_posts(posts) if p.labels.get('slot') == 'launch'}


def next_release_day(posts, after, releases=None, exclude_slugs=()):
    """The first release weekday on or after `after` with no launch and no reservation."""
    taken = launch_days(posts) | reserved_days(releases, exclude_slugs)
    d = after
    for _ in range(400):
        if d.weekday() in release_weekdays(d) and d not in taken:
            return d
        d += dt.timedelta(days=1)
    raise RuntimeError('no release day within 400 days')


def check_releases(releases=None, posts=None, today=None):
    """releases.toml: each scheduled release on a fixed release weekday, one per day, not in the past."""
    E, seen = [], {}
    today = today or dt.date.today()
    for r in (load_releases() if releases is None else releases):
        slug, d = r.get('slug'), r.get('date')
        if not slug or not d:
            E.append(f'releases.toml: every release needs slug and date ({r})')
            continue
        d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
        if r.get('status', 'scheduled') not in ('scheduled', 'released'):
            E.append(f'releases.toml: {slug}: status must be scheduled or released')
        if r.get('status', 'scheduled') != 'scheduled':
            continue
        if d.weekday() not in release_weekdays(d) and d not in FOUNDER_RELEASE_DAYS:
            E.append(f'releases.toml: {slug} on {d} ({d:%A}): releases go out on {release_day_names(d)} only')
        if d < today:
            E.append(f'releases.toml: {slug} was due {d} and is still "scheduled": publish it or move it '
                     '(tools/distribute/release_slot.py assign)')
        if d in seen:
            E.append(f'releases.toml: {slug} and {seen[d]} share {d}; one release a day')
        seen[d] = slug
    return E


def check_slots(posts, releases=None):
    """Queue-wide rules: one slot post a day; launches only on release weekdays inside the release window, at most
    MAX_SLOT_DAYS_PER_WEEK a week; follow-ups and updates never on a day reserved for a release."""
    E = []
    reserved = reserved_days(releases)
    for wk, days in sorted(slot_days(posts).items()):
        for d, ids in sorted(days.items()):
            if len(ids) > MAX_SLOT_POSTS_PER_DAY:
                E.append(f'{d}: {len(ids)} slot posts on one day ({", ".join(ids)}); at most {MAX_SLOT_POSTS_PER_DAY} a day')
    weeks = {}
    for p in slot_posts(posts):
        d, slot = p.scheduled.date(), p.labels.get('slot')
        if slot == 'launch':
            weeks.setdefault(week_of(d), set()).add(d)
            if d >= RELEASE_RULE_FROM:
                if d.weekday() not in release_weekdays(d) and d not in FOUNDER_RELEASE_DAYS:
                    E.append(f'{p.id}: launch on {d} ({d:%A}); publications launch on {release_day_names(d)} only')
                if not RELEASE_WINDOW_UTC[0] <= p.scheduled.hour < RELEASE_WINDOW_UTC[1] and p.id not in FOUNDER_EXCEPTIONS:
                    E.append(f'{p.id}: launch at {p.scheduled:%H:%M} UTC; the release window is '
                             f'{RELEASE_WINDOW_UTC[0]:02}:00 to {RELEASE_WINDOW_UTC[1]:02}:00 UTC')
        elif d in reserved and p.id not in FOUNDER_EXCEPTIONS and p.scheduled.astimezone(NY).time() < DAILY_POST_TIMES[1]:
            E.append(f'{p.id}: {slot} in the morning slot on {d}, a day reserved for a release (releases.toml); use the midday or 4 PM slot')
    for wk, days in sorted(weeks.items()):
        cap = max_days_per_week(min(days))
        if len(days) > cap:
            E.append(f'week {wk[0]}-W{wk[1]:02}: {len(days)} publication days ({", ".join(str(d) for d in sorted(days))}); '
                     f'at most {cap}')
    return E


def slot_cap(day, reserved):
    """Posts a day can hold: all three slots, two on a release day (the morning slot is the launch)."""
    return MAX_SLOT_POSTS_PER_DAY - (1 if day in reserved else 0)


def free_day(posts, after, occupied_extra=(), exclude=(), releases=None):
    """The first date on or after `after` with a free slot (three a day; two on a reserved release day): where smaller
    posts go. occupied_extra lists days already promised in the same run (a day listed twice has two promised posts)."""
    import collections
    reserved = reserved_days(releases)
    count = collections.Counter(d for w in slot_days(posts, exclude).values() for d, ids in w.items() for _ in ids)
    count.update(occupied_extra)
    d = after
    for _ in range(400):
        if count[d] < slot_cap(d, reserved):
            return d
        d += dt.timedelta(days=1)
    raise RuntimeError('no free day within 400 days')


def slot_time(posts, day, promised=(), exclude=(), releases=None):
    """New York time of the first free slot on `day`: morning, midday, then 4 PM. A slot is taken by a post within
    MIN_SLOT_GAP_HOURS of it, by a promised post (promised lists days; the earliest slots are used first) or, on a release day,
    by the launch (morning)."""
    reserved = reserved_days(releases)
    taken = []
    for p in slot_posts(posts):
        if p.id not in exclude and p.scheduled.date() == day:
            taken.append(p.scheduled.astimezone(NY).time())
    free = []
    for t in DAILY_POST_TIMES:
        if day in reserved and t == DAILY_POST_TIMES[0]:
            continue
        if not any(abs((dt.datetime.combine(day, t) - dt.datetime.combine(day, u)).total_seconds()) < MIN_SLOT_GAP_HOURS * 3600
                   for u in taken):
            free.append(t)
    k = list(promised).count(day)
    return free[k] if k < len(free) else (free or [DAILY_POST_TIMES[-1]])[-1]


# Just-in-time outside review (founder, Dec 17, 2026, to cut cost): a post is reviewed in the nightly run once it is
# within REVIEW_WINDOW_DAYS of its slot, not when it is written, so reserve posts that are rewritten or deleted before
# they go out are never paid for. A post may merge unreviewed; it is never SENT unreviewed (publish.py). Reviews of posts
# already on main are committed by the nightly run to distribution/reviews/<post id>/, outside the post's folder, so the
# post's own last commit (the approval check in publish.py) is untouched.
REVIEW_WINDOW_DAYS = 8
REVIEWS = os.path.join(ROOT, 'distribution', 'reviews')
REVIEWED_KINDS = ('study', 'note', 'correction', 'video')


def needs_review(post):
    return post.kind in REVIEWED_KINDS and (post.source or '').startswith(SITE)


def in_review_window(post, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    return not isinstance(post.scheduled, dt.datetime) or post.scheduled - now <= dt.timedelta(days=REVIEW_WINDOW_DAYS)


def review_files(post):
    return [f for f in (os.path.join(post.dir, 'review.json'), os.path.join(REVIEWS, post.id, 'review.json')) if os.path.isfile(f)]


def current_review(post):
    """(path, record) of the review of the post's exact current text, from its folder or distribution/reviews; or (None, None).
    When both places hold one, the one the review job wrote wins (review_stamp.py), so a new review replaces one that does not count."""
    import hashlib, review_stamp
    found = []
    sha = hashlib.sha256(open(post.path, 'rb').read()).hexdigest()
    for f in review_files(post):
        rec = json.load(open(f, encoding='utf-8'))
        if rec.get('post_sha256') == sha:
            if review_stamp.genuine(rec):
                return f, rec
            found.append((f, rec))
    return found[0] if found else (None, None)


# Founder, Dec 19, 2026 (release-process audit item 2): at most three outside-review rounds per post, as for translations.
# A round is a review of a new version made after the previous version had an open finding that blocks. After the third,
# the post is not reviewed again: the writer holds it (distribution/held/ with the reason) or asks the coordinator,
# instead of looping against its send time. #6's thread took seven rounds on Dec 19, 2026.
MAX_REVIEW_ROUNDS = 3


# Founder, Dec 29, 2026: a valid major finding is fixed before a post or video goes out. So from this date's slots on, every major
# has one of two endings: the text is fixed, or the finding is answered under "responses" with the reason it needs no change
# (for example: the text is true, its plain reading is right and it passed the newcomer read). Earlier posts went out under the old rule.
MAJORS_BLOCK_FROM = dt.datetime(2026, 12, 30, tzinfo=dt.timezone.utc)


def majors_block(post):
    return not isinstance(post.scheduled, dt.datetime) or post.scheduled >= MAJORS_BLOCK_FROM


def open_blocking(rec, post):
    """Findings that stop the post: not answered, and critical (or major, where majors block)."""
    answered = (rec or {}).get('responses', {})
    levels = ('critical', 'major') if majors_block(post) else ('critical',)
    return [x for x in (rec or {}).get('findings', []) if x.get('severity') in levels and x.get('id') not in answered]


def latest_review(post):
    """The newest review record of any version of the post, or None."""
    recs = []
    for f in review_files(post):
        try:
            recs.append(json.load(open(f, encoding='utf-8')))
        except ValueError:
            continue
    # the newest record: reviewed_at (a full time, since Dec 19, 2026) or its date; on a tie, the distribution/reviews copy
    return max(enumerate(recs), key=lambda ir: (ir[1].get('reviewed_at') or ir[1].get('date', ''), ir[0]), default=(0, None))[1]


def review_round(post):
    """The round the post's current text would be reviewed in (1 for a first review or after a clean one)."""
    import hashlib
    prev = latest_review(post)
    if prev is None:
        return 1
    if prev.get('post_sha256') == hashlib.sha256(open(post.path, 'rb').read()).hexdigest():
        return prev.get('round', 1)
    return prev.get('round', 1) + 1 if open_blocking(prev, post) else 1


def check_review(post):
    """The outside review (tools/distribute/review_posts.py). Founder decision, December 10, 2026: only a critical finding
    on the post's current text blocks it, until the post is fixed or the finding is answered under "responses" in
    review.json. Critical includes a missing qualification that changes a finding's scope or population. Since December 29,
    2026 an open major blocks too (MAJORS_BLOCK_FROM): fixed, or answered with a reason. Minor findings are warnings."""
    if not needs_review(post):
        return [], []
    f, rec = current_review(post)
    if rec is None:
        when = ('the nightly review covers it once it is within %d days of its slot' % REVIEW_WINDOW_DAYS
                if not in_review_window(post) else 'the nightly review workflow reviews it')
        if review_files(post):
            if review_round(post) > MAX_REVIEW_ROUNDS:
                return [f'REVIEW ROUND CAP: {MAX_REVIEW_ROUNDS} outside-review rounds ended with a finding still open, '
                            'so this version is not reviewed again and is never sent; hold the post (distribution/held/, '
                            'with the reason) or ask the coordinator (founder, Dec 19, 2026)'], []
            return [], [f'the outside review is of an earlier version of this post; {when}']
        return [], [f'no outside review yet ({when}; it is never sent unreviewed)']
    answered = rec.get('responses', {})
    open_ = open_blocking(rec, post)
    return ([f'outside review {x["id"]} ({x["severity"]}, rule {x.get("rule")}): {x.get("problem", "")[:160]}' for x in open_],
            [f'outside review {x["id"]} ({x["severity"]}): {x.get("problem", "")[:120]}' for x in rec.get('findings', [])
             if x.get('severity') in ('major', 'minor') and x['id'] not in answered and x not in open_])


# ---- mirrored platforms (TikTok, Instagram, Threads, Facebook via Buffer) -------------------------------------------
# Founder decision, December 12, 2026: these four get the same approved content as the platforms a post names, without
# any post.toml listing them, so every post already in the queue and every future package reaches them once each account
# is connected. Sent through Buffer (platforms.py), each behind its own switch. Nothing is written for them by hand.
#   tiktok     vertical videos only: the captioned chart video and the narrated Shorts
#   instagram  the same videos as Reels, and posts that carry chart images (one image, or a carousel of up to 4)
#   threads    social posts as a thread (Bluesky's text, which fits Threads' 500 characters), images included
#   facebook   social posts as one Page post (parts joined, images included), and the vertical videos
# The long narrated 16:9 video stays YouTube only. Test posts, email-only posts and articles are never mirrored.
MIRRORS = ('tiktok', 'instagram', 'threads', 'facebook')
MIRROR_LIMITS = {'tiktok': 2200, 'instagram': 2200, 'threads': 500, 'facebook': 10000}
# Hashtags (founder, Dec 15, 2026, replacing Dec 14's "no hashtags"): one #Bitcoin at the end of the first post on every
# platform except X (and email), for discovery. Added at send time (with_hashtag), only where it still fits.
HASHTAG = '#Bitcoin'
NO_HASHTAG = ('x', 'email')
# Links (founder, Dec 15, 2026: links must be clickable everywhere they can be). Instagram and TikTok captions can't
# hold a clickable link: there the study's address becomes its short link (theeconomicnode.com/s/<code>), and on
# Instagram "(link in bio)", since the profile links the site. TikTok shows a bio link only at 1,000 followers.
SHORT_LINK_PLATFORMS = ('instagram', 'tiktok')


def with_hashtag(text, platform, limit=None):
    if platform in NO_HASHTAG or HASHTAG.lower() in text.lower():
        return text
    new = text.rstrip() + '\n\n' + HASHTAG
    lim = limit or LIMITS.get(platform) or MIRROR_LIMITS.get(platform)
    return new if not lim or text_length(platform, new) <= lim else text


def short_links(text, platform):
    """Study URLs as short links where captions can't link (Instagram, TikTok); other URLs stay as they are."""
    if platform not in SHORT_LINK_PLATFORMS:
        return text

    def sub(m):
        mm = re.match(re.escape(SITE) + r'/research/([^/?#]+)/?(?:[?#]\S*)?$', m.group(0))
        if not mm:
            return m.group(0)
        import sys as _sys
        _sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import shortlink  # letters only, never an internal study number (founder, Dec 16, 2026)
        code = shortlink.code(mm.group(1))
        if not code:
            return m.group(0)
        short = SITE.split('://', 1)[1] + '/' + code   # no "/s/" since Dec 28, 2026; both still redirect
        return short + (' (link in bio)' if platform == 'instagram' else '')
    return URL_RE.sub(sub, text)
AI_VOICE_NOTE = 'Narrated by an AI-generated voice from the published text.'


def _vertical_video(post):
    vid = post.data.get('video')
    return isinstance(vid, dict) and not vid.get('release') and vid.get('file', '').endswith('.mp4')


def _base_parts(post):
    """The text the mirrors start from: Bluesky's version when the post goes there, else the default parts, else
    (YouTube-only videos such as the Shorts) the YouTube description."""
    for p in ('bluesky', 'mastodon', 'nostr', 'x', 'youtube'):
        if p in post.platforms:
            return post.parts(p)
    return post.data.get('parts', [])


def mirror_platforms(post):
    """The mirrored platforms this post goes to, on top of its own platforms."""
    if post.kind == 'test' or not set(post.platforms or []) - {'email'}:
        return []
    if post.data.get('video'):
        if not _vertical_video(post) or post.data['video'].get('mirror') is False:   # mirror = false: YouTube only
            return []
        # The Shorts (YouTube only) carry a long description: Threads takes only the captioned video, whose text fits.
        return ['tiktok', 'instagram'] + (['threads'] if set(post.platforms) & set(SOCIAL) else [])
    if not set(post.platforms) & set(SOCIAL):
        return []
    has_images = any(part.get('images') for part in _base_parts(post))
    # Facebook is permanently gone (founder, December 2026): it is never a target, so a sent post is not left pending for it.
    return ['threads'] + (['instagram'] if has_images else [])


def mirror_parts(post, platform):
    """Parts for a mirrored platform. Threads keeps the thread; the others get one post whose text is the parts joined,
    with every image (at most 4). One #Bitcoin; study links short on Instagram/TikTok; a synthetic voice is always disclosed."""
    base = [dict(p) for p in _base_parts(post)]
    vid = post.data.get('video') or {}
    if platform == 'threads':
        if base:
            base[0]['text'] = with_hashtag(base[0].get('text', ''), platform)
        return base
    text = '\n\n'.join(p.get('text', '').strip() for p in base if p.get('text', '').strip())
    text = short_links(text, platform)
    if vid.get('synthetic') and 'AI-generated voice' not in text:
        text += '\n\n' + AI_VOICE_NOTE
    text = with_hashtag(text, platform)
    imgs = [img for p in base for img in p.get('images', [])][:MAX_IMAGES]
    return [{'text': text, **({'images': imgs} if imgs and not vid else {})}]


def check_mirrors(post):
    """Warnings only: a mirrored copy that doesn't fit is skipped by the publisher, never sent cut."""
    W = []
    for p in mirror_platforms(post):
        for i, part in enumerate(mirror_parts(post, p), 1):
            if len(part.get('text', '')) > MIRROR_LIMITS[p]:
                W.append(f'{p} part {i}: {len(part["text"])} characters; over {MIRROR_LIMITS[p]}, so it will not be mirrored there')
    return W


def mirror_fits(post, platform):
    return all(len(part.get('text', '')) <= MIRROR_LIMITS[platform] for part in mirror_parts(post, platform))
