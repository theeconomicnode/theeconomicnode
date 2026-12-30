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
TO_COUNTS = {'reactions': 'likes', 'reposts': 'reposts', 'comments': 'replies', 'quotes': 'quotes'}   # 'likes' only if no 'reactions'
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
    parts = [f'p{i}: post(input: {{ id: {json.dumps(pid)} }}) {{ id status sentAt externalLink error {{ message }} metricsUpdatedAt metrics {{ type value unit }} }}'
             for i, pid in enumerate(ids)]
    return 'query { ' + ' '.join(parts) + ' }'


# Buffer PostStatus (API reference, checked December 30, 2026): draft, error, needs_approval, scheduled, sending, sent.
def delivery(p):
    """What happened to a post Buffer accepted: delivered, failed, waiting, or unknown (Buffer no longer has it, or sent no
    status). Accepting a post is not delivering it (outside audit, phase 4). Unknown is never treated as failed."""
    s = str(p.get('status') or '')
    out = {'state': {'sent': 'delivered', 'error': 'failed'}.get(s, 'waiting' if s else 'unknown'), 'status': s}
    if p.get('externalLink'):
        out['url'] = p['externalLink']
    if (p.get('error') or {}).get('message'):
        out['error'] = str(p['error']['message'])[:200]
    return out


def save_delivery(recs, state, now):
    """Writes each answer into the post's own sent record (posts/<id>/<platform>.json) under "delivery", beside the publisher's
    status, which is left alone: nothing here can cause a resend. "since" is when this state was first seen. Returns the
    records that failed, or still wait a day after their slot."""
    import datetime as dt
    bad = []
    for r in recs:
        d = r.get('delivery')
        if not d:
            continue
        path = os.path.join(state, 'posts', r['post'], r['platform'] + '.json')
        with open(path, encoding='utf-8') as f:
            rec = json.load(f)
        old = rec.get('delivery') or {}
        if d['state'] == 'unknown' and old.get('state') in ('delivered', 'failed'):
            continue      # Buffer dropped the post later: keep what it said
        if d['state'] == 'waiting' and now - r['scheduled'] < dt.timedelta(days=1):
            continue      # still on its way
        new = {**d, 'since': old['since'] if old.get('state') == d['state'] and old.get('since') else now.isoformat(timespec='seconds')}
        if new != old:
            rec['delivery'] = new
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(rec, f, indent=2)
                f.write('\n')
        if d['state'] in ('failed', 'waiting'):
            bad.append(r)
    return bad


def collect(recs, gql=None):
    """Adds r['buf'] = {'metrics': {type: value}, 'updated': iso or None} and r['counts'] to each mirrored record, and returns
    {'notes': [...]}. A post Buffer has no numbers for yet gets r['buf'] = {'metrics': {}, 'updated': None} and no counts."""
    gql = gql or _gql
    notes = []
    todo = [r for r in recs if r['platform'] in MIRRORS and r['ids']]
    failed = unreported = 0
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
            r['delivery'] = delivery(p)
            if not m:
                continue
            if not any(v for v in m.values()):
                r['buf']['unreported'] = True      # Buffer reads 0 for "not reported", so all zeros is not a measured zero
                unreported += 1
                continue
            c = {}
            for t, field in TO_COUNTS.items():
                if t in m:
                    c[field] = c.get(field, 0) + int(m[t])
            if 'reactions' not in m and 'likes' in m:      # Facebook's Like subcount is part of reactions: never add both
                c['likes'] = int(m['likes'])
            if m.get('impressions'):
                c['impressions'] = int(m['impressions'])    # plays ("views") stay separate: a different denominator
            if c:                                           # a post with only watch time has no interaction data
                r['counts'] = c
    if unreported:
        notes.append(f'{unreported} post(s) came back with every number 0; Buffer reads 0 for "not reported", so they are '
                     'left out of the comparisons instead of counted as no interest.')
    if todo and failed < len(todo):
        notes.append('Buffer passes on what each network reports once a day and stops 30 days after a post is sent. A '
                     'number a network did not report reads 0, so a 0 can mean "not reported".')
    return {'notes': notes, 'failed': failed, 'asked': len(todo)}


def _num(v):
    if v is None:
        return ''
    return f'{v:,.0f}' if float(v).is_integer() else f'{v:,.1f}'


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
            first = lambda *ts: next((g(t) for t in ts if m.get(t)), '')
            L.append(f'| [{r["post"]}]({r["urls"][0] if r["urls"] else ""}) | {r["platform"]} | {r["scheduled"]:%Y-%m-%d} | '
                     f'{first("views", "impressions")} | {g("reach")} | {first("reactions", "likes")} | {g("comments")} | '
                     f'{g("reposts")} | {g("saves")} | {g("shares")} | {g("averageTimeWatched")} |')
    asked = [r for r in recs if r['platform'] in MIRRORS and r.get('delivery')]
    if asked:
        n = lambda s: sum(r['delivery']['state'] == s for r in asked)
        L += ['', f'Delivery, as Buffer reports it for {len(asked)} post(s): {n("delivered")} delivered, {n("failed")} failed, '
                  f'{n("waiting")} not sent yet, {n("unknown")} unknown.']
        L += [f'- NOT DELIVERED: {r["post"]} on {r["platform"]} ({r["delivery"].get("error") or r["delivery"]["status"]})'
              for r in asked if r['delivery']['state'] == 'failed']
    for n in (extra or {}).get('notes', []):
        L += ['', n]
    return L + ['']
