#!/usr/bin/env python3
"""
follows.py: follows a few accounts a day that cite, discuss or work on what The Economic Node publishes.

  python3 tools/distribute/follows.py --store <private>/follows             one run (the hourly workflow)
  python3 tools/distribute/follows.py --store <private>/follows --dry-run   find candidates, follow nobody

Founder decision, December 10, 2026 (distribution/PLAYBOOK.md section 12d). The rules this file enforces:
  * At most 20 follows a day per platform (HARD_CAP; follows.toml can only lower it), spread at random moments across
    the hourly runs between about 6 AM and 10 PM New York.
  * Who: an account that cited or discussed our own work (a mention, reply or quote of our account, or a post linking
    theeconomicnode.com), or one whose recent post is on a topic we publish AND whose profile says it does research,
    economics, data or journalism. Found by topic searches and by second-degree discovery: the follows and followers
    of relevant accounts (accounts we followed, and the seed list <store>/seeds.txt of research publications), each
    still needing its own recent on-topic post as evidence. Spam and follow-farm accounts are screened out. Never a
    bought follow list, never anyone targeted for private reasons.
  * Every eligible account found is kept in <store>/discovered.jsonl (the audience record), with its categories and
    any X handle on its profile; the daily X follow queue (xqueue.py) draws on it.
  * Follow only. No likes, replies, reposts or messages. Never follow-then-unfollow, and never re-follow an account
    the tool followed before. The single exception is the founder's veto: a vetoed account the tool followed is
    unfollowed once, because he asked.
  * Every follow is written to <store>/log.jsonl and <store>/FOLLOWS.md with the post that justified it, the moment it
    happens. <store>/veto.txt is read on every run. The store is in the private research repository: these records
    name individual accounts, so they never go in this public repository or in the public Action log, which shows
    counts only.
  * Off switch: follows.toml `enabled = false`, or the variable FOLLOWS_ENABLED=false, or DISTRIBUTION_ENABLED not true.
  * A rate-limit answer pauses that platform for 48 hours; any other warning (refused sign-in, account restricted,
    a relay that blocks us) pauses it until <store>/pause/<platform>.json is deleted. Either way the run fails, so
    GitHub emails the owner and the next agent on distribution looks.
  * X: not available. X removed following from every self-serve API plan on April 20, 2026 (only Enterprise
    contracts keep it). The tool does not work around that.
"""
import argparse, asyncio, datetime as dt, hashlib, json, math, os, random, re, sys, time, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q

HARD_CAP = 20
CONFIG = os.path.join(q.ROOT, 'distribution', 'follows.toml')
PLATFORMS = ('bluesky', 'nostr', 'x')
X_UNAVAILABLE = ('X removed following from all self-serve API plans on April 20, 2026 (Enterprise only); '
                 'the tool does not work around it')
RATE_PAUSE = dt.timedelta(hours=48)
OUR_DOMAIN = 'theeconomicnode.com'
TIMEOUT = 30


def log(msg):
    print(msg, flush=True)


def utcnow():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.astimezone(dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')


def parse_time(s):
    try:
        return dt.datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(dt.timezone.utc)
    except Exception:
        return None


class RateLimited(Exception):
    """The platform said slow down: pause it for RATE_PAUSE."""


class PlatformWarning(Exception):
    """Anything else that looks like the platform objecting: pause it until a person clears it."""


class Skip(Exception):
    """Not safe or not possible to act on this platform in this run (nothing went wrong on the platform's side)."""


# ---- configuration ------------------------------------------------------------------------------------------------

def load_config(path=CONFIG):
    with open(path, 'rb') as f:
        cfg = tomllib.load(f)
    cfg['daily_cap'] = max(0, min(int(cfg.get('daily_cap', HARD_CAP)), HARD_CAP))
    cfg['per_run_max'] = max(0, min(int(cfg.get('per_run_max', 3)), cfg['daily_cap']))
    for k in ('professional', 'spam', 'topic_terms', 'economic_terms'):
        cfg.setdefault('keywords', {}).setdefault(k, [])
    return cfg


def switched_on(cfg, env=os.environ):
    if env.get('DISTRIBUTION_ENABLED', '').strip().lower() != 'true':
        return False, 'DISTRIBUTION_ENABLED is not true'
    if env.get('FOLLOWS_ENABLED', '').strip().lower() == 'false':
        return False, 'FOLLOWS_ENABLED is false'
    if not cfg.get('enabled'):
        return False, 'follows.toml has enabled = false'
    return True, ''


def active_queries(cfg, published):
    out = []
    for t in cfg.get('topics', []):
        if t.get('study') == '*' or t.get('study') in published:
            out += [(qq, t.get('study')) for qq in t.get('queries', [])]
    return out


# ---- store (private research repository, follows/) ----------------------------------------------------------------

class Store:
    def __init__(self, root):
        self.root = root
        os.makedirs(os.path.join(root, 'pause'), exist_ok=True)
        self.entries = []
        p = os.path.join(root, 'log.jsonl')
        if os.path.isfile(p):
            with open(p) as f:
                self.entries = [json.loads(line) for line in f if line.strip()]

    def append(self, entry):
        self.entries.append(entry)
        with open(os.path.join(self.root, 'log.jsonl'), 'a') as f:
            f.write(json.dumps(entry, ensure_ascii=False, sort_keys=True) + '\n')
        self.write_report()

    def ever_followed(self, platform):
        return {e['account']['id'] for e in self.entries if e['platform'] == platform and e['action'] == 'follow'}

    def followed_on(self, platform, day):
        return sum(1 for e in self.entries if e['platform'] == platform and e['action'] == 'follow'
                   and e['time'][:10] == day.isoformat())

    def vetoed_follows(self, platform, veto):
        """Follows the tool made that the founder has since vetoed and that were not yet undone."""
        undone = {e['account']['id'] for e in self.entries if e['platform'] == platform and e['action'] == 'unfollow-veto'}
        return [e for e in self.entries if e['platform'] == platform and e['action'] == 'follow'
                and e['account']['id'] not in undone and is_vetoed(veto, platform, e['account'])]

    # audience record: every eligible account found, first sighting only
    def discovered_ids(self):
        if not hasattr(self, '_disc'):
            self._disc = set()
            p = os.path.join(self.root, 'discovered.jsonl')
            if os.path.isfile(p):
                with open(p) as f:
                    self._disc = {(r['platform'], r['id']) for r in map(json.loads, filter(str.strip, f))}
        return self._disc

    def record_discovered(self, c, now, run_id=''):
        key = (c['platform'], c['id'])
        if key in self.discovered_ids():
            return False
        rec = {'date': iso(now), 'platform': c['platform'], 'id': c['id'], 'handle': c.get('handle', ''),
               'name': c.get('name', ''), 'url': c['url'], 'categories': categories(c.get('bio', '')),
               'signal': c['signal'], 'source': c.get('source') or c.get('query') or c['signal'],
               'evidence': c['post_url'], 'excerpt': c.get('excerpt', '')[:200], 'followers': c.get('followers'),
               'x_handle': x_handle(c.get('bio', ''), c.get('website', '')),
               'hand_handles': hand_handles(c.get('bio', ''), c.get('website', '')), 'run': run_id}
        with open(os.path.join(self.root, 'discovered.jsonl'), 'a') as f:
            f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + '\n')
        self._disc.add(key)
        return True

    def seeds(self, platform):
        """Accounts whose network is searched: the founder's seed list plus accounts the tool followed."""
        out = []
        p = os.path.join(self.root, 'seeds.txt')
        if os.path.isfile(p):
            with open(p) as f:
                for line in f:
                    parts = line.split('#', 1)[0].split()
                    if len(parts) == 2 and parts[0].lower() == platform:
                        out.append((norm(parts[1]), norm(parts[1])))
        out += [(e['account']['id'], e['account'].get('handle', '')) for e in self.entries
                if e['platform'] == platform and e['action'] == 'follow']
        return out

    # pauses
    def pause_path(self, platform):
        return os.path.join(self.root, 'pause', f'{platform}.json')

    def paused(self, platform, now):
        p = self.pause_path(platform)
        if not os.path.isfile(p):
            return None
        with open(p) as f:
            rec = json.load(f)
        until = parse_time(rec['until']) if rec.get('until') else None
        if until and until <= now:
            os.remove(p)
            return None
        return rec

    def pause(self, platform, reason, now, until=None):
        with open(self.pause_path(platform), 'w') as f:
            json.dump({'since': iso(now), 'until': iso(until) if until else None, 'reason': reason[:400]}, f, indent=2)
            f.write('\n')

    # Nostr contact list we last published (so a relay that lost it can never make us drop follows)
    def nostr_contacts(self):
        p = os.path.join(self.root, 'nostr-contacts.json')
        if os.path.isfile(p):
            with open(p) as f:
                return json.load(f)
        return None

    def save_nostr_contacts(self, event):
        with open(os.path.join(self.root, 'nostr-contacts.json'), 'w') as f:
            json.dump(event, f, indent=1)
            f.write('\n')

    def write_report(self):
        """FOLLOWS.md: the running list, day by day: accounts followed automatically, and the X accounts given to the
        founder to follow by hand (from x-recommended.jsonl, written by audience.py)."""
        days = {}
        for e in self.entries:
            a, w = e['account'], e.get('why', {})
            why = {'cited': 'cited or discussed our work', 'topic': f'posted on "{w.get("query", "")}"',
                   'network': f'on-topic post; {w.get("query", "")}'}.get(w.get('signal'), w.get('signal', ''))
            if e['action'] == 'unfollow-veto':
                why = 'UNFOLLOWED: founder veto'
            excerpt = (w.get('excerpt') or '').replace('|', '/').replace('\n', ' ')[:120]
            post = f' ([post]({w["post_url"]}): "{excerpt}")' if w.get('post_url') else ''
            days.setdefault(e['time'][:10], {}).setdefault('auto', []).append(
                f'- {e["time"][11:16]} {e["platform"].capitalize()}: [{a.get("handle") or a["id"][:16]}]({a.get("url", "")})'
                f' · {why}{post}')
        xpath = os.path.join(self.root, 'x-recommended.jsonl')
        if os.path.isfile(xpath):
            with open(xpath) as f:
                for r in (json.loads(line) for line in f if line.strip()):
                    if r.get('status') == 'recommended':
                        days.setdefault(r['date'][:10], {}).setdefault('x', []).append(
                            f'- X (by hand): [{r.get("name") or r["handle"]} (@{r["handle"]})](https://x.com/{r["handle"]})'
                            f' · {r.get("why", "")}')
        for hp, (label, fmt) in HAND_LIST_LINKS.items():
            hpath = os.path.join(self.root, f'{hp}-recommended.jsonl')
            if not os.path.isfile(hpath):
                continue
            with open(hpath) as f:
                for r in (json.loads(line) for line in f if line.strip()):
                    if r.get('status') == 'recommended':
                        days.setdefault(r['date'][:10], {}).setdefault('hand', []).append(
                            f'- {label} (by hand): [{r.get("name") or r["handle"]} (@{r["handle"]})]'
                            f'({fmt.format(h=r["handle"])}) · {r.get("why", "")}')
        pauses = []
        for p in PLATFORMS:
            f = self.pause_path(p)
            if os.path.isfile(f):
                with open(f) as fh:
                    r = json.load(fh)
                pauses.append(f'- **{p} paused** since {r["since"]}' + (f' until {r["until"]}' if r.get('until') else
                              ' until this file is deleted: `follows/pause/' + p + '.json`') + f'. Reason: {r["reason"]}')
        body = []
        for day in sorted(days, reverse=True):
            d = days[day]
            body.append(f'## {day}\n')
            if d.get('auto'):
                body.append(f'Followed automatically ({len(d["auto"])}):\n\n' + '\n'.join(reversed(d['auto'])) + '\n')
            if d.get('x'):
                body.append(f'X accounts given to the founder to follow by hand ({len(d["x"])}):\n\n' + '\n'.join(d['x']) + '\n')
            if d.get('hand'):
                body.append(f'Instagram, Threads and TikTok accounts given to the founder to follow by hand '
                            f'({len(d["hand"])}):\n\n' + '\n'.join(d['hand']) + '\n')
        text = ('# Who The Economic Node followed, day by day\n\n'
                'Written by `tools/distribute/follows.py` and `audience.py` (public repository). Do not edit by hand. '
                'Times are UTC.\n\n'
                '**Veto:** add the account to `veto.txt` (one per line: `bluesky handle.bsky.social`, `bluesky did:plc:...`, '
                '`nostr npub1...`, `x handle`, `instagram handle`, `threads handle`, `tiktok handle`). The tool never follows or recommends a vetoed account, and unfollows once '
                'any it already followed.\n\n'
                + ('\n'.join(pauses) + '\n\n' if pauses else '')
                + ('\n'.join(body) if body else 'No follows yet.\n'))
        with open(os.path.join(self.root, 'FOLLOWS.md'), 'w') as f:
            f.write(text)


# ---- veto ---------------------------------------------------------------------------------------------------------

def norm(s):
    return s.strip().lstrip('@').lower()


def load_veto(path):
    """veto.txt: '<platform> <account>' or a bare '<account>' (all platforms). # starts a comment.
    Accounts: Bluesky handle or DID; Nostr npub or hex public key."""
    out = set()
    if not os.path.isfile(path):
        return out
    from platforms import bech32_decode
    with open(path) as f:
        for line in f:
            line = line.split('#', 1)[0].strip()
            if not line:
                continue
            parts = line.split()
            plat, acct = (parts[0].lower(), parts[1]) if len(parts) > 1 and parts[0].lower() in PLATFORMS + tuple(HAND_LIST_LINKS) else ('*', parts[0])
            acct = norm(acct)
            if acct.startswith('npub1'):
                try:
                    acct = bech32_decode(acct, 'npub').hex()
                except ValueError:
                    pass
            out.add((plat, acct))
    return out


def is_vetoed(veto, platform, account):
    keys = {norm(account.get('id', '')), norm(account.get('handle') or '')} - {''}
    return any((p in ('*', platform)) and a in keys for p, a in veto)


# ---- choosing whom to follow --------------------------------------------------------------------------------------

def has_any(text, words):
    t = (text or '').lower()
    return [w for w in words if w.lower() in t]


CATEGORIES = {
    'economics': ['economist', 'economics', 'econ ', 'monetary', 'central bank'],
    'academic': ['professor', 'prof.', 'phd', 'ph.d', 'lecturer', 'scholar', 'academic', 'fellow'],
    'journalism': ['journalist', 'reporter', 'correspondent', 'editor', 'columnist'],
    'data': ['data', 'analyst', 'statistic', 'quant'],
    'research': ['research', 'scientist'],
    'developer': ['developer', 'engineer'],
    'payments': ['payments', 'fintech'],
    'history': ['historian', 'history'],
    'policy': ['policy'],
    'writing': ['author', 'writer', 'newsletter'],
}
X_HANDLE_RE = re.compile(
    r'(?:https?://)?(?:www\.)?(?:x|twitter)\.com/(?!home\b|intent\b|share\b|i/|search\b)@?([A-Za-z0-9_]{1,15})\b'
    r'|(?:^|[\s(|·•,])(?:X|𝕏|Twitter)\s*(?::|-|–)\s*@([A-Za-z0-9_]{1,15})\b', re.I)


# Instagram, Threads and TikTok have no follow API (Dec 14, 2026: Instagram Graph API, Threads API and TikTok scopes
# offer none), and automating their apps breaks their terms, so like X they get a daily list to follow by hand.
HAND_HANDLE_RES = {
    'instagram': re.compile(r'(?:https?://)?(?:www\.)?instagram\.com/(?!p/|reel|explore\b|accounts\b|stories\b)'
                            r'([A-Za-z0-9._]{1,30})(?![A-Za-z0-9._])', re.I),
    'threads': re.compile(r'(?:https?://)?(?:www\.)?threads\.(?:net|com)/@([A-Za-z0-9._]{1,30})(?![A-Za-z0-9._])', re.I),
    'tiktok': re.compile(r'(?:https?://)?(?:www\.)?tiktok\.com/@([A-Za-z0-9._]{2,24})(?![A-Za-z0-9._])', re.I),
}


HAND_LIST_LINKS = {
    'instagram': ('Instagram', 'https://www.instagram.com/{h}/'),
    'threads': ('Threads', 'https://www.threads.com/@{h}'),
    'tiktok': ('TikTok', 'https://www.tiktok.com/@{h}'),
}


def hand_handles(*texts):
    """{platform: handle} for the Instagram, Threads and TikTok links an account put on its own profile or website."""
    out = {}
    for t in texts:
        for p, rx in HAND_HANDLE_RES.items():
            m = rx.search(t or '')
            if m and p not in out:
                out[p] = m.group(1).strip('.').lower()
    return {p: h for p, h in out.items() if h}


def categories(bio):
    return [k for k, words in CATEGORIES.items() if has_any(bio, words)]


def x_handle(*texts):
    """An X handle the account itself put on its profile (bio or website), or None."""
    for t in texts:
        m = X_HANDLE_RE.search(t or '')
        if m:
            return (m.group(1) or m.group(2)).lower()
    return None


def prefilter(bio, name, cfg):
    """Cheap profile screen before spending calls on an account's posts (second-degree discovery)."""
    kw = cfg['keywords']
    return bool(has_any(bio, kw['professional'])) and not has_any(f'{name} {bio}', kw['spam'])


GENERAL_MIN_TERMS = 2


def eligible(c, cfg, veto, ever, already, self_ids, now):
    """(True, '') or (False, reason). c is a candidate dict (see Bluesky.discover / Nostr.discover)."""
    kw = cfg['keywords']
    if c['id'] in self_ids:
        return False, 'ourselves'
    if is_vetoed(veto, c['platform'], c):
        return False, 'vetoed'
    if c['id'] in ever:
        return False, 'followed before (never re-follow)'
    if c['id'] in already or c.get('following'):
        return False, 'already following'
    if c.get('labels'):
        return False, 'carries a moderation label'
    if has_any(f'{c.get("name", "")} {c.get("handle", "")} {c.get("bio", "")}', kw['spam']):
        return False, 'spam screen'
    if has_any(f'{c.get("name", "")} {c.get("handle", "")}', kw.get('feed_names', [])):
        return False, 'news feed or bot name'
    posted = c.get('post_time')
    if not posted or now - posted > dt.timedelta(days=cfg.get('max_post_age_days', 14)):
        return False, 'post too old'
    if c.get('followers') is not None:
        if c['followers'] < cfg.get('min_followers', 50):
            return False, 'too few followers'
        fo = c.get('follows') or 0
        if fo > cfg.get('farm_following', 2000) and fo > cfg.get('farm_ratio', 10) * max(c['followers'], 1):
            return False, 'follow-farm screen'
    if c['signal'] == 'cited':
        return True, ''
    if has_any(c.get('excerpt', ''), kw['spam']):
        return False, 'spam screen (post)'
    if not has_any(c.get('excerpt', ''), kw['topic_terms']):
        return False, 'post not on topic'
    if kw.get('economic_terms') and not has_any(c.get('excerpt', ''), kw['economic_terms']):
        return False, 'post has no economic angle (price talk only)'
    if not has_any(c.get('bio', ''), kw['professional']) and \
            len(has_any(c.get('excerpt', ''), kw.get('economic_terms', []))) < GENERAL_MIN_TERMS:
        # Founder, Dec 12, 2026: general Bitcoiners who discuss the economics count too, so a profile without a
        # research/economics/journalism word qualifies when the post itself is clearly economic (2+ distinct terms).
        return False, 'profile does not say research, economics, data or journalism, and the post is not clearly economic'
    return True, ''


def passes_screen(rec, cfg):
    """The same content screen as eligible(), for a saved discovered.jsonl record (name, handle, excerpt; the bio is
    not saved, so its category stands in). Used by audience.py so the X list meets the follow rules."""
    kw = cfg['keywords']
    text = f'{rec.get("name", "")} {rec.get("handle", "")} {rec.get("excerpt", "")}'
    if has_any(text, kw['spam']) or has_any(f'{rec.get("name", "")} {rec.get("handle", "")}', kw.get('feed_names', [])):
        return False
    if rec.get('signal') == 'cited':
        return True
    return bool(has_any(rec.get('excerpt', ''), kw['topic_terms'])) and (
        not kw.get('economic_terms') or bool(has_any(rec.get('excerpt', ''), kw['economic_terms'])))


def score(c, cfg):
    s = (3 if c['signal'] == 'cited' else 1) + min(len(has_any(c.get('bio', ''), cfg['keywords']['professional'])), 3)
    if c.get('followers') is not None and c['followers'] < 5000:
        s += 0.5          # smaller, emerging accounts publishing substantive work (founder brief, Dec 10)
    return s


def _post_key(c):
    return re.sub(r'\W+', ' ', (c.get('excerpt') or '').lower()).strip()[:100]


def choose(cands, cfg, veto, ever, already, self_ids, now, n):
    """The best n eligible candidates (one per account), and a count of reasons for the rest (counts only)."""
    best, reasons = {}, {}
    # The same post text from two or more accounts is a headline feed or a ring of copies (Dec 14, 2026).
    posters = {}
    for c in cands:
        posters.setdefault(_post_key(c), set()).add(c['id'])
    for c in cands:
        if c['signal'] != 'cited' and _post_key(c) and len(posters[_post_key(c)]) > 1:
            reasons['same post as another account'] = reasons.get('same post as another account', 0) + 1
            continue
        ok, why = eligible(c, cfg, veto, ever, already, self_ids, now)
        if not ok:
            reasons[why] = reasons.get(why, 0) + 1
            continue
        cur = best.get(c['id'])
        if not cur or (score(c, cfg), c['post_time']) > (score(cur, cfg), cur['post_time']):
            best[c['id']] = c
    ranked = sorted(best.values(), key=lambda c: (score(c, cfg), c['post_time']), reverse=True)
    return ranked[:n], reasons, ranked


def run_quota(cfg, done_today, now, rng):
    """How many follows this run may make on one platform: today's remainder spread over the runs left today, with
    the fraction decided at random so the total drifts around the cap rather than front-loading it."""
    remaining = cfg['daily_cap'] - done_today
    hours = cfg.get('run_hours_utc', list(range(24)))
    if remaining <= 0 or now.hour not in hours:
        return 0
    # runs left in this UTC day, counting this one (hours after midnight UTC that belong to the same window count
    # as the start of the next day: the cap is per UTC day)
    left = sum(1 for h in hours if h >= now.hour)
    expected = remaining / max(left, 1)
    n = math.floor(expected) + (1 if rng.random() < expected - math.floor(expected) else 0)
    return max(0, min(n, remaining, cfg['per_run_max']))


# ---- HTTP helper --------------------------------------------------------------------------------------------------

def classify(status, body):
    """Raises RateLimited or PlatformWarning for answers that mean 'stop', RuntimeError for other failures."""
    b = (body or '')[:400].replace('\n', ' ')
    if status == 429 or re.search(r'rate ?limit', b, re.I):
        raise RateLimited(f'HTTP {status}: {b}')
    if status in (401, 403) or re.search(r'Takedown|Suspend|Deactivated|restricted|spam', b, re.I):
        raise PlatformWarning(f'HTTP {status}: {b}')
    raise RuntimeError(f'HTTP {status}: {b}')


# ---- Bluesky ------------------------------------------------------------------------------------------------------

class Bluesky:
    name = 'bluesky'

    def __init__(self):
        import requests
        self.service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
        self.s = requests.Session()
        sess = self._call('post', 'com.atproto.server.createSession', json={
            'identifier': os.environ['BLUESKY_HANDLE'].strip(), 'password': os.environ['BLUESKY_APP_PASSWORD'].strip()})
        self.s.headers['Authorization'] = f'Bearer {sess["accessJwt"]}'
        self.did, self.handle = sess['did'], sess['handle']
        self.self_ids = {self.did, self.handle}

    def _call(self, method, nsid, **kw):
        r = getattr(self.s, method)(f'{self.service}/xrpc/{nsid}', timeout=TIMEOUT, **kw)
        if r.status_code >= 400:
            classify(r.status_code, r.text)
        return r.json() if r.content else {}

    @staticmethod
    def post_url(handle, uri):
        return f'https://bsky.app/profile/{handle}/post/{uri.rsplit("/", 1)[1]}'

    def _cand(self, signal, author, uri, text, when, query=None, study=None):
        return {'platform': 'bluesky', 'id': author['did'], 'handle': author.get('handle', ''),
                'name': author.get('displayName', ''), 'url': f'https://bsky.app/profile/{author.get("handle") or author["did"]}',
                'signal': signal, 'query': query, 'study': study, 'post_url': self.post_url(author.get('handle') or author['did'], uri),
                'excerpt': (text or '')[:280], 'post_time': parse_time(when or ''),
                'following': bool((author.get('viewer') or {}).get('following')),
                'labels': [lb.get('val') for lb in author.get('labels', []) if not str(lb.get('val', '')).startswith('!no-')]}

    def search(self, query, since, limit=50):
        return self._call('get', 'app.bsky.feed.searchPosts', params={
            'q': query, 'sort': 'latest', 'limit': limit, 'since': iso(since)}).get('posts', [])

    def discover(self, queries, since, seeds=(), cfg=None, rng=None):
        out = []
        # 1. our own notifications: mentions, replies and quotes of our posts
        notes = self._call('get', 'app.bsky.notification.listNotifications', params={'limit': 100}).get('notifications', [])
        for n in notes:
            if n.get('reason') in ('mention', 'reply', 'quote') and (parse_time(n.get('indexedAt', '')) or since) >= since:
                out.append(self._cand('cited', n['author'], n['uri'], (n.get('record') or {}).get('text', ''),
                                      n.get('indexedAt')))
        # 2. posts linking our site
        for p in self.search(OUR_DOMAIN, since):
            out.append(self._cand('cited', p['author'], p['uri'], p['record'].get('text', ''), p.get('indexedAt')))
        # 3. topic searches
        for query, study in queries:
            for p in self.search(query, since):
                out.append(self._cand('topic', p['author'], p['uri'], p['record'].get('text', ''), p.get('indexedAt'),
                                      query, study))
        # 4. second-degree: follows and followers of relevant accounts, each with its own recent on-topic post
        if seeds and cfg:
            out += self.network(seeds, since, cfg, rng or random.Random())
        # profiles (bio, counts, whether we follow them already)
        dids = sorted({c['id'] for c in out})
        prof = {}
        for i in range(0, len(dids), 25):
            for pr in self._call('get', 'app.bsky.actor.getProfiles', params={'actors': dids[i:i + 25]}).get('profiles', []):
                prof[pr['did']] = pr
        for c in out:
            pr = prof.get(c['id'])
            if not pr:
                c['labels'] = c['labels'] or ['no profile']
                continue
            c.update(bio=pr.get('description', ''), followers=pr.get('followersCount', 0), follows=pr.get('followsCount', 0),
                     following=c['following'] or bool((pr.get('viewer') or {}).get('following')))
            if (pr.get('viewer') or {}).get('blocking') or (pr.get('viewer') or {}).get('blockedBy'):
                c['labels'] = c['labels'] + ['block']
            c['labels'] = c['labels'] + [lb.get('val') for lb in pr.get('labels', []) if not str(lb.get('val', '')).startswith('!no-')]
        return out

    def network(self, seeds, since, cfg, rng, feeds=12):
        pool = {}
        for sid, shandle in seeds:
            for nsid, key, rel in (('app.bsky.graph.getFollows', 'follows', 'followed by'),
                                   ('app.bsky.graph.getFollowers', 'followers', 'follower of')):
                try:
                    res = self._call('get', nsid, params={'actor': sid, 'limit': 100})
                except RuntimeError:
                    continue
                for pr in res.get(key, []):
                    if prefilter(pr.get('description', ''), pr.get('displayName', ''), cfg):
                        pool.setdefault(pr['did'], (pr, f'{rel} {shandle or sid}'))
        out = []
        for pr, source in rng.sample(list(pool.values()), min(feeds, len(pool))):
            try:
                feed = self._call('get', 'app.bsky.feed.getAuthorFeed',
                                  params={'actor': pr['did'], 'limit': 30, 'filter': 'posts_no_replies'}).get('feed', [])
            except RuntimeError:
                continue
            for item in feed:
                post = item.get('post') or {}
                text = (post.get('record') or {}).get('text', '')
                when = parse_time(post.get('indexedAt', ''))
                if item.get('reason') or (post.get('author') or {}).get('did') != pr['did'] or not when or when < since:
                    continue
                if has_any(text, cfg['keywords']['topic_terms']):
                    c = self._cand('network', post['author'], post['uri'], text, post.get('indexedAt'), source, '*')
                    c['source'] = 'network: ' + source
                    out.append(c)
                    break
        return out

    def already(self):
        return set()     # discover() reads viewer.following per candidate

    def followed_by(self, ids):
        out = set()
        for i in range(0, len(ids), 25):
            for pr in self._call('get', 'app.bsky.actor.getProfiles', params={'actors': ids[i:i + 25]}).get('profiles', []):
                if (pr.get('viewer') or {}).get('followedBy'):
                    out.add(pr['did'])
        return out

    def follow(self, c):
        res = self._call('post', 'com.atproto.repo.createRecord', json={
            'repo': self.did, 'collection': 'app.bsky.graph.follow',
            'record': {'$type': 'app.bsky.graph.follow', 'subject': c['id'], 'createdAt': iso(utcnow())}})
        return {'record': res.get('uri')}

    def unfollow_vetoed(self, entry):
        uri = (entry.get('result') or {}).get('record')
        if not uri:
            raise Skip('no follow record saved for a vetoed account')
        self._call('post', 'com.atproto.repo.deleteRecord', json={
            'repo': self.did, 'collection': 'app.bsky.graph.follow', 'rkey': uri.rsplit('/', 1)[1]})
        return {}


# ---- Nostr --------------------------------------------------------------------------------------------------------

DEFAULT_SEARCH_RELAYS = 'wss://relay.nostr.band wss://search.nos.today wss://relay.ditto.pub'   # NIP-50 search


def verify_event(ev):
    """NIP-01: the id is the hash of the canonical serialisation and the signature is the author's (BIP-340)."""
    try:
        from coincurve import PublicKeyXOnly
        ser = json.dumps([0, ev['pubkey'], ev['created_at'], ev['kind'], ev['tags'], ev['content']],
                         separators=(',', ':'), ensure_ascii=False)
        eid = hashlib.sha256(ser.encode()).digest()
        return eid.hex() == ev['id'] and PublicKeyXOnly(bytes.fromhex(ev['pubkey'])).verify(bytes.fromhex(ev['sig']), eid)
    except Exception:
        return False


async def _req(url, filters, wait=12):
    """One REQ to one relay. Returns (events, finished): finished is True when the relay sent EOSE."""
    import websockets
    events = []
    try:
        async with websockets.connect(url, open_timeout=10, close_timeout=3, max_size=2 ** 22) as ws:
            await ws.send(json.dumps(['REQ', 'f', *filters]))
            deadline = time.monotonic() + wait
            while time.monotonic() < deadline:
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=max(deadline - time.monotonic(), 0.1)))
                if msg[0] == 'EVENT' and len(msg) > 2:
                    events.append(msg[2])
                elif msg[0] == 'EOSE':
                    await ws.send(json.dumps(['CLOSE', 'f']))
                    return events, True
                elif msg[0] == 'CLOSED':
                    return events, False
    except Exception:
        pass
    return events, False


def query_relays(relays, filters):
    async def run():
        return await asyncio.gather(*[_req(r, filters) for r in relays])
    results = asyncio.run(run())
    seen, events = set(), []
    for evs, _ in results:
        for ev in evs:
            if ev.get('id') not in seen and verify_event(ev):
                seen.add(ev['id'])
                events.append(ev)
    return events, sum(1 for _, done in results if done)


def newest_contacts(relay_events, stored):
    """The contact list to build on: the newest of what relays hold and what we last published ourselves."""
    cands = [e for e in relay_events if e.get('kind') == 3] + ([stored] if stored else [])
    return max(cands, key=lambda e: e['created_at']) if cands else None


def contacts_plus(current, pubkey_hex):
    """Tags and content for a new kind-3 list: every existing tag kept in order, plus the new p tag."""
    tags = [list(t) for t in (current or {}).get('tags', [])]
    if any(t[:1] == ['p'] and len(t) > 1 and t[1] == pubkey_hex for t in tags):
        return None
    return tags + [['p', pubkey_hex]], (current or {}).get('content', '')


def contacts_minus(current, pubkey_hex):
    tags = [list(t) for t in current.get('tags', [])]
    keep = [t for t in tags if not (t[:1] == ['p'] and len(t) > 1 and t[1] == pubkey_hex)]
    return (keep, current.get('content', '')) if len(keep) == len(tags) - 1 else None


class Nostr:
    name = 'nostr'

    def __init__(self, store):
        import platforms as P
        self.P, self.store = P, store
        self.key, self.pubkey = P.nostr_keys()
        self.self_ids = {self.pubkey}
        self.relays = P.nostr_relays()
        self.search_relays = (os.environ.get('NOSTR_SEARCH_RELAYS', '').strip() or DEFAULT_SEARCH_RELAYS).split()
        evs, done = query_relays(self.relays, [{'kinds': [3], 'authors': [self.pubkey], 'limit': 1}])
        stored = store.nostr_contacts()
        if not done and not stored:
            raise Skip('no relay answered for our contact list, and none is saved: not safe to publish one')
        self.contacts = newest_contacts([e for e in evs if e['pubkey'] == self.pubkey], stored)

    def npub(self, hexkey):
        return self.P.bech32_encode('npub', bytes.fromhex(hexkey))

    def already(self):
        return {t[1] for t in (self.contacts or {}).get('tags', []) if t[:1] == ['p'] and len(t) > 1}

    def discover(self, queries, since, seeds=(), cfg=None, rng=None):
        notes = []
        s = int(since.timestamp())
        evs, _ = query_relays(self.relays, [{'kinds': [1], '#p': [self.pubkey], 'since': s, 'limit': 100}])
        notes += [('cited', e, None, None) for e in evs]
        evs, _ = query_relays(self.search_relays, [{'kinds': [1], 'search': OUR_DOMAIN, 'since': s, 'limit': 50}])
        notes += [('cited', e, None, None) for e in evs if OUR_DOMAIN in e.get('content', '')]
        for query, study in queries:
            evs, _ = query_relays(self.search_relays, [{'kinds': [1], 'search': query, 'since': s, 'limit': 50}])
            words = query.lower().split()   # a relay without search support returns anything: keep real matches
            notes += [('topic', e, query, study) for e in evs if all(w in e.get('content', '').lower() for w in words)]
        if seeds and cfg:
            notes += self.network(seeds, s, cfg, rng or random.Random())
        authors = sorted({e['pubkey'] for _, e, _, _ in notes} - {self.pubkey})
        prof = {}
        for i in range(0, len(authors), 100):
            evs, _ = query_relays(self.relays + self.search_relays, [{'kinds': [0], 'authors': authors[i:i + 100]}])
            for e in sorted(evs, key=lambda e: e['created_at']):
                try:
                    prof[e['pubkey']] = json.loads(e['content'])
                except Exception:
                    pass
        out = []
        for signal, e, query, study in notes:
            if e['pubkey'] == self.pubkey:
                continue
            p = prof.get(e['pubkey'])
            name = (p or {}).get('display_name') or (p or {}).get('name') or ''
            source = 'network: ' + query if signal == 'network' else None
            out.append({'platform': 'nostr', 'id': e['pubkey'], 'handle': name[:40], 'name': name, 'source': source,
                        'website': (p or {}).get('website', ''),
                        'url': f'https://njump.me/{self.npub(e["pubkey"])}', 'signal': signal, 'query': query, 'study': study,
                        'post_url': f'https://njump.me/{self.P.bech32_encode("note", bytes.fromhex(e["id"]))}',
                        'excerpt': e.get('content', '')[:280],
                        'post_time': dt.datetime.fromtimestamp(e['created_at'], dt.timezone.utc),
                        'bio': (p or {}).get('about', ''), 'followers': None, 'follows': None,
                        'labels': [] if p else ['no profile']})
        return out

    def network(self, seeds, since_ts, cfg, rng, authors_max=40):
        """Second degree on Nostr: who relevant accounts follow (their contact lists) and who follows them."""
        ids = [sid for sid, _ in seeds if re.fullmatch(r'[0-9a-f]{64}', sid)][:5]
        if not ids:
            return []
        rel = {}
        evs, _ = query_relays(self.relays, [{'kinds': [3], 'authors': ids}])
        for e in evs:
            for t in e.get('tags', []):
                if t[:1] == ['p'] and len(t) > 1 and re.fullmatch(r'[0-9a-f]{64}', t[1]):
                    rel.setdefault(t[1], f'followed by {self.npub(e["pubkey"])[:16]}')
        evs, _ = query_relays(self.relays, [{'kinds': [3], '#p': ids, 'limit': 200}])
        for e in evs:
            rel.setdefault(e['pubkey'], 'follower of a relevant account')
        rel.pop(self.pubkey, None)
        sample = rng.sample(sorted(rel), min(150, len(rel)))
        prof = {}
        for i in range(0, len(sample), 100):
            pe, _ = query_relays(self.relays, [{'kinds': [0], 'authors': sample[i:i + 100]}])
            for e in sorted(pe, key=lambda e: e['created_at']):
                try:
                    prof[e['pubkey']] = json.loads(e['content'])
                except Exception:
                    pass
        keep = [pk for pk, p in prof.items() if isinstance(p, dict)
                and prefilter(p.get('about', ''), p.get('name', ''), cfg)][:authors_max]
        if not keep:
            return []
        evs, _ = query_relays(self.relays, [{'kinds': [1], 'authors': keep, 'since': since_ts, 'limit': 300}])
        out, seen = [], set()
        for e in sorted(evs, key=lambda e: -e['created_at']):
            if e['pubkey'] not in seen and has_any(e.get('content', ''), cfg['keywords']['topic_terms']):
                seen.add(e['pubkey'])
                out.append(('network', e, rel[e['pubkey']], '*'))
        return out

    def _publish(self, tags, content):
        ev = self.P.nostr_event(self.key, self.pubkey, 3, content, tags)

        async def run():
            return await asyncio.gather(*[self.P._publish_relay(r, ev) for r in self.relays])
        results = asyncio.run(run())
        if not any(ok for ok, _ in results):
            msgs = '; '.join(m for _, m in results)
            if re.search(r'rate-limited', msgs):
                raise RateLimited(msgs)
            if re.search(r'blocked|restricted|pow:', msgs):
                raise PlatformWarning(msgs)
            raise RuntimeError('no relay accepted the contact list: ' + msgs)
        self.contacts = ev
        self.store.save_nostr_contacts(ev)
        return {'event': ev['id'], 'relays': sum(1 for ok, _ in results if ok)}

    def followed_by(self, ids):
        out = set()
        for i in range(0, len(ids), 100):
            evs, _ = query_relays(self.relays, [{'kinds': [3], 'authors': ids[i:i + 100], '#p': [self.pubkey]}])
            out |= {e['pubkey'] for e in evs if any(t[:2] == ['p', self.pubkey] for t in e.get('tags', []))}
        return out

    def follow(self, c):
        new = contacts_plus(self.contacts, c['id'])
        if new is None:
            raise Skip('already in our contact list')
        return self._publish(*new)

    def unfollow_vetoed(self, entry):
        new = contacts_minus(self.contacts or {}, entry['account']['id'])
        if new is None:
            return {'note': 'not in our contact list'}
        return self._publish(*new)


# ---- one run ------------------------------------------------------------------------------------------------------

def make_client(platform, store):
    import platforms as P
    if platform == 'x':
        raise Skip(X_UNAVAILABLE)
    if not P.configured(platform):
        raise Skip('credentials not set')
    return Bluesky() if platform == 'bluesky' else Nostr(store)


def run(cfg, store, veto, published, now=None, rng=None, sleep=time.sleep, dry=False, clients=None, run_id='',
        clock=None):
    """One hourly run. Prints counts only (the Action log is public). Returns the number of platforms that failed.
    clock() gives the time written to the log (tests pass a fixed one)."""
    clock = clock or ((lambda: now) if now else utcnow)
    now, rng = now or utcnow(), rng or random.Random()
    clients = clients or {}
    queries = active_queries(cfg, published)
    since = now - dt.timedelta(days=cfg.get('max_post_age_days', 14))
    plan, failed, live = [], 0, {}
    for platform in PLATFORMS:
        pause = store.paused(platform, now)
        if pause:
            log(f'{platform}: paused since {pause["since"]}' + (f' until {pause["until"]}' if pause.get('until') else
                ' until a person deletes follows/pause/' + platform + '.json'))
            continue
        try:
            vetoed = store.vetoed_follows(platform, veto)
            n = run_quota(cfg, store.followed_on(platform, now.date()), now, rng)
            if dry and not n:     # a manual dry run shows what a full run would find, at any hour
                n = max(0, min(cfg['per_run_max'], cfg['daily_cap'] - store.followed_on(platform, now.date())))
            if not n and not vetoed:
                log(f'{platform}: nothing to do this run ({store.followed_on(platform, now.date())} of '
                    f'{cfg["daily_cap"]} today)')
                continue
            client = clients.get(platform) or make_client(platform, store)
            live[platform] = client
            for e in vetoed:
                if dry:
                    log(f'{platform}: would unfollow 1 vetoed account')
                    continue
                res = client.unfollow_vetoed(e)
                store.append({'time': iso(clock()), 'platform': platform, 'action': 'unfollow-veto',
                              'account': e['account'], 'why': {'signal': 'veto'}, 'result': res, 'run': run_id})
                log(f'{platform}: unfollowed 1 vetoed account')
            if not n:
                continue
            picked = rng.sample(queries, min(cfg.get('queries_per_run', 4), len(queries)))
            seeds = store.seeds(platform)
            seeds = rng.sample(seeds, min(cfg.get('seeds_per_run', 2), len(seeds)))
            cands = client.discover(picked, since, seeds=seeds, cfg=cfg, rng=rng)
            chosen, reasons, ranked = choose(cands, cfg, veto, store.ever_followed(platform), client.already(),
                                             client.self_ids, now, n)
            pool = len(ranked)
            new = 0 if dry else sum(store.record_discovered(c, now, run_id) for c in ranked)
            log(f'{platform}: {len(cands)} posts found ({sum(1 for c in cands if c["signal"] == "network")} via '
                f'second-degree), {pool} eligible accounts ({new} new to the audience record), following {len(chosen)} '
                f'(quota {n}); skipped: ' + (', '.join(f'{k} {v}' for k, v in sorted(reasons.items())) or 'none'))
            plan += [(platform, c) for c in chosen]
        except Skip as e:
            log(f'{platform}: skipped ({e})')
        except RateLimited as e:
            store.pause(platform, f'rate limit: {e}', now, now + RATE_PAUSE)
            log(f'{platform}: RATE LIMITED, paused for 48 hours')
            failed += 1
        except PlatformWarning as e:
            store.pause(platform, f'warning: {e}', now)
            log(f'{platform}: PLATFORM WARNING, paused until a person clears it')
            failed += 1
        except Exception as e:
            log(f'{platform}: error ({type(e).__name__}); nothing followed')
            failed += 1
    if dry:
        log(f'dry run: would follow {len(plan)} accounts in total; followed none')
        return failed
    # random moments within the run, all platforms interleaved
    span = cfg.get('spread_minutes', 50) * 60
    timed = sorted(((rng.uniform(0, span), p, c) for p, c in plan), key=lambda t: t[0])
    start, stopped = time.monotonic(), set()
    for at, platform, c in timed:
        if platform in stopped:
            continue
        wait = at - (time.monotonic() - start)
        if wait > 0:
            sleep(wait)
        try:
            res = live[platform].follow(c)
        except Skip:
            continue
        except RateLimited as e:
            store.pause(platform, f'rate limit: {e}', clock(), clock() + RATE_PAUSE)
            log(f'{platform}: RATE LIMITED, paused for 48 hours')
            stopped.add(platform)
            failed += 1
            continue
        except PlatformWarning as e:
            store.pause(platform, f'warning: {e}', clock())
            log(f'{platform}: PLATFORM WARNING, paused until a person clears it')
            stopped.add(platform)
            failed += 1
            continue
        except Exception as e:
            log(f'{platform}: follow failed ({type(e).__name__}); stopping this platform for this run')
            stopped.add(platform)
            failed += 1
            continue
        store.append({'time': iso(clock()), 'platform': platform, 'action': 'follow',
                      'account': {'id': c['id'], 'handle': c.get('handle', ''), 'url': c['url']},
                      'why': {'signal': c['signal'], 'query': c.get('query'), 'study': c.get('study'),
                              'post_url': c['post_url'], 'excerpt': c.get('excerpt', '')[:280]},
                      'result': res, 'run': run_id})
        log(f'{platform}: followed 1 account')
    return failed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--store', required=True, help='follows/ folder of the private research checkout')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    cfg = load_config()
    on, why = switched_on(cfg)
    if not on:
        log(f'Follows are off: {why}. Nothing done.')
        return 0
    store = Store(args.store)
    veto = load_veto(os.path.join(args.store, 'veto.txt'))
    failed = run(cfg, store, veto, set(q.published_slugs()), dry=args.dry_run, run_id=os.environ.get('GITHUB_RUN_ID', ''))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
