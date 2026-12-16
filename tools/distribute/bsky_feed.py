#!/usr/bin/env python3
"""
bsky_feed.py: the Bluesky custom feed "Bitcoin Economics" (founder approval, December 16, 2026).

  python3 tools/distribute/bsky_feed.py build --out feed.json     search Bluesky, apply the rules, write the post list
  python3 tools/distribute/bsky_feed.py build --dry-run           print what the feed would hold, write nothing
  python3 tools/distribute/bsky_feed.py register                  create or update the feed's record on our account
  python3 tools/distribute/bsky_feed.py health                    ask the served feed for its first page

Settings and rules: distribution/bluesky-feed.toml. Secrets (GitHub environment `distribution`): BLUESKY_HANDLE (a
variable) and BLUESKY_APP_PASSWORD. Nothing here posts, replies, follows or
messages anyone: the feed only lists public posts that match the rules, newest and most engaged first.

How the pieces fit: Bluesky asks the feed's DID (did:web:theeconomicnode.com, whose /.well-known/did.json build.py
writes) where the feed is served; that is a Cloudflare Worker on the free plan (tools/distribute/bsky_feed_worker/), which
answers app.bsky.feed.getFeedSkeleton from the list `build` saved on the `bsky-feed` branch. GitHub Pages can't serve
that request itself (it would not send it as JSON), and Hugging Face now charges for server Spaces (Dec 2026).
"""
import argparse, datetime as dt, json, math, os, re, sys, tomllib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONFIG = os.path.join(ROOT, 'distribution', 'bluesky-feed.toml')
TIMEOUT = 30


def load_config(path=CONFIG):
    with open(path, 'rb') as fh:
        return tomllib.load(fh)


def term_regex(terms):
    """One case-insensitive regex for a list of terms: whole words with an optional plural s, or a prefix when the term
    ends with '*'."""
    parts = []
    for t in terms:
        t = t.strip().lower()
        if not t:
            continue
        if t.endswith('*'):
            parts.append(r'(?<![\w])' + re.escape(t[:-1]))
        else:
            parts.append(r'(?<![\w$#])' + re.escape(t) + r'(?:e?s)?(?![\w])')
    return re.compile('|'.join(parts) or r'(?!x)x', re.I)


class Rules:
    def __init__(self, cfg):
        r = cfg['rules']
        self.btc = term_regex(r['bitcoin_terms'])
        self.econ = term_regex(r['economic_terms'])
        self.bad = term_regex(r['exclude_terms'])
        self.labels = {x.lower() for x in r.get('exclude_labels', [])}
        self.research = [x.lower() for x in r.get('research_links', [])]
        self.min_eng = int(r.get('min_engagement', 1))
        self.max_tags = int(r.get('max_hashtags', 99))
        self.bad_links = [x.lower() for x in r.get('exclude_links', [])]


def post_text(post):
    """The post's own text plus its link card title/description and link URLs (what a reader sees)."""
    rec = post.get('record') or {}
    bits = [rec.get('text') or '']
    for f in rec.get('facets') or []:
        for feat in f.get('features') or []:
            if feat.get('uri'):
                bits.append(feat['uri'])
    emb = post.get('embed') or {}
    ext = emb.get('external') or (emb.get('media') or {}).get('external') or {}
    bits += [ext.get('uri') or '', ext.get('title') or '', ext.get('description') or '']
    return '\n'.join(b for b in bits if b)


def labels_of(post):
    vals = [lb.get('val', '') for lb in post.get('labels') or []]
    vals += [lb.get('val', '') for lb in (post.get('author') or {}).get('labels') or []]
    return {v.lower() for v in vals if v and not v.startswith('!no-')}


def engagement(post):
    return sum(int(post.get(k) or 0) for k in ('likeCount', 'repostCount', 'quoteCount', 'replyCount'))


def parse_time(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace('Z', '+00:00'))
    except ValueError:
        return None


def keep(post, rules, own_did=None):
    """(True, why) if the post belongs in the feed, else (False, reason)."""
    rec = post.get('record') or {}
    if rec.get('reply'):
        return False, 'reply'
    langs = [x.lower() for x in rec.get('langs') or []]
    if langs and not any(x.startswith('en') for x in langs):
        return False, 'not English'
    if labels_of(post) & rules.labels:
        return False, 'moderation label'
    text = post_text(post)
    own_text = rec.get('text') or ''
    if rules.bad.search(text):
        return False, 'excluded term'
    if len(re.findall(r'(?:^|\s)#\w', own_text)) > rules.max_tags:
        return False, 'too many hashtags'
    if any(x in text.lower() for x in rules.bad_links):
        return False, 'excluded link'
    if not rules.btc.search(own_text):
        return False, 'no Bitcoin term'
    if not rules.econ.search(text):
        return False, 'no economic term'
    own = own_did and (post.get('author') or {}).get('did') == own_did
    research = any(x in text.lower() for x in rules.research)
    if not own and not research and engagement(post) < rules.min_eng:
        return False, 'no engagement yet'
    return True, 'research link' if research else ('own post' if own else 'match')


def score(post, now, research=False):
    """Hacker News style: engagement decays with age; a research link counts a little extra."""
    when = parse_time(post.get('indexedAt') or (post.get('record') or {}).get('createdAt')) or now
    hours = max(0.0, (now - when).total_seconds() / 3600)
    return (engagement(post) + 1) * (1.5 if research else 1.0) / math.pow(hours + 2, 1.5)


def select(posts, cfg, now, own_did=None):
    """Applies the rules to the searched posts and returns the ranked list of post URIs for the feed."""
    rules = Rules(cfg); f = cfg['feed']
    since = now - dt.timedelta(hours=int(f.get('hours', 72)))
    seen, ranked = set(), []
    for p in posts:
        uri = p.get('uri')
        if not uri or uri in seen:
            continue
        seen.add(uri)
        when = parse_time(p.get('indexedAt') or (p.get('record') or {}).get('createdAt'))
        if not when or when < since or when > now + dt.timedelta(minutes=10):
            continue
        ok, why = keep(p, rules, own_did)
        if ok:
            ranked.append((score(p, now, why == 'research link'), uri, (p.get('author') or {}).get('did')))
    ranked.sort(key=lambda x: -x[0])
    per, out = {}, []
    for _, uri, did in ranked:
        per[did] = per.get(did, 0) + 1
        if per[did] <= int(f.get('per_author', 2)):
            out.append(uri)
        if len(out) >= int(f.get('max_posts', 150)):
            break
    return out


class Bluesky:
    def __init__(self):
        import requests
        self.service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
        self.s = requests.Session()
        sess = self.call('post', 'com.atproto.server.createSession', json={
            'identifier': os.environ['BLUESKY_HANDLE'].strip(), 'password': os.environ['BLUESKY_APP_PASSWORD'].strip()})
        self.s.headers['Authorization'] = f'Bearer {sess["accessJwt"]}'
        self.did = sess['did']

    def call(self, method, nsid, **kw):
        r = getattr(self.s, method)(f'{self.service}/xrpc/{nsid}', timeout=TIMEOUT, **kw)
        if r.status_code >= 400:
            raise RuntimeError(f'{nsid}: HTTP {r.status_code}: {r.text[:300]}')
        return r.json() if r.content else {}

    def search(self, q, since, limit=100):
        return self.call('get', 'app.bsky.feed.searchPosts', params={
            'q': q, 'sort': 'latest', 'limit': limit, 'since': since.strftime('%Y-%m-%dT%H:%M:%SZ')}).get('posts', [])

    def upload_blob(self, path, mime):
        r = self.s.post(f'{self.service}/xrpc/com.atproto.repo.uploadBlob', data=open(path, 'rb').read(),
                        headers={'Content-Type': mime}, timeout=TIMEOUT)
        if r.status_code >= 400:
            raise RuntimeError(f'uploadBlob: HTTP {r.status_code}: {r.text[:300]}')
        return r.json()['blob']

    def put(self, collection, rkey, record):
        return self.call('post', 'com.atproto.repo.putRecord', json={
            'repo': self.did, 'collection': collection, 'rkey': rkey, 'record': record})


def build(args, cfg):
    now = dt.datetime.now(dt.timezone.utc)
    bs = Bluesky()
    since = now - dt.timedelta(hours=int(cfg['feed'].get('hours', 72)))
    posts, failed = [], []
    for q in cfg['rules']['queries']:
        try:
            posts += bs.search(q, since)
        except RuntimeError as e:
            failed.append(f'{q}: {e}')
    if failed and len(failed) == len(cfg['rules']['queries']):
        sys.exit('every search failed: ' + failed[0])
    uris = select(posts, cfg, now, bs.did)
    if args.review:  # private quality review: excerpts of what is in and what was left out (research repo only)
        rules, by_uri = Rules(cfg), {p['uri']: p for p in posts if p.get('uri')}
        with open(args.review, 'w', encoding='utf-8') as fh:
            fh.write(f'# Bluesky feed review ({now:%Y-%m-%d %H:%M} UTC)\n\nPrivate. In the feed, in rank order, then a sample left out.\n\n## In the feed\n\n')
            for u in uris:
                t = ' '.join(post_text(by_uri[u]).split())[:220].replace('|', '/')
                fh.write(f'- {engagement(by_uri[u])} | {t}\n')
            fh.write('\n## Left out (sample)\n\n')
            for p in list(by_uri.values())[:150]:
                if p['uri'] not in uris:
                    fh.write(f'- {keep(p, rules, bs.did)[1]} | {" ".join(post_text(p).split())[:160].replace("|", "/")}\n')
    out = {'feed': [{'post': u} for u in uris], 'updated': now.strftime('%Y-%m-%dT%H:%M:%SZ'),
           'feed_uri': f'at://{bs.did}/app.bsky.feed.generator/{cfg["feed"]["rkey"]}', 'did': cfg['feed']['did']}
    print(f'{len(posts)} posts searched, {len(uris)} in the feed' + (f'; {len(failed)} searches failed' if failed else ''))
    for f in failed:
        print('  search failed:', f)
    if args.dry_run:
        return
    with open(args.out, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, separators=(',', ':'))


def register(args, cfg):
    f = cfg['feed']
    bs = Bluesky()
    rec = {'$type': 'app.bsky.feed.generator', 'did': f['did'], 'displayName': f['name'][:24],
           'description': f['description'][:300], 'createdAt': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')}
    avatar = os.path.join(ROOT, 'static', 'brand', 'avatar.png')
    if os.path.isfile(avatar):
        rec['avatar'] = bs.upload_blob(avatar, 'image/png')
    if args.dry_run:
        print(json.dumps({k: v for k, v in rec.items() if k != 'avatar'}, indent=1)); return
    bs.put('app.bsky.feed.generator', f['rkey'], rec)
    print(f'feed record saved: at://{bs.did}/app.bsky.feed.generator/{f["rkey"]}')
    print(f'https://bsky.app/profile/{bs.did}/feed/{f["rkey"]}')


def health(args, cfg):
    """Asks the served feed for its first page, the way Bluesky does."""
    import requests
    f = cfg['feed']
    if not f.get('endpoint'):
        print('no endpoint in distribution/bluesky-feed.toml yet (the Worker is not deployed): nothing to check'); return
    r = requests.get(f'{f["endpoint"]}/xrpc/app.bsky.feed.getFeedSkeleton', params={'feed': 'x', 'limit': 5}, timeout=90)
    ok = r.status_code == 200 and r.headers.get('content-type', '').startswith('application/json') and 'feed' in r.json()
    print(f'served feed: HTTP {r.status_code}, {r.headers.get("content-type")}, '
          f'{len(r.json().get("feed", [])) if ok else 0} posts on the first page')
    if not ok:
        sys.exit(1)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('action', choices=['build', 'register', 'health'])
    ap.add_argument('--out', default='feed.json')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--review', default=None, help='build: also write a private review of the selection to this file')
    ap.add_argument('--config', default=CONFIG)
    args = ap.parse_args(argv)
    cfg = load_config(args.config)
    {'build': build, 'register': register, 'health': health}[args.action](args, cfg)


if __name__ == '__main__':
    main()
