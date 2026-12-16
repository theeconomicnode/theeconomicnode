#!/usr/bin/env python3
"""
mentions.py: weekly check for places that mention The Economic Node or one of our published studies, recording
whether each one links to theeconomicnode.com (founder request, December 15, 2026). Measurement only.

It REPORTS. It never asks anyone for a link, never replies, posts, follows, e-mails or messages (the founder's rule:
no outreach, nothing done by hand). Scholarly works and GitHub code are already covered by the monthly impact report
(impact.py: OpenAlex mentions, credited and uncredited dataset reuse); this check covers the web and social posts.

What counts as a mention: the text names "The Economic Node", "theeconomicnode" (any case: domain, handle), or the
exact title of a published study (studies.json). "economic node" alone is a common Bitcoin term (a node that
validates payments), so the brand needs its capitals ("[Tt]he Economic Node"). Our own accounts are left out.

Sources (all free, no paid key; each skips itself with a reason when it can't run):
  bluesky  Bluesky post search (our own account's app password, the same login the discovery run uses)
  nostr    NIP-50 search relays (public relay data)
  hn       Hacker News stories and comments (Algolia search API)
  news     GDELT DOC 2.0 API: worldwide online news, full-text phrase search, no key. Each article page is fetched once
           to confirm the mention (case-sensitive) and to see whether it links to us.
  github   GitHub issues, pull requests and discussions that name us outside our own organisation (Actions token)
Not used, with reasons: X (founder refused its API, Dec 10, 2026); Reddit (new API access needs a pre-approved
application; scraping is not a permitted route); Google and Bing web search (Google's Custom Search JSON API is closed
to new customers and Bing's Search API was retired in 2025; Bing Webmaster backlinks are already in the impact
report); reverse image search for reused charts (Google Lens, TinEye and Bing Visual Search have no free API), so a
chart reused as a bare picture with no words naming us cannot be found by any free route. GoatCounter referrers show
only places that already link, so they add nothing here.

Privacy: everything that could name a person (post text, links, sources) is saved ONLY in the private research
repository: <store>/raw/<date>.jsonl and a readable list <store>/reports/<date>.md, with text scrubbed of handles,
e-mails and keys and Bluesky links in their DID form. The public side (--public, the distribution-log branch) gets
counts per source only, which the monthly impact report sums. When something notable appears (a news article, a
Hacker News story, or a social post with real reach) the run writes <public>/notable.txt with counts only; the
workflow opens one issue labelled `notable-mention` and the daily audit tells the founder.

Usage: mentions.py --store <research checkout>/mentions [--public <dir>] [--days N] [--only src,src] [--dry-run]
"""
import argparse, datetime as dt, html, json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'discovery'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))
import collect as C                                         # noqa: E402  (shared fetch, time and scrub helpers)

UA = 'TheEconomicNode-mentions/1.0 (+https://theeconomicnode.com)'
DOMAIN = 'theeconomicnode.com'
OWN_ORG = 'theeconomicnode'
DEFAULT_DAYS = 8                     # weekly run, one day of overlap (duplicates are dropped by id)
FIRST_RUN_DAYS = 60                  # no state yet: look back to the first publication once
MAX_PAGES = 40                       # news pages fetched per run to confirm a mention
NOTABLE_SOCIAL = 25                  # likes + reposts on one post
NOTABLE_HN_POINTS = 10
SNIPPET = 280

HANDLE_RE = re.compile(r'theeconomicnode', re.I)
LINK_RE = re.compile(r'theeconomicnode\.com', re.I)


class SkipSource(Exception):
    pass


def write(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def read_text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def read_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


# ---- what to look for ----------------------------------------------------------------------------------------------

def published_titles(root=ROOT):
    reg = read_json(os.path.join(root, 'studies.json'))
    return [s['title'] for s in reg['studies'] if s.get('published') and s.get('title')]


def norm(s):
    return re.sub(r'[^\w ]+', '', re.sub(r'\s+', ' ', (s or '').lower())).strip()


def matched(text, titles):
    """The term that makes this text a mention of us, or None."""
    t = text or ''
    if re.search(r'\b[Tt]he Economic Node\b', t):
        return 'The Economic Node'
    if HANDLE_RE.search(t):
        return 'theeconomicnode'
    n = norm(t)
    for title in titles:
        if len(norm(title)) >= 20 and norm(title) in n:
            return f'title: {title}'
    return None


def queries(titles):
    return ['"The Economic Node"', 'theeconomicnode'] + [f'"{t.rstrip("?.!")}"' for t in titles]


def item(source, url, when, text, term, linked, signals=None, kind=''):
    return {'id': f'{source}:{url}', 'source': source, 'url': url, 'date': when.strftime('%Y-%m-%d') if when else '',
            'term': term, 'linked': linked, 'kind': kind, 'signals': signals or {},
            'text': C.scrub(C.strip_html(text))[:SNIPPET]}


# ---- sources -------------------------------------------------------------------------------------------------------

def src_bluesky(since, now, titles, get=C.get):
    if not (os.environ.get('BLUESKY_HANDLE') and os.environ.get('BLUESKY_APP_PASSWORD')):
        raise SkipSource('no Bluesky login in this environment')
    service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
    req = urllib.request.Request(f'{service}/xrpc/com.atproto.server.createSession', method='POST',
                                 data=json.dumps({'identifier': os.environ['BLUESKY_HANDLE'].strip(),
                                                  'password': os.environ['BLUESKY_APP_PASSWORD'].strip()}).encode(),
                                 headers={'Content-Type': 'application/json', 'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=C.TIMEOUT) as r:
        sess = json.loads(r.read())
    out = []
    for q in queries(titles):
        d = get(f'{service}/xrpc/app.bsky.feed.searchPosts', {
            'q': q, 'sort': 'latest', 'limit': 100, 'since': since.strftime('%Y-%m-%dT%H:%M:%SZ')},
            {'Authorization': f'Bearer {sess["accessJwt"]}'})
        for p in d.get('posts', []):
            did = p['author']['did']
            if did == sess.get('did'):
                continue
            rec = p.get('record', {})
            term = matched(rec.get('text', '') + ' ' + json.dumps(rec.get('embed', {})), titles)
            if not term:
                continue
            linked = bool(LINK_RE.search(json.dumps(rec)) or LINK_RE.search(json.dumps(p.get('embed', {}))))
            out.append(item('bluesky', f'https://bsky.app/profile/{did}/post/{p["uri"].rsplit("/", 1)[1]}',
                            C.parse_time(rec.get('createdAt') or p.get('indexedAt')), rec.get('text', ''), term, linked,
                            {'likes': p.get('likeCount', 0), 'reposts': p.get('repostCount', 0),
                             'replies': p.get('replyCount', 0)}, 'post'))
        time.sleep(1)
    return out


def own_bluesky_did(get=C.get):
    """Our Bluesky DID (public lookup, no login), to recognise bridged copies of our own posts on Nostr."""
    try:
        handle = read_json(os.path.join(ROOT, 'site.json')).get('social', {}).get('bluesky', '')
        return get('https://bsky.social/xrpc/com.atproto.identity.resolveHandle', {'handle': handle})['did'] if handle else ''
    except Exception:
        return ''


def bridged_from_us(ev, own_ids):
    """A Nostr copy of one of our own posts made by a bridge (NIP-48 "proxy" tag pointing at our account)."""
    for t in ev.get('tags', []):
        if t[:1] == ['proxy'] and len(t) > 1 and any(i and i in t[1] for i in own_ids):
            return True
    return False


def own_nostr_pubkey():
    try:
        import platforms as P
        npub = read_json(os.path.join(ROOT, 'site.json')).get('social', {}).get('nostr_npub', '')
        return P.bech32_decode(npub, 'npub').hex() if npub else ''
    except Exception:
        return ''


def src_nostr(since, now, titles, query=None, own_ids_lookup=True):
    if query is None:
        try:
            import follows
        except Exception as e:                              # websockets/coincurve missing outside CI
            raise SkipSource(f'Nostr helpers unavailable ({type(e).__name__})')
        relays = (os.environ.get('NOSTR_SEARCH_RELAYS', '').strip() or follows.DEFAULT_SEARCH_RELAYS).split()
        query = lambda f: follows.query_relays(relays, f)[0]
    own = own_nostr_pubkey()
    own_ids = [OWN_ORG, own_bluesky_did() if own_ids_lookup else '']
    out = []
    for q in queries(titles):
        for ev in query([{'kinds': [1, 30023], 'search': q.strip('"'), 'since': int(since.timestamp()), 'limit': 100}]):
            if ev.get('pubkey') == own or bridged_from_us(ev, own_ids):
                continue
            text = ev.get('content', '')
            term = matched(text, titles)                     # relays without search support return anything
            if term:
                out.append(item('nostr', f'https://njump.me/{ev["id"]}', C.ts(ev['created_at']), text, term,
                                bool(LINK_RE.search(text)), {}, 'long-form' if ev.get('kind') == 30023 else 'note'))
    return out


def src_hn(since, now, titles, get=C.get):
    out = []
    for q in queries(titles):
        d = get('https://hn.algolia.com/api/v1/search', {
            'query': q, 'tags': '(story,comment)', 'hitsPerPage': 100,
            'numericFilters': f'created_at_i>{int(since.timestamp())}'})
        for h in d.get('hits', []):
            text = ' '.join(filter(None, [h.get('title'), h.get('url'), h.get('story_text'), h.get('comment_text')]))
            term = matched(text, titles)
            if not term:
                continue
            kind = 'story' if 'story' in (h.get('_tags') or []) else 'comment'
            out.append(item('hn', f'https://news.ycombinator.com/item?id={h["objectID"]}', C.ts(h['created_at_i']),
                            text, term, bool(LINK_RE.search(text)),
                            {'points': h.get('points') or 0, 'comments': h.get('num_comments') or 0}, kind))
    return out


def page_check(url, titles, get=C.get):
    """(term or None, linked) from the article page itself; (None, None) if it could not be read."""
    raw = get(url, headers={'Accept': 'text/html'}, as_json=False)[:3_000_000].decode('utf-8', 'replace')
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', raw, flags=re.S | re.I)
    linked = bool(re.search(r'href=["\'][^"\']*theeconomicnode\.com', raw, re.I))
    return matched(html.unescape(re.sub(r'<[^>]+>', ' ', body)), titles), linked


def gdelt_phrase(q):
    """GDELT phrase search takes words only: drop punctuation inside the quotes."""
    return '"' + ' '.join(re.sub(r'[^\w ]+', ' ', q.strip('"')).split()) + '"' if q.startswith('"') else q


def src_news(since, now, titles, get=C.get, pause=6):
    seen, out, pages, failed = set(), [], 0, []
    qs = queries(titles)
    for q in qs:
        d = None
        for attempt in range(2):
            try:
                raw = get('https://api.gdeltproject.org/api/v2/doc/doc', {
                    'query': gdelt_phrase(q), 'mode': 'artlist', 'format': 'json', 'maxrecords': 250,
                    'sort': 'datedesc', 'startdatetime': since.strftime('%Y%m%d%H%M%S'),
                    'enddatetime': now.strftime('%Y%m%d%H%M%S')}, as_json=False)
                raw = raw.decode('utf-8', 'replace').strip() if isinstance(raw, bytes) else (raw or '').strip()
                if not raw.startswith('{'):
                    raise RuntimeError(f'GDELT answered without JSON: {raw[:80]!r}')
                d = json.loads(raw)
                break
            except Exception as e:
                err = e
                time.sleep(pause * 2)                        # usually 429: GDELT wants one request per 5 seconds
        if d is None:
            failed.append(f'{type(err).__name__}')
            continue
        for a in d.get('articles', []):
            url = a.get('url', '')
            if not url or url in seen or DOMAIN in urllib.parse.urlparse(url).netloc:
                continue
            seen.add(url)
            when = None
            try:
                when = dt.datetime.strptime(a.get('seendate', ''), '%Y%m%dT%H%M%SZ').replace(tzinfo=dt.timezone.utc)
            except ValueError:
                pass
            term, linked = None, None
            if pages < MAX_PAGES:
                pages += 1
                try:
                    term, linked = page_check(url, titles, get)
                    if not term:
                        continue                             # GDELT matches case-insensitively: "the economic node"
                except Exception:
                    term, linked = f'query {q} (page not readable)', None
            else:
                term = f'query {q} (page not checked)'
            out.append(item('news', url, when, a.get('title', ''), term, linked,
                            {'site': a.get('domain', ''), 'language': a.get('language', '')}, 'article'))
        time.sleep(pause)
    if failed and len(failed) == len(qs):
        raise RuntimeError(f'every GDELT query failed ({failed[0]})')
    return out


def src_github(since, now, titles, get=C.get):
    tok = os.environ.get('GITHUB_TOKEN', '')
    if not tok:
        raise SkipSource('no GitHub token')
    out = []
    for q in ['"The Economic Node"', DOMAIN]:
        d = get('https://api.github.com/search/issues', {
            'q': f'{q} -org:{OWN_ORG} -user:{OWN_ORG} updated:>={since:%Y-%m-%d}', 'per_page': 100},
            {'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json'})
        for it in d.get('items', []):
            text = (it.get('title') or '') + ' ' + (it.get('body') or '')
            term = matched(text, titles)
            if term:
                out.append(item('github', it['html_url'], C.parse_time(it.get('created_at')), text, term,
                                bool(LINK_RE.search(text)), {'comments': it.get('comments', 0)},
                                'pull request' if it.get('pull_request') else 'issue'))
        time.sleep(2)
    return out


SOURCES = {'bluesky': src_bluesky, 'nostr': src_nostr, 'hn': src_hn, 'news': src_news, 'github': src_github}


# ---- run -----------------------------------------------------------------------------------------------------------

def notable(it):
    s = it['signals']
    if it['source'] == 'news':
        return not str(it['term']).startswith('query')       # a confirmed news mention
    if it['source'] == 'hn':
        return it['kind'] == 'story' or s.get('points', 0) >= NOTABLE_HN_POINTS
    return s.get('likes', 0) + s.get('reposts', 0) >= NOTABLE_SOCIAL


def load_state(store):
    p = os.path.join(store, 'state.json')
    return read_json(p) if os.path.isfile(p) else {'seen': [], 'last_run': None}


def run(store, public=None, days=None, only=None, dry_run=False, now=None, sources=None, titles=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    titles = published_titles() if titles is None else titles
    state = load_state(store)
    days = days or (DEFAULT_DAYS if state.get('last_run') else FIRST_RUN_DAYS)
    since = now - dt.timedelta(days=days)
    seen = set(state.get('seen', []))
    new, counts, errors = [], {}, {}
    for name, fn in (SOURCES if sources is None else sources).items():
        if only and name not in only:
            continue
        try:
            got = fn(since, now, titles)
        except SkipSource as e:
            counts[name] = {'skipped': str(e)}
            continue
        except Exception as e:
            errors[name] = type(e).__name__
            counts[name] = {'error': type(e).__name__}
            continue
        uniq = {}
        for it in got:
            if it['id'] not in seen:
                uniq.setdefault(it['id'], it)
        rows = list(uniq.values())
        new += rows
        counts[name] = {'new': len(rows), 'unlinked': sum(1 for r in rows if r['linked'] is False),
                        'linked': sum(1 for r in rows if r['linked'] is True),
                        'unknown': sum(1 for r in rows if r['linked'] is None)}
    for it in new:
        it['notable'] = notable(it)
    summary = {'date': now.strftime('%Y-%m-%d'), 'since': since.strftime('%Y-%m-%d'), 'sources': counts,
               'new': len(new), 'unlinked': sum(1 for r in new if r['linked'] is False),
               'notable': sum(1 for r in new if r['notable']),
               'notable_by_source': {s: sum(1 for r in new if r['notable'] and r['source'] == s)
                                     for s in sorted({r['source'] for r in new if r['notable']})}}
    if dry_run:
        return summary, new
    day = now.strftime('%Y-%m-%d')
    os.makedirs(os.path.join(store, 'raw'), exist_ok=True)
    os.makedirs(os.path.join(store, 'reports'), exist_ok=True)
    if new:
        with open(os.path.join(store, 'raw', f'{day}.jsonl'), 'a', encoding='utf-8') as f:
            for it in new:
                f.write(json.dumps(it, ensure_ascii=False) + '\n')
    write(os.path.join(store, 'reports', f'{day}.md'), report(summary, new))
    state = {'seen': sorted(seen | {it['id'] for it in new})[-20000:], 'last_run': now.isoformat(timespec='seconds')}
    write(os.path.join(store, 'state.json'), json.dumps(state, indent=1))
    if public:
        os.makedirs(public, exist_ok=True)
        write(os.path.join(public, f'{day}.json'), json.dumps(summary, indent=1))
        nt = os.path.join(public, 'notable.txt')
        if summary['notable']:
            by = ', '.join(f'{n} {SOURCE_NAMES.get(s, s)}' for s, n in summary['notable_by_source'].items())
            write(nt,
                f'The weekly mention check ({day}) found {summary["notable"]} notable mention(s) of The Economic Node: '
                f'{by}. {summary["unlinked"]} of this week\'s {summary["new"]} new mention(s) do not link to us. Where '
                'they are is kept privately, in this week\'s mention report. Nothing was sent to anyone; this is a '
                'report only.\n')
        elif os.path.exists(nt):
            os.remove(nt)
    return summary, new


SOURCE_NAMES = {'news': 'news article(s)', 'hn': 'Hacker News item(s)', 'bluesky': 'Bluesky post(s)',
                'nostr': 'Nostr note(s)', 'github': 'GitHub thread(s)'}


def report(summary, items):
    L = [f'# Mentions of The Economic Node, week to {summary["date"]}', '',
         f'Window: {summary["since"]} to {summary["date"]}. New mentions: {summary["new"]}; not linking to us: '
         f'{summary["unlinked"]}; notable: {summary["notable"]}. Report only: nothing is sent to anyone '
         '(tools/monitor/mentions.py in the public repository).', '']
    groups = [('Notable', [i for i in items if i['notable']]),
              ('Not linking to theeconomicnode.com', [i for i in items if not i['notable'] and i['linked'] is False]),
              ('Link not checked (page unreadable or over the page limit)',
               [i for i in items if not i['notable'] and i['linked'] is None]),
              ('Linking to us', [i for i in items if not i['notable'] and i['linked'] is True])]
    for head, rows in groups:
        L += [f'## {head} ({len(rows)})', '']
        for i in sorted(rows, key=lambda r: r['date'], reverse=True):
            sig = ', '.join(f'{k} {v}' for k, v in i['signals'].items() if v not in ('', 0))
            link = {True: 'links to us', False: 'no link', None: 'link unknown'}[i['linked']]
            L.append(f'- {i["date"]} {i["source"]} {i["kind"]}: {i["url"]} ({link}; matched {i["term"]}'
                     + (f'; {sig}' if sig else '') + ')')
            if i['text']:
                L.append(f'  > {i["text"]}')
        L += ['None.', ''] if not rows else ['']
    L += ['## Sources', ''] + [f'- {s}: {json.dumps(c)}' for s, c in summary['sources'].items()]
    return '\n'.join(L) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--store', required=True, help='<research checkout>/mentions (private)')
    ap.add_argument('--public', help='folder for counts only (distribution-log monitor/mentions)')
    ap.add_argument('--days', type=int)
    ap.add_argument('--only')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    summary, _ = run(a.store, a.public, a.days, set(a.only.split(',')) if a.only else None, a.dry_run)
    # The public log shows counts per source only, never text or links.
    lines = [f'Mention check {summary["date"]} (since {summary["since"]}): {summary["new"]} new, '
             f'{summary["unlinked"]} not linking, {summary["notable"]} notable.']
    lines += [f'- {s}: {", ".join(f"{k} {v}" for k, v in c.items())}' for s, c in summary['sources'].items()]
    print('\n'.join(lines))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f:
            f.write('\n'.join(lines) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
