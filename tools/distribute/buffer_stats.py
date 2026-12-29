#!/usr/bin/env python3
"""
buffer_stats.py: free numbers for TikTok, Instagram, Threads and Facebook posts, for the weekly metrics report.

Founder request, December 29, 2026 ("add free analytics for social feeds"). Those four platforms receive our posts through
Buffer (platforms.py, "Buffer: TikTok, Instagram, Threads, Facebook"), and the sent record of each holds the Buffer post id.
Buffer's public API returns the network's own numbers for a sent post (Buffer developer guide "Post Metrics",
https://developers.buffer.com/guides/post-metrics.md): reactions, comments, reposts, quotes, saves, shares, impressions,
reach, views and, for TikTok and Instagram Reels, average and total time watched. So no Meta app, no TikTok developer app and
no new sign-in are needed: the same BUFFER_API_KEY that posts is used, read-only in practice (queries only).

Limits that Buffer states (checked December 29, 2026):
  - metrics are available only with a personal API key (an app client cannot read them);
  - Buffer pulls them once a day, so a post sent today shows nothing for up to about 24 hours;
  - Buffer stops refreshing a post 30 days after it was sent, so the last weekly run inside those 30 days holds its final values;
  - a metric the network did not report reads 0, which can look like a real zero (the report says so);
  - Free plan: 1,000 requests per 30 days per channel; this module sends one request per 25 posts.

Nothing about any viewer is stored: totals per post only. Use: presentation and timing only (PLAYBOOK.md section 13).
"""
import json, os

MIRRORS = ('tiktok', 'instagram', 'threads', 'facebook')
API = 'https://api.buffer.com'
TIMEOUT = 30
CHUNK = 25
# Buffer metric type -> the field names the report already uses
TO_COUNTS = {'reactions': 'likes', 'likes': 'likes', 'reposts': 'reposts', 'comments': 'replies', 'quotes': 'quotes'}
WATCH = ('averageTimeWatched', 'totalTimeWatched')


def configured(env=os.environ):
    return bool(env.get('BUFFER_API_KEY', '').strip())


def _gql(query, env=os.environ):
    import requests
    r = requests.post(API, json={'query': query}, timeout=TIMEOUT,
                      headers={'Authorization': f'Bearer {env["BUFFER_API_KEY"].strip()}', 'Content-Type': 'application/json'})
    r.raise_for_status()
    body = r.json()
    if body.get('errors') and not body.get('data'):
        raise RuntimeError(f'Buffer API: {body["errors"]}'[:300])
    return body


def query_for(ids):
    """One request for up to CHUNK posts, each under its own alias."""
    parts = [f'p{i}: post(input: {{ id: {json.dumps(pid)} }}) {{ id metricsUpdatedAt metrics {{ type value unit }} }}'
             for i, pid in enumerate(ids)]
    return 'query { ' + ' '.join(parts) + ' }'


def collect(recs, gql=None):
    """Adds r['buf'] = {'metrics': {type: value}, 'updated': iso or None} and r['counts'] to each mirrored record, and returns
    {'notes': [...]}. A post Buffer has no numbers for yet gets r['buf'] = {'metrics': {}, 'updated': None} and no counts."""
    gql = gql or _gql
    notes = []
    todo = [r for r in recs if r['platform'] in MIRRORS and r['ids']]
    failed = 0
    for i in range(0, len(todo), CHUNK):
        chunk = todo[i:i + CHUNK]
        try:
            data = (gql(query_for([r['ids'][0] for r in chunk])).get('data')) or {}
        except Exception as e:
            failed += len(chunk)
            notes.append(f'Buffer numbers could not be read for {len(chunk)} post(s) ({type(e).__name__}).')
            continue
        for k, r in enumerate(chunk):
            p = data.get(f'p{k}') or {}
            m = {x['type']: x['value'] for x in (p.get('metrics') or []) if x.get('type') and x.get('value') is not None}
            r['buf'] = {'metrics': m, 'updated': p.get('metricsUpdatedAt')}
            if not m:
                continue
            c = {}
            for t, field in TO_COUNTS.items():
                if t in m:
                    c[field] = c.get(field, 0) + int(m[t])
            seen = m.get('impressions') or m.get('views')
            if seen:
                c['impressions'] = int(seen)
            r['counts'] = c
    if todo and failed < len(todo):
        notes.append('Buffer passes on what each network reports once a day and stops 30 days after a post is sent. A '
                     'number a network did not report reads 0, so a 0 can mean "not reported".')
    return {'notes': notes}


def _num(v, fmt='{:g}'):
    return '' if v is None else fmt.format(v)


def section(recs, connected=True, extra=None):
    """The report's section for the Buffer platforms, as lines of markdown."""
    L = ['## TikTok, Instagram, Threads, Facebook: what viewers did (from Buffer)', '']
    if not connected:
        return L + ['Not connected: BUFFER_API_KEY is not set for this workflow, so this report has no numbers for these '
                    'platforms.', '']
    got = [r for r in recs if r['platform'] in MIRRORS and r.get('buf', {}).get('metrics')]
    L += ['Per post, last 90 days, the numbers each network reports through Buffer. "Avg watched" is for video (TikTok, Instagram '
          'Reels). "Reach" is unique people; "Views" counts plays or views; they are not the same as X impressions. With few '
          'posts a row is noise.', '']
    if not got:
        L.append('No posts of these platforms have numbers yet (Buffer needs up to a day after a post goes out).')
    else:
        L += ['| Post | Platform | Sent (UTC) | Views | Reach | Reactions | Comments | Reposts | Saves | Shares | Avg watched (s) |',
              '|---|---|---|---|---|---|---|---|---|---|---|']
        for r in sorted(got, key=lambda r: (r['scheduled'], r['platform'])):
            m = r['buf']['metrics']
            g = lambda t: _num(m.get(t))
            L.append(f'| [{r["post"]}]({r["urls"][0] if r["urls"] else ""}) | {r["platform"]} | {r["scheduled"]:%Y-%m-%d} | '
                     f'{g("views") or g("impressions")} | {g("reach")} | {g("reactions") or g("likes")} | {g("comments")} | '
                     f'{g("reposts")} | {g("saves")} | {g("shares")} | {g("averageTimeWatched")} |')
    for n in (extra or {}).get('notes', []):
        L += ['', n]
    return L + ['']
