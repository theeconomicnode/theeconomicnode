#!/usr/bin/env python3
"""
metrics.py: collects public engagement counts for posts sent in the last 90 days and writes a short report.

  python3 tools/distribute/metrics.py --state <dir>

Reads the sent records in <dir>/posts/ (the distribution-log branch), then writes <dir>/metrics/<date>.json and
<dir>/metrics/REPORT.md, and appends the report to the GitHub job summary when run in an Action.

Sources (all public counts; no personal data is stored, only totals):
  Bluesky   public AppView, app.bsky.feed.getPosts (no login)
  Mastodon  /api/v1/statuses/<id> on MASTODON_INSTANCE (no login)
  Nostr     reactions (kind 7), reposts (kind 6) and replies (kind 1) that tag our events, counted across relays
  X         /2/tweets public_metrics (needs the X secrets and X_ENABLED; X charges about $0.005 per post read)
Visits to the site from each post are on the public GoatCounter dashboard (campaign = post id), not here.

What the numbers may be used for is in PLAYBOOK.md section 13: presentation and timing, never topics or findings.
"""
import argparse, asyncio, datetime as dt, json, os, statistics, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import platforms as P

WINDOW_DAYS = 90
FIELDS = ('likes', 'reposts', 'replies', 'quotes', 'impressions')


def log(msg):
    print(msg, flush=True)


def load_records(state):
    out = []
    root = os.path.join(state, 'posts')
    if not os.path.isdir(root):
        return out
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=WINDOW_DAYS)
    for pid in sorted(os.listdir(root)):
        if pid.startswith('_'):
            continue
        for fn in sorted(os.listdir(os.path.join(root, pid))):
            with open(os.path.join(root, pid, fn)) as f:
                rec = json.load(f)
            if rec.get('status') not in ('posted', 'partial') or not rec.get('ids'):
                continue
            when = dt.datetime.fromisoformat(rec.get('scheduled') or rec['recorded_at'])
            if when < cutoff:
                continue
            out.append({'post': pid, 'platform': fn[:-5], 'ids': rec['ids'], 'urls': rec.get('urls', []),
                        'labels': rec.get('labels', {}), 'kind': rec.get('kind'), 'scheduled': when})
    return out


def _sum(rows):
    tot = {}
    for r in rows:
        for k, v in r.items():
            if v is not None:
                tot[k] = tot.get(k, 0) + v
    return tot


def bluesky(recs):
    import requests
    for r in recs:
        res = requests.get('https://public.api.bsky.app/xrpc/app.bsky.feed.getPosts', params={'uris': r['ids'][:25]},
                           timeout=30)
        P._check(res)
        r['counts'] = _sum({'likes': p.get('likeCount'), 'reposts': p.get('repostCount'),
                            'replies': p.get('replyCount'), 'quotes': p.get('quoteCount')} for p in res.json()['posts'])


def mastodon(recs):
    import requests
    base = os.environ.get('MASTODON_INSTANCE', '').strip().rstrip('/')
    if not base:
        raise RuntimeError('MASTODON_INSTANCE is not set')
    if not base.startswith('https://'):
        base = 'https://' + base
    for r in recs:
        rows = []
        for sid in r['ids']:
            st = P._check(requests.get(f'{base}/api/v1/statuses/{sid}', timeout=30)).json()
            rows.append({'likes': st.get('favourites_count'), 'reposts': st.get('reblogs_count'),
                         'replies': st.get('replies_count')})
        r['counts'] = _sum(rows)


async def _nostr_query(url, ids):
    import websockets
    events = {}
    try:
        async with websockets.connect(url, open_timeout=15, close_timeout=5) as ws:
            await ws.send(json.dumps(['REQ', 'm', {'kinds': [1, 6, 7], '#e': ids, 'limit': 5000}]))
            deadline = time.monotonic() + 20
            while time.monotonic() < deadline:
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=20))
                if msg[0] == 'EVENT':
                    events[msg[2]['id']] = msg[2]
                elif msg[0] in ('EOSE', 'CLOSED'):
                    break
    except Exception as e:
        log(f'  nostr relay {url}: {type(e).__name__}: {e}')
    return events


def nostr(recs):
    ours = {i for r in recs for i in r['ids']}

    async def run(ids):
        found = await asyncio.gather(*[_nostr_query(u, ids) for u in P.nostr_relays()])
        merged = {}
        for f in found:
            merged.update(f)
        return merged

    for r in recs:
        ids = [i for i in r['ids'] if len(i) == 64]      # skip long-form article addresses (naddr)
        evs = [e for e in asyncio.run(run(ids)).values() if e['id'] not in ours] if ids else []
        r['counts'] = {'likes': sum(e['kind'] == 7 for e in evs), 'reposts': sum(e['kind'] == 6 for e in evs),
                       'replies': sum(e['kind'] == 1 for e in evs)}


def x(recs):
    import requests
    h = {'Authorization': f'Bearer {P.x_access_token()}'}
    for r in recs:
        res = P._check(requests.get('https://api.x.com/2/tweets', headers=h, timeout=30,
                                    params={'ids': ','.join(r['ids'][:100]), 'tweet.fields': 'public_metrics'})).json()
        r['counts'] = _sum({'likes': m.get('like_count'), 'reposts': m.get('retweet_count'),
                            'replies': m.get('reply_count'), 'quotes': m.get('quote_count'),
                            'impressions': m.get('impression_count')}
                           for m in (t.get('public_metrics', {}) for t in res.get('data', [])))


COLLECT = {'bluesky': bluesky, 'mastodon': mastodon, 'nostr': nostr, 'x': x}


def interactions(c):
    return sum(c.get(k, 0) for k in ('likes', 'reposts', 'replies', 'quotes'))


def report(recs, today):
    got = [r for r in recs if 'counts' in r]
    L = [f'# Distribution metrics, {today}', '',
         f'Public counts for posts sent in the last {WINDOW_DAYS} days, summed over each thread\'s parts. '
         'Interactions = likes + reposts + replies + quotes. Visits to the site from each post: the public GoatCounter '
         'dashboard, Campaigns (campaign = post id).', '',
         'Use: presentation and timing only (PLAYBOOK.md section 13). With fewer than 8 posts in a group, differences '
         'are noise.', '']
    if not got:
        return '\n'.join(L + ['No sent posts with counts yet.']) + '\n'
    L += ['## By post', '', '| Post | Platform | Sent (UTC) | Likes | Reposts | Replies | Quotes | Impressions (X) | Labels |',
          '|---|---|---|---|---|---|---|---|---|']
    for r in sorted(got, key=lambda r: (r['scheduled'], r['platform'])):
        c = r['counts']
        lab = ', '.join(f'{k}={v}' for k, v in sorted(r['labels'].items()))
        L.append(f'| [{r["post"]}]({r["urls"][0] if r["urls"] else ""}) | {r["platform"]} | '
                 f'{r["scheduled"]:%a %Y-%m-%d %H:%M} | ' + ' | '.join(str(c.get(k, '')) for k in FIELDS) + f' | {lab} |')
    L += ['', '## By label (interactions per post, within each platform)', '',
          '| Platform | Label | Value | Posts | Median | Mean |', '|---|---|---|---|---|---|']
    groups = {}
    for r in got:
        for k, v in list(r['labels'].items()) + [('hour_utc', f'{r["scheduled"]:%H}:00'), ('weekday', f'{r["scheduled"]:%a}')]:
            groups.setdefault((r['platform'], k, v), []).append(interactions(r['counts']))
    for (pl, k, v), vals in sorted(groups.items()):
        flag = '' if len(vals) >= 8 else ' (too few)'
        L.append(f'| {pl} | {k} | {v} | {len(vals)}{flag} | {statistics.median(vals):g} | {statistics.mean(vals):.1f} |')
    return '\n'.join(L) + '\n'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    a = ap.parse_args(argv)
    P.STATE_DIR = a.state
    recs = load_records(a.state)
    log(f'{len(recs)} sent record(s) in the last {WINDOW_DAYS} days')
    ok = True
    for platform, fn in COLLECT.items():
        mine = [r for r in recs if r['platform'] == platform]
        if not mine:
            continue
        if platform == 'x' and not P.configured('x'):
            log('x: keys or X_ENABLED missing; skipped')
            continue
        try:
            fn(mine)
            log(f'{platform}: counts for {len(mine)} post(s)')
        except Exception as e:
            log(f'{platform}: FAILED {type(e).__name__}: {e}')
            ok = False
    today = dt.date.today().isoformat()
    out = os.path.join(a.state, 'metrics')
    os.makedirs(out, exist_ok=True)
    snap = [{**{k: v for k, v in r.items() if k != 'scheduled'}, 'scheduled': r['scheduled'].isoformat()} for r in recs]
    with open(os.path.join(out, f'{today}.json'), 'w') as f:
        json.dump(snap, f, indent=2)
        f.write('\n')
    text = report(recs, today)
    with open(os.path.join(out, 'REPORT.md'), 'w') as f:
        f.write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f:
            f.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
