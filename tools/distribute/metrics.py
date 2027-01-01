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
  X         /2/tweets public_metrics (needs the X secrets and X_ENABLED; X charges about $0.005 per post read, so each post
            is read once at 7 days old and kept in metrics/x-final.json; younger posts show no X numbers yet)
  Buffer    TikTok, Instagram, Threads, Facebook: the network's own numbers for each post through Buffer's Post Metrics
            (buffer_stats.py; the same BUFFER_API_KEY that posts; free; no new sign-in)
  YouTube   views, seconds watched and audience retention per video, and where views came from (yt_stats.py; needs the
            read-only YOUTUBE_ANALYTICS_REFRESH_TOKEN; without it the report says so)
Visits to the site from each post are on the public GoatCounter dashboard (campaign = post id), not here.

Reach scorecard (founder "All three", Dec 18, 2026): the founder adopted a new posting standard on Dec 18 with
1 post a day PROVISIONAL, "review against reach", judged by impressions, engagement rate, profile visits, link clicks
and readers reaching the research, not likes. scorecard() compares posts sent before and after the standard
(STANDARD_FROM), and, with GOATCOUNTER_API_TOKEN, site visitors arriving from each social platform in the last 7 days
and the 7 before. Profile visits are not in any free public API, so the report says so instead of guessing.

Fair comparisons (founder, Dec 30, 2026, outside loops audit SL-01): a missing number is never a zero; a post we withdrew is
left out; and posts are compared by their numbers at about one week old (prepare(), 'week1'), not by totals that grow with age.

What the numbers may be used for is in PLAYBOOK.md section 13: presentation and timing, never topics or findings.
"""
import argparse, asyncio, datetime as dt, glob, json, os, statistics, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import platforms as P
import yt_stats
import buffer_stats
import improve
import hooks

WINDOW_DAYS = 90
WEEK_FROM, WEEK_TO = 7, 14     # a one-week reading: the first report taken when the post was 7 to 14 days old
FIELDS = ('likes', 'reposts', 'replies', 'quotes', 'impressions')
STANDARD_FROM = dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)   # first slot under the Dec 18 posting standard
SOCIAL = ('Bluesky', 'X', 'Nostr', 'YouTube', 'Mastodon and the fediverse', 'TikTok', 'Instagram', 'Threads', 'Facebook')


def log(msg):
    print(msg, flush=True)


def opening_label(pid, platform):
    """{'opening': kind} from the post's first part in distribution/queue, or {} when the file is gone (the post is then left out
    of opening comparisons: unknown is never guessed)."""
    import tomllib
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'distribution', 'queue', pid, 'post.toml')
    try:
        d = tomllib.load(open(path, 'rb'))
        parts = (d.get('variants', {}).get(platform, {}) or {}).get('parts') or d.get('parts') or []
        t = parts[0].get('text', '') if parts else ''
        return {'opening': hooks.opening_kind(t), 'length': hooks.length_kind(t)} if parts else {}
    except (OSError, ValueError):
        return {}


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
            sent = max(when, dt.datetime.fromisoformat(rec.get('recorded_at') or when.isoformat()))   # late posts are younger
            r = {'post': pid, 'platform': fn[:-5], 'ids': rec['ids'], 'urls': rec.get('urls', []),
                 'labels': rec.get('labels', {}), 'kind': rec.get('kind'), 'scheduled': when, 'sent': sent}
            if 'opening' not in r['labels'] or 'length' not in r['labels']:      # sent before the label existed: read it from the queued post when it is still there
                r['labels'] = {**opening_label(pid, r['platform']), **r['labels']}
            if os.path.isfile(os.path.join(state, 'retracted', pid, fn)):     # deleted by us, or marked for deletion by hand
                r['removed'] = True
            out.append(r)
    return out


def prepare(recs, state, today):
    """Makes posts comparable. Drops the counts of withdrawn posts and of posts a platform gave no numbers for (missing is not
    zero), and adds r['week1']: the counts in the first report taken when the post was WEEK_FROM to WEEK_TO days old, from
    this run or an earlier saved one. A post with no report in that window has no week1 and is not compared."""
    readings = []
    for p in sorted(glob.glob(os.path.join(state, 'metrics', '20*.json'))):
        day = dt.date.fromisoformat(os.path.basename(p)[:10])
        if day < today:
            readings.append((day, {(o['platform'], o['ids'][0]): o.get('counts') for o in json.load(open(p))}))
    for r in recs:
        if r.get('removed') or not r.get('counts'):
            r.pop('counts', None)
        r.pop('week1', None)
        if r.get('removed'):
            continue
        key = (r['platform'], r['ids'][0])
        for day, counts in readings + [(today, {key: r.get('counts')})]:
            if WEEK_FROM <= (day - r['sent'].date()).days <= WEEK_TO and counts.get(key):
                r['week1'] = counts[key]
                break
    return recs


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
    """Events by id, or None when the relay did not answer (no answer is not zero)."""
    import websockets
    events, answered = {}, False
    try:
        async with websockets.connect(url, open_timeout=15, close_timeout=5) as ws:
            await ws.send(json.dumps(['REQ', 'm', {'kinds': [1, 6, 7], '#e': ids, 'limit': 5000}]))
            deadline = time.monotonic() + 20
            while time.monotonic() < deadline:
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=20))
                if msg[0] == 'EVENT':
                    events[msg[2]['id']] = msg[2]
                elif msg[0] in ('EOSE', 'CLOSED'):
                    answered = msg[0] == 'EOSE'
                    break
    except Exception as e:
        log(f'  nostr relay {url}: {type(e).__name__}: {e}')
    return events if answered or events else None


def nostr(recs):
    ours = {i for r in recs for i in r['ids']}

    async def run(ids):
        found = await asyncio.gather(*[_nostr_query(u, ids) for u in P.nostr_relays()])
        if all(f is None for f in found):
            return None
        merged = {}
        for f in found:
            merged.update(f or {})
        return merged

    for r in recs:
        ids = [i for i in r['ids'] if len(i) == 64]      # skip long-form article addresses (naddr)
        got = asyncio.run(run(ids)) if ids else None
        if got is None:
            continue
        evs = [e for e in got.values() if e['id'] not in ours]
        r['counts'] = {'likes': sum(e['kind'] == 7 for e in evs), 'reposts': sum(e['kind'] == 6 for e in evs),
                       'replies': sum(e['kind'] == 1 for e in evs)}


X_READ_AFTER_DAYS = 7      # an X post is read once, when it is this old, and its numbers are kept (founder, Dec 29, 2026)


def _x_cache_path():
    return os.path.join(P.STATE_DIR, 'metrics', 'x-final.json')


def x(recs, now=None, fetch=None):
    """X charges per post read ($0.005 on the pay-per-use plan, December 29, 2026), so each post is read ONCE, when it is at
    least X_READ_AFTER_DAYS old, and the counts are kept in <state>/metrics/x-final.json. Younger posts get no counts yet;
    kept ones cost nothing. Reading 90 days of posts every week would cost about 13 times more."""
    now = now or dt.datetime.now(dt.timezone.utc)
    path = _x_cache_path()
    cache = json.load(open(path)) if os.path.exists(path) else {}
    due = []
    for r in recs:
        key = f'{r["post"]}:{r["ids"][0]}'
        if cache.get(key):                              # an empty answer was never a reading, so it is asked again
            r['counts'] = cache[key]
        elif now - r.get('sent', r['scheduled']) >= dt.timedelta(days=X_READ_AFTER_DAYS):
            due.append((key, r))
    if due and fetch is None:
        import requests
        h = {'Authorization': f'Bearer {P.x_access_token()}'}

        def fetch(ids):
            return P._check(requests.get('https://api.x.com/2/tweets', headers=h, timeout=30,
                                         params={'ids': ','.join(ids[:100]), 'tweet.fields': 'public_metrics'})).json()
    for key, r in due:
        res = fetch(r['ids'])
        r['counts'] = _sum({'likes': m.get('like_count'), 'reposts': m.get('retweet_count'),
                            'replies': m.get('reply_count'), 'quotes': m.get('quote_count'),
                            'impressions': m.get('impression_count')}
                           for m in (t.get('public_metrics', {}) for t in res.get('data', [])))
        if r['counts']:
            cache[key] = r['counts']
    if due:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(cache, f, indent=1, sort_keys=True)
            f.write('\n')


COLLECT = {'bluesky': bluesky, 'mastodon': mastodon, 'nostr': nostr, 'x': x}


def interactions(c):
    return sum(c.get(k, 0) for k in ('likes', 'reposts', 'replies', 'quotes'))


def _med(vals):
    return f'{statistics.median(vals):g}' if vals else ''


def scorecard(recs, visits=None):
    """Markdown lines: before vs after the Dec 18 posting standard, per platform, plus posting cadence and site visits
    from social platforms. visits = {'this': {channel: n}, 'prev': {channel: n}} or None (token not set)."""
    got = [r for r in recs if r.get('week1')]
    L = ['## Reach scorecard: posts before and after the Dec 18 posting standard', '',
         'Founder Dec 18: 1 post a day is provisional, to be reviewed against reach (impressions, engagement rate, '
         'profile visits, link clicks, readers reaching the research), not likes. Medians per post. Engagement rate = '
         'interactions / impressions (X, TikTok, Instagram, Threads and Facebook report them, through Buffer for the last four; '
         'Bluesky, Nostr and Mastodon publish none). Every post is compared by its numbers at 7 to 14 days old. Withdrawn posts, '
         'posts still too young and posts with no numbers are left out, never counted as zero.', '',
         '| Platform | Sent | Withdrawn | No numbers | Compared at one week |', '|---|---|---|---|---|']
    for pl in sorted({r['platform'] for r in recs}):
        mine = [r for r in recs if r['platform'] == pl]
        gone = sum(1 for r in mine if r.get('removed'))
        none = sum(1 for r in mine if not r.get('removed') and not r.get('counts') and not r.get('yt'))
        L.append(f'| {pl} | {len(mine)} | {gone} | {none} | ' + ('see YouTube below' if pl == 'youtube' else str(sum(1 for r in mine if r.get('week1')))) + ' |')
    L += ['', '| Platform | Period | Posts | Median interactions | Median impressions or views | Engagement rate |',
         '|---|---|---|---|---|---|']
    for pl in sorted({r['platform'] for r in got}):
        for name, rows in (('before', [r for r in got if r['platform'] == pl and r['scheduled'] < STANDARD_FROM]),
                           ('after', [r for r in got if r['platform'] == pl and r['scheduled'] >= STANDARD_FROM])):
            if not rows:
                continue
            imp = [r['week1'].get('impressions') for r in rows if r['week1'].get('impressions') is not None]
            inter = [interactions(r['week1']) for r in rows]
            rate = (f'{100 * sum(interactions(r["week1"]) for r in rows if r["week1"].get("impressions")) / sum(imp):.1f}%'
                    if imp and sum(imp) else '')
            flag = '' if len(rows) >= 8 else ' (too few)'
            L.append(f'| {pl} | {name} | {len(rows)}{flag} | {_med(inter)} | {_med(imp)} | {rate} |')
    days = {}
    for r in recs:
        if r['scheduled'] >= STANDARD_FROM:
            days.setdefault(r['scheduled'].date(), set()).add(r['post'])
    if days:
        L += ['', f'Cadence since the standard: {sum(map(len, days.values()))} post(s) over {len(days)} day(s) with a post.']
    L += ['', '### Visitors to the site from social platforms (GoatCounter)', '']
    if visits is None:
        L.append('Not connected: GOATCOUNTER_API_TOKEN is not set for this workflow. Link clicks per post are on the '
                 'public GoatCounter dashboard (Campaigns).')
    else:
        L += ['| Platform | Last 7 days | 7 days before |', '|---|---|---|']
        for ch in SOCIAL:
            L.append(f'| {ch} | {visits["this"].get(ch, 0)} | {visits["prev"].get(ch, 0)} |')
    L += ['', 'Profile visits: no free public API reports them, so they are not here.', '']
    return L


def social_visits(env=os.environ, today=None):
    """Visitors by social channel for the last 7 days and the 7 before, or None without a token."""
    token = env.get('GOATCOUNTER_API_TOKEN', '').strip()
    if not token:
        return None
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'monitor'))
    import readers
    code = json.load(open(os.path.join(readers.ROOT, 'site.json'))).get('goatcounter') or 'theeconomicnode'
    today = today or dt.date.today()
    out = {}
    for key, start, end in (('this', today - dt.timedelta(days=7), today), ('prev', today - dt.timedelta(days=14), today - dt.timedelta(days=7))):
        gc = readers.goatcounter(code, token, start.isoformat(), end.isoformat())
        tally = {}
        for name, scheme, n in gc['refs']:
            ch = readers.channel(name, scheme)[0]
            tally[ch] = tally.get(ch, 0) + n
        out[key] = tally
    return out


def report(recs, today, visits=None, yt=None, buf=None):
    """yt: None when YouTube was not read (not connected), else yt_stats.collect()'s answer. buf: None when Buffer was not
    read, else buffer_stats.collect()'s answer."""
    got = [r for r in recs if r.get('counts')]
    tube = yt_stats.section([r for r in recs if r['platform'] == 'youtube'], yt, connected=yt is not None)
    tube += buffer_stats.section(recs, connected=buf is not None, extra=buf)
    tube += improve.recommendations(recs, visits)
    L = [f'# Distribution metrics, {today}', '',
         f'Public counts for posts sent in the last {WINDOW_DAYS} days, summed over each thread\'s parts. '
         'Interactions = likes + reposts + replies + quotes. Visits to the site from each post: the public GoatCounter '
         'dashboard, Campaigns (campaign = post id).', '',
         'Use: presentation and timing only (PLAYBOOK.md section 13). With fewer than 8 posts in a group, differences '
         'are noise.', '']
    if not got:
        return '\n'.join(L + ['No sent posts with counts yet.', ''] + tube) + '\n'
    L += scorecard(recs, visits)
    L += tube
    L += ['## By post', '', 'Totals so far, whatever the age of the post: not for comparing posts.', '', '| Post | Platform | Sent (UTC) | Likes | Reposts | Replies | Quotes | Impressions or views | Labels |',
          '|---|---|---|---|---|---|---|---|---|']
    for r in sorted(got, key=lambda r: (r['scheduled'], r['platform'])):
        c = r['counts']
        lab = ', '.join(f'{k}={v}' for k, v in sorted(r['labels'].items()))
        L.append(f'| [{r["post"]}]({r["urls"][0] if r["urls"] else ""}) | {r["platform"]} | '
                 f'{r["scheduled"]:%a %Y-%m-%d %H:%M} | ' + ' | '.join(str(c.get(k, '')) for k in FIELDS) + f' | {lab} |')
    L += ['', '## By label (interactions per post at one week old, within each platform)', '',
          '| Platform | Label | Value | Posts | Median | Mean |', '|---|---|---|---|---|---|']
    groups = {}
    for r in (r for r in got if r.get('week1')):
        for k, v in improve.group_labels(r['labels']) + [('hour_utc', f'{r["scheduled"]:%H}:00'), ('weekday', f'{r["scheduled"]:%a}')]:
            groups.setdefault((r['platform'], k, v), []).append(interactions(r['week1']))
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
        mine = [r for r in recs if r['platform'] == platform and not r.get('removed')]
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
    buf = None
    if not buffer_stats.configured():
        log('buffer: BUFFER_API_KEY missing; TikTok, Instagram, Threads and Facebook numbers skipped')
    else:
        mirrored = [r for r in recs if r['platform'] in buffer_stats.MIRRORS]
        try:
            buf = buffer_stats.collect(mirrored)
            if buf['asked'] and buf['failed'] == buf['asked']:
                log('buffer: FAILED every request (key revoked or Buffer down?)')
                ok = False
            late = buffer_stats.save_delivery(mirrored, a.state, dt.datetime.now(dt.timezone.utc))
            for r in late:
                log(f'buffer: {r["post"]} on {r["platform"]} was accepted but not delivered ({r["delivery"]["status"]})')
            log(f'buffer: numbers for {sum(1 for r in mirrored if r.get("buf", {}).get("metrics"))} of {len(mirrored)} post(s)')
        except Exception as e:
            log(f'buffer: FAILED {type(e).__name__}: {e}')
            buf = {'notes': [f'Buffer could not be read this week ({type(e).__name__}).']}
            ok = False
    yt = None
    tube = [r for r in recs if r['platform'] == 'youtube']
    if not yt_stats.configured():
        log('youtube: YOUTUBE_ANALYTICS_REFRESH_TOKEN (or the client id and secret) missing; skipped')
    elif tube:
        try:
            yt = yt_stats.collect(tube)
            log(f'youtube: numbers for {sum(1 for r in tube if r.get("yt"))} of {len(tube)} video(s)')
        except Exception as e:
            log(f'youtube: FAILED {type(e).__name__}: {e}')
            yt = {'sources': [], 'notes': [f'YouTube could not be read this week ({type(e).__name__}).']}
            ok = False
    else:
        yt = {'sources': [], 'notes': []}
    today = dt.date.today().isoformat()
    prepare(recs, a.state, dt.date.today())
    out = os.path.join(a.state, 'metrics')
    os.makedirs(out, exist_ok=True)
    snap = [{**{k: v for k, v in r.items() if k not in ('scheduled', 'sent')}, 'scheduled': r['scheduled'].isoformat(), 'sent': r['sent'].isoformat()} for r in recs]
    with open(os.path.join(out, f'{today}.json'), 'w') as f:
        json.dump(snap, f, indent=2)
        f.write('\n')
    try:
        visits = social_visits()
    except Exception as e:
        log(f'goatcounter: FAILED {type(e).__name__}: {e}')
        visits = None
    text = report(recs, today, visits, yt, buf)
    with open(os.path.join(out, 'REPORT.md'), 'w') as f:
        f.write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f:
            f.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
