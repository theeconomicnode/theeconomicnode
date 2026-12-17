#!/usr/bin/env python3
"""
podcast_health.py: daily health check of the podcast feed and its listings. Read-only; standard library only.

  python3 tools/monitor/podcast_health.py --state STATE_DIR

Checks:
  - the feed (/podcast/feed.xml) answers 200, parses, and has what Apple Podcasts and Spotify require: title,
    description with the AI-voice disclosure, cover image that loads, language, category, explicit flag, owner email
  - every item has a title, guid, date and an audio enclosure whose file loads with the length the feed states
  - every narration merged on main (media/<id>/episode.json for a published page) is in the feed
  - ingestion: every episode older than GRACE_DAYS is listed on Spotify (an episode published before one that is listed
    counts as listed: Spotify's embed page shows only the newest few) (site.json podcast.spotify_url, read from the
    show's public embed page) and, once the show is on Apple Podcasts (podcast.apple_url), in Apple's public lookup API
Alerts only on failure (founder decision, December 10, 2026): the run fails, and GitHub emails the repository owner,
when a problem is new, and again once a week while it lasts. A listing that can't be read at all (the platform
changed its page, or was down) is a problem only after CANT_READ_RUNS runs in a row. No YouTube Music.
State and the latest report: <state>/monitor/podcast/ on the distribution-log branch.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = json.load(open(os.path.join(ROOT, 'site.json')))
UA = 'TheEconomicNode-podcast-health/1.0 (+https://theeconomicnode.com)'
IT = '{http://www.itunes.com/dtds/podcast-1.0.dtd}'
GRACE_DAYS = 3
CANT_READ_RUNS = 3
REMIND_DAYS = 7


def fetch(url, method='GET', headers=None):
    """(status, final url, body text or '', headers). Network errors come back as status 0."""
    req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read().decode('utf-8', 'replace') if method == 'GET' else ''
            return r.status, r.geturl(), body, dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, url, '', {}
    except Exception as e:
        return 0, url, f'{type(e).__name__}: {e}', {}


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()


def spotify_titles(show_url, get=fetch):
    """Episode titles on the show's public embed page (its __NEXT_DATA__ JSON lists the episodes), or None."""
    m = re.search(r'/show/([A-Za-z0-9]+)', show_url or '')
    if not m:
        return None
    st, _, body, _ = get(f'https://open.spotify.com/embed/show/{m.group(1)}')
    if st != 200:
        return None
    titles = set()
    nd = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', body, re.S)
    if nd:
        try:
            def walk(x):
                if isinstance(x, dict):
                    if str(x.get('uri', '')).startswith('spotify:episode:') and x.get('title'):
                        titles.add(x['title'])
                    for v in x.values():
                        walk(v)
                elif isinstance(x, list):
                    for v in x:
                        walk(v)
            walk(json.loads(nd.group(1)))
        except ValueError:
            pass
    if not titles:   # fallback: title next to an episode uri anywhere in the page
        titles = {json.loads(f'"{t}"') for t in re.findall(r'"uri":"spotify:episode:[^"]+"[^{}]*?"title":"((?:[^"\\]|\\.)*)"', body)}
    return titles or None


def apple_titles(apple_url, get=fetch):
    m = re.search(r'id(\d+)', apple_url or '')
    if not m:
        return None
    st, _, body, _ = get(f'https://itunes.apple.com/lookup?id={m.group(1)}&entity=podcastEpisode&limit=200')
    try:
        res = json.loads(body).get('results', []) if st == 200 else None
    except ValueError:
        res = None
    if res is None:
        return None
    return {r.get('trackName') for r in res if r.get('wrapperType') == 'podcastEpisode'} or set()


def merged_episodes():
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'media'))
    import narration as N
    import make_media as M
    published = {s['path'] for s in N.sources()}
    return [e for e in M.episodes() if e['source'] in published]


def run(today, get=fetch, episodes=None):
    """(problems, cant_read, notes). problems and cant_read are {key: message}."""
    base = S['base_url']
    problems, cant, notes = {}, {}, []
    episodes = merged_episodes() if episodes is None else episodes
    pc = S.get('podcast') or {}
    st, _, body, _ = get(base + '/podcast/feed.xml')
    if st != 200:
        if not episodes:
            notes.append('No episodes merged yet, so no feed is expected.')
            return problems, cant, notes
        problems['feed-http'] = f'feed {base}/podcast/feed.xml: HTTP {st}'
        return problems, cant, notes
    try:
        ch = ET.fromstring(body).find('channel')
    except ET.ParseError as e:
        problems['feed-xml'] = f'feed does not parse: {e}'
        return problems, cant, notes
    need = {'title': ch.findtext('title'), 'description': ch.findtext('description'), 'language': ch.findtext('language'),
            'itunes:image': (ch.find(IT + 'image').get('href') if ch.find(IT + 'image') is not None else None),
            'itunes:category': ch.find(IT + 'category') is not None or None, 'itunes:explicit': ch.findtext(IT + 'explicit'),
            'itunes:owner email': ch.findtext(f'{IT}owner/{IT}email')}
    for k, v in need.items():
        if not v:
            problems[f'feed-{k}'] = f'feed channel lacks {k} (Apple Podcasts and Spotify require it)'
    if 'AI-generated voice' not in (ch.findtext('description') or ''):
        problems['feed-disclosure'] = 'feed description lacks the AI-voice disclosure (Apple rule 1.11)'
    if need['itunes:image']:
        st, *_ = get(need['itunes:image'], 'HEAD')
        if st != 200:
            problems['feed-cover'] = f'cover image {need["itunes:image"]}: HTTP {st}'
    items = ch.findall('item')
    guids = {}
    for it in items:
        title, guid, enc = it.findtext('title'), it.findtext('guid'), it.find('enclosure')
        key = guid or title or '?'
        guids[key] = it
        if not (title and guid and it.findtext('pubDate')):
            problems[f'item-fields-{key}'] = f'episode "{title}": title, guid or pubDate missing'
        if enc is None or not enc.get('url') or enc.get('type') != 'audio/mpeg':
            problems[f'item-enclosure-{key}'] = f'episode "{title}": no audio/mpeg enclosure'
            continue
        st, _, _, h = get(enc.get('url'), 'HEAD')
        size = h.get('Content-Length') or h.get('content-length')
        if st != 200:
            problems[f'item-audio-{key}'] = f'episode "{title}": audio {enc.get("url")} HTTP {st}'
        elif size and enc.get('length') and int(size) != int(enc.get('length')):
            problems[f'item-length-{key}'] = f'episode "{title}": audio is {size} bytes, feed says {enc.get("length")}'
    in_feed = {norm(it.findtext('title')) for it in items}
    for ep in episodes:
        if norm(ep['title']) not in in_feed and dt.date.fromisoformat(ep['date']) < today:
            problems[f'missing-{ep["id"]}'] = f'episode {ep["id"]} is merged but not in the feed (release not published or a check failed in pages.yml)'
    old = [it.findtext('title') for it in items if _age(it.findtext('pubDate'), today) > GRACE_DAYS]
    for name, url, lister in (('Spotify', pc.get('spotify_url'), spotify_titles), ('Apple Podcasts', pc.get('apple_url'), apple_titles)):
        if not url:
            notes.append(f'{name}: not listed yet (site.json podcast), not checked.')
            continue
        if not old:
            continue
        titles = lister(url, get)
        if titles is None:
            cant[name] = f'{name}: could not read the listing at {url}'
            continue
        listed = {norm(t) for t in titles}
        # Spotify's public embed page shows only the newest few episodes, so an older one missing there proves
        # nothing (Dec 17, 2026: all four were on the show page, two were not in the embed). Spotify reads the whole
        # feed each time, so an episode published before one that is listed was read too.
        newest_listed = None
        if name == 'Spotify':
            listed_dates = [_date(it.findtext('pubDate')) for it in items if norm(it.findtext('title')) in listed]
            listed_dates = [d for d in listed_dates if d]
            newest_listed = max(listed_dates) if listed_dates else None
        pub = {norm(it.findtext('title')): _date(it.findtext('pubDate')) for it in items}
        for t in old:
            if norm(t) not in listed:
                d = pub.get(norm(t))
                if newest_listed and d and d < newest_listed:
                    continue
                problems[f'{name}-{norm(t)}'] = f'{name}: episode "{t}" is in the feed for over {GRACE_DAYS} days but not listed'
    notes.append(f'{len(items)} episode(s) in the feed; {len(episodes)} merged.')
    return problems, cant, notes


def _date(rfc):
    try:
        from email.utils import parsedate_to_datetime
        return parsedate_to_datetime(rfc).date()
    except Exception:
        return None


def _age(rfc, today):
    try:
        from email.utils import parsedate_to_datetime
        return (today - parsedate_to_datetime(rfc).date()).days
    except Exception:
        return 0


def decide(problems, cant, state, today):
    """Updates the state and returns (alert lines, state). A problem alerts when new and every REMIND_DAYS while it
    lasts; an unreadable listing alerts after CANT_READ_RUNS runs in a row."""
    prev = state.get('problems', {})
    runs = state.get('cant_read_runs', {})
    runs = {k: runs.get(k, 0) + 1 for k in cant}
    for k, n in runs.items():
        if n >= CANT_READ_RUNS:
            problems[f'cant-{k}'] = f'{cant[k]} ({n} runs in a row)'
    alert, now = [], {}
    for k, msg in problems.items():
        p = prev.get(k, {'first': today.isoformat()})
        last = p.get('alerted')
        if not last or (today - dt.date.fromisoformat(last)).days >= REMIND_DAYS:
            alert.append(msg)
            p['alerted'] = today.isoformat()
        p['message'] = msg
        now[k] = p
    return alert, {'problems': now, 'cant_read_runs': runs, 'checked': today.isoformat()}


def main(argv, get=fetch, today=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    a = ap.parse_args(argv)
    today = today or dt.datetime.now(dt.timezone.utc).date()
    d = os.path.join(a.state, 'monitor', 'podcast')
    os.makedirs(d, exist_ok=True)
    sf = os.path.join(d, 'state.json')
    state = json.load(open(sf)) if os.path.isfile(sf) else {}
    problems, cant, notes = run(today, get)
    alert, state = decide(problems, cant, state, today)
    json.dump(state, open(sf, 'w'), indent=2)
    L = [f'# Podcast health, {today}', '', '**' + ('All checks passed' if not problems else f'{len(problems)} problem(s)') + '**', '']
    L += [f'- {m}' for m in problems.values()] + ([''] if problems else [])
    L += [f'- (could not read) {m}' for m in cant.values()] + [f'- {n}' for n in notes]
    text = '\n'.join(L) + '\n'
    open(os.path.join(d, 'latest.md'), 'w').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text)
    print(text)
    if alert:
        print('ALERT (new, or still open after a week):\n  ' + '\n  '.join(alert))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
