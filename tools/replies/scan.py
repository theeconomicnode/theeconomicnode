#!/usr/bin/env python3
"""
scan.py: step 1 of the reply desk agent (founder request, December 21, 2026).

Reads what other people sent TO our accounts on the channels that are free and need no founder hands:
  - Bluesky: replies, mentions and quote posts (app.bsky.notification.listNotifications, app password);
  - Nostr: kind-1 notes that tag our public key (relay REQ with a "#p" filter).
It writes one JSON line per incoming item to a PRIVATE store (the research repository, replies/inbox/<date>.jsonl).
It posts nothing, follows nothing, likes nothing, marks nothing as seen. Commenter handles are saved ONLY in that
private store; the public repository and the Actions log carry counts, never names (the log prints no handle or text).

Run (CI): python3 tools/replies/scan.py --store private/replies
Dry run:  python3 tools/replies/scan.py --store /tmp/replies --dry-run     (fetches and counts, saves nothing)

Not covered here, on purpose: X (reading is paid and restricted), Instagram, Threads, TikTok (their comment APIs need
an app we dropped) go in the spreadsheet's manual paste rows; YouTube comments need a channel sign-in (stage 2).
"""
import argparse, datetime as dt, json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))

UA = 'TheEconomicNode-replydesk/1.0 (+https://theeconomicnode.com)'
TIMEOUT = 30
FIRST_RUN_DAYS = 14          # no state yet: look back this far once
OVERLAP_DAYS = 2             # later runs re-read two days; ids already saved are dropped
MAX_PAGES = 10
REASONS = {'reply': 'reply', 'mention': 'mention', 'quote': 'quote'}
LINK_RE = re.compile(r'theeconomicnode\.com', re.I)


class SkipSource(Exception):
    pass


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def http_json(url, params=None, headers=None, body=None):
    if params:
        url += ('&' if '?' in url else '?') + urllib.parse.urlencode(params, doseq=True)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method='POST' if data else 'GET',
                                 headers={'User-Agent': UA, 'Accept-Encoding': 'identity',
                                          **({'Content-Type': 'application/json'} if data else {}), **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read())


def parse_time(s):
    s = (s or '').strip().replace('Z', '+00:00')
    for fmt in ('%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%S.%f%z'):
        try:
            return dt.datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def rec(platform, kind, when, handle, display, link, text, our_text, our_link, linked, uid, signals=None):
    return {'id': f'{platform}:{uid}', 'platform': platform, 'kind': kind, 'date': iso(when) if when else '',
            'who': handle, 'display': display, 'link': link, 'text': text, 'our_note': our_text, 'our_link': our_link,
            'we_linked': linked, 'signals': signals or {}}


# ---- Bluesky -------------------------------------------------------------------------------------------------------

def post_link(uri, handle_or_did):
    return f'https://bsky.app/profile/{handle_or_did}/post/{uri.rsplit("/", 1)[1]}'


def src_bluesky(since, get=http_json, env=None):
    env = env if env is not None else os.environ
    if not (env.get('BLUESKY_HANDLE') and env.get('BLUESKY_APP_PASSWORD')):
        raise SkipSource('no Bluesky login in this environment')
    service = (env.get('BLUESKY_SERVICE') or '').strip() or 'https://bsky.social'
    sess = get(f'{service}/xrpc/com.atproto.server.createSession',
               body={'identifier': env['BLUESKY_HANDLE'].strip(), 'password': env['BLUESKY_APP_PASSWORD'].strip()})
    auth = {'Authorization': f'Bearer {sess["accessJwt"]}'}
    own_did = sess.get('did', '')
    notes, cursor = [], None
    for _ in range(MAX_PAGES):
        params = {'limit': 100, 'reasons': list(REASONS)}
        if cursor:
            params['cursor'] = cursor
        page = get(f'{service}/xrpc/app.bsky.notification.listNotifications', params, auth)
        stop = False
        for n in page.get('notifications', []):
            when = parse_time(n.get('record', {}).get('createdAt') or n.get('indexedAt'))
            if when and when < since:
                stop = True
                continue
            if n.get('reason') in REASONS and n['author']['did'] != own_did:
                notes.append(n)
        cursor = page.get('cursor')
        if stop or not cursor:
            break
    # the note of ours each item answers: the parent of a reply, the quoted post of a quote, none for a bare mention
    wanted = {}
    for n in notes:
        r = n.get('record', {})
        if n['reason'] == 'reply':
            wanted[n['uri']] = (r.get('reply') or {}).get('parent', {}).get('uri', '')
        elif n['reason'] == 'quote':
            wanted[n['uri']] = (r.get('embed') or {}).get('record', {}).get('uri', '') or \
                               (r.get('embed') or {}).get('record', {}).get('record', {}).get('uri', '')
    uris = sorted({u for u in wanted.values() if u})
    ours = {}
    for i in range(0, len(uris), 25):
        for p in get(f'{service}/xrpc/app.bsky.feed.getPosts', {'uris': uris[i:i + 25]}, auth).get('posts', []):
            ours[p['uri']] = p
    out = []
    for n in notes:
        r, a = n.get('record', {}), n['author']
        parent = ours.get(wanted.get(n['uri'], ''))
        ptext = (parent or {}).get('record', {}).get('text', '')
        # a reply can be to someone else's post in a thread we are in: keep it, but say it is not our note
        not_ours = bool(parent) and parent['author']['did'] != own_did
        out.append(rec('bluesky', n['reason'] + ('-in-thread' if not_ours else ''),
                       parse_time(r.get('createdAt') or n.get('indexedAt')), '@' + a.get('handle', a['did']),
                       a.get('displayName', ''), post_link(n['uri'], a.get('handle', a['did'])), r.get('text', ''),
                       ptext, post_link(parent['uri'], parent['author'].get('handle', parent['author']['did'])) if parent else '',
                       bool(LINK_RE.search(json.dumps((parent or {}).get('record', {})))), n['uri'],
                       {'likes': n.get('likeCount', 0)}))
    return out


# ---- Nostr ---------------------------------------------------------------------------------------------------------

def own_pubkey():
    import platforms as P
    with open(os.path.join(ROOT, 'site.json')) as f:
        npub = json.load(f).get('social', {}).get('nostr_npub', '')
    if not npub:
        raise SkipSource('no npub in site.json')
    return P.bech32_decode(npub, 'npub').hex()


def npub_of(pubkey_hex):
    import platforms as P
    return P.bech32_encode('npub', bytes.fromhex(pubkey_hex))


def src_nostr(since, query=None, relays=None, own=None):
    if query is None:
        try:
            import follows, platforms as P
        except Exception as e:
            raise SkipSource(f'Nostr helpers unavailable ({type(e).__name__})')
        rl = relays or P.nostr_relays()
        query = lambda f: follows.query_relays(rl, f)[0]
    own = own or own_pubkey()
    evs = query([{'kinds': [1], '#p': [own], 'since': int(since.timestamp()), 'limit': 200}])
    evs = [e for e in evs if e.get('pubkey') != own]
    # bridged copies of Bluesky replies carry a "proxy" tag: the Bluesky scan already has them
    evs = [e for e in evs if not any(t[:1] == ['proxy'] for t in e.get('tags', []))]
    parent_ids = sorted({[t for t in e['tags'] if t[:1] == ['e']][-1][1] for e in evs if any(t[:1] == ['e'] for t in e.get('tags', []))})
    parents = {p['id']: p for p in (query([{'ids': parent_ids[:100]}]) if parent_ids else [])}
    names = {}
    for p in query([{'kinds': [0], 'authors': sorted({e['pubkey'] for e in evs})[:100]}]) if evs else []:
        try:
            m = json.loads(p.get('content') or '{}')
            if p['pubkey'] not in names or p['created_at'] > names[p['pubkey']][0]:
                names[p['pubkey']] = (p['created_at'], m.get('name') or m.get('display_name') or '')
        except ValueError:
            pass
    out = []
    for e in evs:
        etags = [t[1] for t in e.get('tags', []) if t[:1] == ['e'] and len(t) > 1]
        par = parents.get(etags[-1]) if etags else None
        mine = bool(par) and par.get('pubkey') == own
        kind = 'reply' if etags else 'mention'
        if etags and par and not mine:
            kind = 'reply-in-thread'
        out.append(rec('nostr', kind, dt.datetime.fromtimestamp(e['created_at'], dt.timezone.utc), npub_of(e['pubkey']),
                       names.get(e['pubkey'], (0, ''))[1], f'https://njump.me/{e["id"]}', e.get('content', ''),
                       (par or {}).get('content', ''), f'https://njump.me/{par["id"]}' if par else '',
                       bool(LINK_RE.search((par or {}).get('content', ''))), e['id']))
    return out


# ---- YouTube (needs YOUTUBE_API_KEY: a free, read-only key; public comments need no channel sign-in) ----------------

def src_youtube(since, get=http_json, env=None):
    env = env if env is not None else os.environ
    key = (env.get('YOUTUBE_API_KEY') or '').strip()
    if not key:
        raise SkipSource('no YOUTUBE_API_KEY (free read-only key, not set yet)')
    with open(os.path.join(ROOT, 'site.json')) as f:
        handle = json.load(f).get('social', {}).get('youtube', '')
    api = 'https://www.googleapis.com/youtube/v3'
    ch = get(f'{api}/channels', {'part': 'id', 'forHandle': '@' + handle, 'key': key}).get('items', [])
    if not ch:
        raise SkipSource('YouTube channel not found')
    cid = ch[0]['id']
    threads, token = [], None
    for _ in range(MAX_PAGES):
        params = {'part': 'snippet', 'allThreadsRelatedToChannelId': cid, 'order': 'time', 'maxResults': 100, 'key': key}
        if token:
            params['pageToken'] = token
        page = get(f'{api}/commentThreads', params)
        stop = False
        for t in page.get('items', []):
            sn = t['snippet']['topLevelComment']['snippet']
            when = parse_time(sn.get('publishedAt'))
            if when and when < since:
                stop = True
                continue
            if sn.get('authorChannelId', {}).get('value') != cid:
                threads.append((t, sn))
        token = page.get('nextPageToken')
        if stop or not token:
            break
    vids = sorted({sn.get('videoId', '') for _, sn in threads if sn.get('videoId')})
    titles = {}
    for i in range(0, len(vids), 50):
        for v in get(f'{api}/videos', {'part': 'snippet', 'id': ','.join(vids[i:i + 50]), 'key': key}).get('items', []):
            titles[v['id']] = v['snippet']['title']
    out = []
    for t, sn in threads:
        v = sn.get('videoId', '')
        out.append(rec('youtube', 'comment', parse_time(sn.get('publishedAt')), sn.get('authorDisplayName', ''),
                       sn.get('authorDisplayName', ''), f'https://www.youtube.com/watch?v={v}&lc={t["snippet"]["topLevelComment"]["id"]}',
                       sn.get('textOriginal') or sn.get('textDisplay', ''), titles.get(v, ''), f'https://www.youtube.com/watch?v={v}',
                       False, t['id'], {'likes': sn.get('likeCount', 0), 'replies': t['snippet'].get('totalReplyCount', 0)}))
    return out


# ---- X (OFF unless X_REPLIES_ENABLED=true and X_BEARER_TOKEN is set: reads are paid per post returned) ---------------

def src_x(since, get=http_json, env=None):
    env = env if env is not None else os.environ
    if (env.get('X_REPLIES_ENABLED') or '').strip().lower() != 'true':
        raise SkipSource('X reading is paid per post and switched off (X_REPLIES_ENABLED)')
    tok = (env.get('X_BEARER_TOKEN') or '').strip()
    if not tok:
        raise SkipSource('no X_BEARER_TOKEN')
    auth = {'Authorization': f'Bearer {tok}'}
    with open(os.path.join(ROOT, 'site.json')) as f:
        handle = json.load(f).get('social', {}).get('x', '')
    uid = get(f'https://api.x.com/2/users/by/username/{handle}', None, auth)['data']['id']
    d = get(f'https://api.x.com/2/users/{uid}/mentions', {
        'max_results': 100, 'start_time': iso(since), 'tweet.fields': 'created_at,conversation_id,referenced_tweets,public_metrics',
        'expansions': 'author_id,referenced_tweets.id', 'user.fields': 'username,name'}, auth)
    users = {u['id']: u for u in d.get('includes', {}).get('users', [])}
    refs = {t['id']: t for t in d.get('includes', {}).get('tweets', [])}
    out = []
    for t in d.get('data', []):
        if t['author_id'] == uid:
            continue
        u = users.get(t['author_id'], {})
        par = next((refs.get(r['id']) for r in t.get('referenced_tweets', []) if r['type'] == 'replied_to'), None)
        mine = bool(par) and par.get('author_id') == uid
        kind = ('reply' if mine else 'reply-in-thread') if par else 'mention'
        out.append(rec('x', kind, parse_time(t.get('created_at')), '@' + u.get('username', t['author_id']), u.get('name', ''),
                       f'https://x.com/{u.get("username", "i")}/status/{t["id"]}', t.get('text', ''), (par or {}).get('text', ''),
                       f'https://x.com/i/status/{par["id"]}' if par else '', bool(LINK_RE.search((par or {}).get('text', ''))), t['id'],
                       {k: v for k, v in t.get('public_metrics', {}).items() if k in ('like_count', 'reply_count')}))
    return out


# ---- manual paste: platforms with no read route (Instagram, Threads, TikTok, X when off) -----------------------------

def src_manual(store, since=None):
    """Items the founder pasted (via the reply desk thread) into <store>/manual/*.jsonl, one JSON object per line with
    platform, link, text and optionally who, our_note, our_link, date. They get an id from the link, so a re-paste is dropped."""
    out, d = [], os.path.join(store, 'manual')
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith('.jsonl'):
            continue
        with open(os.path.join(d, name)) as f:
            for line in f:
                if not line.strip():
                    continue
                m = json.loads(line)
                when = parse_time(m.get('date', '')) or dt.datetime.strptime(name[:10], '%Y-%m-%d').replace(tzinfo=dt.timezone.utc)
                out.append(rec(m.get('platform', 'other'), 'pasted', when, m.get('who', ''), '', m.get('link', ''), m.get('text', ''),
                               m.get('our_note', ''), m.get('our_link', ''), False, m.get('link') or m.get('text', '')[:60],
                               {'manual': True}))
    return out


# ---- run -----------------------------------------------------------------------------------------------------------

def load_state(store):
    try:
        with open(os.path.join(store, 'state.json')) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {'seen': {}, 'last_run': ''}


def run(store, dry_run=False, now=None, sources=None):
    """Each channel keeps its own clock: it moves only when that channel was actually read, so a channel that is off
    (X, YouTube without a key) or a partial run (--only-manual) never makes another channel skip a day."""
    now = now or now_utc()
    state = load_state(store)
    clock = state.setdefault('clock', {})
    sources = sources or {'bluesky': src_bluesky, 'nostr': src_nostr, 'youtube': src_youtube, 'x': src_x,
                          'manual': lambda since: src_manual(store)}
    items, skipped, counts = [], {}, {}
    for name, fn in sources.items():
        since = (parse_time(clock[name]) - dt.timedelta(days=OVERLAP_DAYS)) if clock.get(name) \
            else now - dt.timedelta(days=FIRST_RUN_DAYS)
        try:
            got = fn(since)
        except SkipSource as e:
            skipped[name] = str(e)
            continue
        except Exception as e:                       # a failing channel never hides the others; say which and why
            skipped[name] = f'failed: {type(e).__name__}'
            continue
        new = [i for i in got if i['id'] not in state['seen']]
        counts[name] = {'found': len(got), 'new': len(new)}
        items += new
        clock[name] = iso(now)
    items.sort(key=lambda i: i['date'])
    print(f'Reply scan {iso(now)}: ' + '; '.join(f'{k} {v["new"]} new of {v["found"]}' for k, v in counts.items())
          + ('; not scanned: ' + ', '.join(f'{k} ({v})' for k, v in skipped.items()) if skipped else ''))
    if not dry_run:
        os.makedirs(os.path.join(store, 'inbox'), exist_ok=True)
        if items:
            with open(os.path.join(store, 'inbox', now.strftime('%Y-%m-%d') + '.jsonl'), 'a') as f:
                for i in items:
                    f.write(json.dumps(i, ensure_ascii=False) + '\n')
        for i in items:
            state['seen'][i['id']] = i['date']
        state.setdefault('skipped', {}).update({k: v for k, v in skipped.items()})
        for k in counts:
            state['skipped'].pop(k, None)
        with open(os.path.join(store, 'state.json'), 'w') as f:
            json.dump(state, f, indent=1, sort_keys=True)
    return items, counts, skipped


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('--store', required=True)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--only-manual', action='store_true', help='read only the pasted items in <store>/manual (no network, no logins)')
    a = ap.parse_args(argv)
    items, counts, skipped = run(a.store, a.dry_run, sources={'manual': lambda since: src_manual(a.store)} if a.only_manual else None)
    return 0


if __name__ == '__main__':
    sys.exit(main())
