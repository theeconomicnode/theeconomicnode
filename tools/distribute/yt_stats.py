#!/usr/bin/env python3
"""
yt_stats.py: what viewers did with our YouTube videos, for the weekly metrics report (metrics.py).

Founder decision, December 29, 2026 ("Build all three YouTube fixes"): we make narrated videos and Shorts for every
study, and tools/reader_sim/NEWCOMER-WRITING.md says to read where viewers drop off, but no code read anything back
from YouTube. This module closes that loop inside the existing weekly report. It is not a dashboard.

What it reads, per video sent in the last 90 days (channel totals only; nothing about any viewer is stored):
  YouTube Data API       videos.list: public views, likes, comments, length
  YouTube Analytics API  reports: views, average seconds watched, average percentage watched;
                         audience retention (share still watching at each point of the video);
                         where views came from (search, suggested, Shorts feed, outside sites), channel-wide

Keys: YOUTUBE_CLIENT_ID and YOUTUBE_CLIENT_SECRET (the same app as uploads) and YOUTUBE_ANALYTICS_REFRESH_TOKEN, a
second, read-only authorisation (scopes youtube.readonly and yt-analytics.readonly; `youtube_auth.py --analytics`).
The upload token stays upload-only on purpose, so it is never used here. Without the read-only token the report says
"not connected" and nothing fails.

Impressions and click-through rate of thumbnails: asked for, and left out with a note if this API does not offer them
to our channel (they are always in YouTube Studio).

Use of the numbers: presentation and pacing of later videos only (PLAYBOOK.md section 13), never topics or findings.
"""
import datetime as dt, os, re

DATA = 'https://www.googleapis.com/youtube/v3/videos'
REPORTS = 'https://youtubeanalytics.googleapis.com/v2/reports'
TOKEN = 'https://oauth2.googleapis.com/token'
NEED = ('YOUTUBE_CLIENT_ID', 'YOUTUBE_CLIENT_SECRET', 'YOUTUBE_ANALYTICS_REFRESH_TOKEN')
POINTS = (0.25, 0.5, 0.75, 1.0)            # share of the video's length at which retention is reported
SOURCES = {'YT_SEARCH': 'YouTube search', 'RELATED_VIDEO': 'Suggested videos', 'SHORTS': 'Shorts feed',
           'SUBSCRIBER': 'Subscriptions and home', 'EXT_URL': 'Outside sites and apps', 'NO_LINK_OTHER': 'Direct or unknown',
           'YT_CHANNEL': 'Our channel page', 'PLAYLIST': 'Playlists', 'YT_OTHER_PAGE': 'Other YouTube pages',
           'NOTIFICATION': 'Notifications', 'END_SCREEN': 'End screens', 'HASHTAGS': 'Hashtag pages'}
TIMEOUT = 30


def configured(env=os.environ):
    return all(env.get(k, '').strip() for k in NEED)


def access_token(env=os.environ, post=None):
    post = post or _post
    return post(TOKEN, {'client_id': env['YOUTUBE_CLIENT_ID'].strip(), 'client_secret': env['YOUTUBE_CLIENT_SECRET'].strip(),
                        'refresh_token': env['YOUTUBE_ANALYTICS_REFRESH_TOKEN'].strip(),
                        'grant_type': 'refresh_token'})['access_token']


def _post(url, data):
    import requests
    r = requests.post(url, data=data, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()


def _get(url, params, tok):
    import requests
    r = requests.get(url, params=params, headers={'Authorization': f'Bearer {tok}'}, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()


def seconds(iso):
    """ISO 8601 video length ("PT1M5S") in seconds."""
    m = re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', iso or '')
    return sum(int(v or 0) * k for v, k in zip(m.groups(), (3600, 60, 1))) if m else 0


def rows(res):
    """An Analytics answer as a list of {column name: value}."""
    names = [h['name'] for h in res.get('columnHeaders', [])]
    return [dict(zip(names, r)) for r in res.get('rows', []) or []]


def at_points(curve, points=POINTS):
    """Share of viewers still watching at each point, from a retention curve [(share of length, watch ratio), ...].
    The nearest measured point at or before each wanted point is used; None when the curve is empty."""
    curve = sorted(curve)
    out = {}
    for p in points:
        got = [w for r, w in curve if r <= p + 1e-9]
        out[p] = got[-1] if got else None
    return out


def half_left(curve):
    """Share of the video's length at which fewer than half of its viewers were still watching, or None."""
    for r, w in sorted(curve):
        if w < 0.5:
            return r
    return None


def collect(recs, env=os.environ, get=None, token=None, today=None):
    """Adds r['yt'] to each YouTube record and returns {'sources': [(label, views)], 'notes': [..]}.
    A failed call for one part leaves that part out and adds a note; it never raises for a single video."""
    get = get or _get
    tok = token or access_token(env)
    today = today or dt.date.today()
    start, end = (today - dt.timedelta(days=90)).isoformat(), today.isoformat()
    by_id = {vid: r for r in recs for vid in r['ids'][:1]}
    ids = list(by_id)
    notes = []
    for r in recs:
        r['yt'] = {}
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        try:
            res = get(DATA, {'part': 'statistics,contentDetails', 'id': ','.join(chunk), 'maxResults': 50}, tok)
        except Exception as e:
            notes.append(f'Public view counts could not be read ({type(e).__name__}).')
            res = {}
        for it in res.get('items', []):
            s = it.get('statistics', {})
            by_id[it['id']]['yt'].update({'public_views': int(s.get('viewCount', 0)), 'likes': int(s.get('likeCount', 0)),
                                          'comments': int(s.get('commentCount', 0)),
                                          'length_s': seconds(it.get('contentDetails', {}).get('duration'))})
    base = {'ids': 'channel==MINE', 'startDate': start, 'endDate': end}
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        try:
            res = get(REPORTS, {**base, 'dimensions': 'video', 'filters': 'video==' + ','.join(chunk), 'maxResults': 200,
                                'sort': '-views', 'metrics': 'views,averageViewDuration,averageViewPercentage'}, tok)
        except Exception as e:
            notes.append(f'Seconds and percentage watched could not be read ({type(e).__name__}).')
            res = {}
        for row in rows(res):
            if row.get('video') in by_id:
                by_id[row['video']]['yt'].update({'views': row.get('views'), 'avg_seconds': row.get('averageViewDuration'),
                                                  'avg_percent': row.get('averageViewPercentage')})
        try:
            res = get(REPORTS, {**base, 'dimensions': 'video', 'filters': 'video==' + ','.join(chunk), 'maxResults': 200,
                                'metrics': 'videoThumbnailImpressions,videoThumbnailImpressionsClickRate'}, tok)
            for row in rows(res):
                if row.get('video') in by_id:
                    by_id[row['video']]['yt'].update({'impressions': row.get('videoThumbnailImpressions'),
                                                      'ctr': row.get('videoThumbnailImpressionsClickRate')})
        except Exception:
            if 'impressions' not in ' '.join(notes):
                notes.append('Thumbnail impressions and click-through rate are not offered to this report by the API; '
                             'they are in YouTube Studio.')
    failed = 0
    for vid, r in by_id.items():
        if not (r['yt'].get('views') or r['yt'].get('public_views')):
            continue                      # no views: YouTube has no curve to give
        try:
            res = get(REPORTS, {**base, 'dimensions': 'elapsedVideoTimeRatio', 'filters': f'video=={vid}',
                                'metrics': 'audienceWatchRatio'}, tok)
            curve = [(row['elapsedVideoTimeRatio'], row['audienceWatchRatio']) for row in rows(res)]
            if curve:
                r['yt']['retention'] = {str(p): w for p, w in at_points(curve).items()}
                r['yt']['half_left_at'] = half_left(curve)
        except Exception:
            failed += 1
    if failed:
        notes.append(f'Retention could not be read for {failed} video(s) this week (YouTube gives none for very few views).')
    sources = []
    try:
        res = get(REPORTS, {**base, 'dimensions': 'insightTrafficSourceType', 'metrics': 'views', 'sort': '-views'}, tok)
        sources = [(SOURCES.get(row['insightTrafficSourceType'], row['insightTrafficSourceType'].replace('_', ' ').capitalize()),
                    row['views']) for row in rows(res) if row.get('views')]
    except Exception as e:
        notes.append(f'Where views came from could not be read ({type(e).__name__}).')
    return {'sources': sources, 'notes': notes}


def _pct(v, already_percent=False):
    if v is None:
        return ''
    return f'{v:.0f}%' if already_percent else f'{v * 100:.0f}%'


def section(recs, extra=None, connected=True):
    """The report's YouTube section, as lines of markdown."""
    L = ['## YouTube: what viewers did', '']
    if not connected:
        return L + ['Not connected: YOUTUBE_ANALYTICS_REFRESH_TOKEN is not set for this workflow (distribution/SETUP.md, '
                    'YouTube, "Read-only numbers"). Until then this report has no YouTube views or retention.', '']
    extra = extra or {}
    got = [r for r in recs if r.get('yt')]
    if not got:
        L += ['No YouTube videos with numbers in the last 90 days.']
        for n in extra.get('notes', []):
            L += ['', n]
        return L + ['']
    L += ['Per video, last 90 days. "Still watching" is the share of a video\'s viewers still there at that point of its '
          'length; it can pass 100% early in a Short, because Shorts loop. "Half had left by" is the first point where '
          'fewer than half were still watching. Use: pacing and openings of later videos only. With few views a row is noise.', '',
          '| Video | Sent (UTC) | Length | Views | Avg watched | Avg % watched | Still watching at 25% | 50% | 75% | End | '
          'Half had left by | Shown (thumbnail) | Clicked |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in sorted(got, key=lambda r: r['scheduled']):
        y = r['yt']
        ret = y.get('retention', {})
        half = y.get('half_left_at')
        length = y.get('length_s') or 0
        half_txt = '' if 'retention' not in y else ('never' if half is None else
                                                    f'{half * 100:.0f}%' + (f' ({half * length:.0f} s)' if length else ''))
        avg_s = y.get('avg_seconds')
        L.append(f'| [{r["post"]}]({r["urls"][0] if r["urls"] else ""}) | {r["scheduled"]:%Y-%m-%d} | '
                 f'{length} s | {y.get("views", y.get("public_views", ""))} | {"" if avg_s is None else f"{avg_s:.0f} s"} | '
                 f'{_pct(y.get("avg_percent"), True)} | ' + ' | '.join(_pct(ret.get(str(p))) for p in POINTS)
                 + f' | {half_txt} | {y.get("impressions", "") if y.get("impressions") is not None else ""} | '
                 f'{_pct(y.get("ctr"), True) if y.get("ctr") is not None else ""} |')
    if extra.get('sources'):
        tot = sum(v for _, v in extra['sources']) or 1
        L += ['', '### Where views came from (whole channel, last 90 days)', '', '| Source | Views | Share |', '|---|---|---|']
        L += [f'| {k} | {v} | {v / tot * 100:.0f}% |' for k, v in extra['sources']]
    for n in extra.get('notes', []):
        L += ['', n]
    return L + ['']
