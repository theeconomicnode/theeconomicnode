#!/usr/bin/env python3
"""
readers.py: which channels bring readers and subscribers, organised under the five six-month priorities, plus the
footprint metrics reported at 8 studies. Standard library only. Called by impact.py for the monthly report; can run alone:

  python3 tools/monitor/readers.py --state STATE_DIR [--since 2027-01-01] [--until 2027-01-31]

Founder decisions, December 10, 2026 (brand and marketing review): judge channels by what they bring (new readers,
returning readers, subscribers), not by activity; organise the monthly report under five priorities; define a small
"footprint" now and report it when 8 studies are published.

Sources, read only, aggregates only (never an email address, an account or a person):
  - GoatCounter (GOATCOUNTER_API_TOKEN, a read-only API token; site.json "goatcounter"): visitors by referrer and by
    campaign (our posts carry ?ref=<platform> when LINK_TAGGING is on), and visitors per page. Without the token, the
    public visitor counter (no key) gives the month's visitors for the site and per page, but not channels.
  - Buttondown (BUTTONDOWN_API_KEY, already used by the digest): new subscribers by the channel recorded at signup (the
    site's forms send utm_source and the page in utm_campaign), active subscribers, unsubscribes, and subscribers who
    opened or clicked an email in the month.
  - The impact report's own results (citations, Zenodo downloads, reuse, mentions) and the repository (corrections,
    protocols), passed in by impact.py.
A source without its key is reported as "not connected", never guessed.

New and returning readers. GoatCounter keeps no visitor identity (that is why we use it), so one reader cannot be
followed across visits. The split is therefore by channel: "follower channels" are routes used by people who already
follow us (the newsletter, feed readers and podcast apps, direct visits); "discovery channels" are routes by which
people find us (search, social posts, data and code sites, scholarly indexes, AI answer engines, other sites). Social
posts reach followers as well as new people, so they count as discovery here; the report says so. Returning readers
are measured directly only for email: subscribers who opened or clicked an email in the month.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'TheEconomicNode-readers/1.0 (+https://theeconomicnode.com)'

# (channel, kind, patterns matched against a GoatCounter referrer or campaign name, lower case). First match wins, so
# specific Google hosts (Scholar, Gemini, Colab, Gmail) come before the search engines.
CHANNELS = [
    ('Newsletter (email)', 'follower', r'buttondown|^e?mail|newsletter|digest|mail\.google|outlook\.|proton\.me|fastmail'),
    ('Feed readers and podcast apps', 'follower',
     r'^rss$|^feed|feedly|inoreader|newsblur|feedbin|theoldreader|netnewswire|spotify|podcasts\.apple|^podcast|fountain|'
     r'overcast|pocketcasts|podcastindex|podcastaddict|antennapod|castbox'),
    ('Direct (typed, bookmarked or unknown)', 'follower', r'^$|^\(no referrer\)$|^direct$|^\(unknown\)$'),
    ('Bluesky', 'discovery', r'bsky|bluesky'),
    ('X', 'discovery', r'^x$|^x\.com|twitter|^t\.co'),
    ('Nostr', 'discovery', r'nostr|primal\.net|njump|snort\.social|iris\.to|damus|coracle|yakihonne|habla\.news|highlighter'),
    ('YouTube', 'discovery', r'youtube|youtu\.be'),
    ('TikTok', 'discovery', r'tiktok'),
    ('Instagram', 'discovery', r'instagram|^ig$'),
    ('Threads', 'discovery', r'^threads$|threads\.(net|com)'),
    ('Facebook', 'discovery', r'facebook|^fb$|fb\.com'),
    ('Mastodon and the fediverse', 'discovery', r'mastodon|fediverse|bridgy|fosstodon|hachyderm|econtwitter'),
    ('AI answer engines', 'discovery', r'chatgpt|openai|perplexity|claude\.ai|gemini|copilot|you\.com|phind'),
    ('Data and code sites', 'discovery', r'kaggle|huggingface|zenodo|github|colab|figshare|datacite|osf\.io'),
    ('Scholarly indexes', 'discovery', r'scholar|openalex|semanticscholar|researchgate|ssrn|repec|econpapers|arxiv|crossref'),
    ('Search engines', 'discovery',
     r'google|bing|duckduckgo|ecosia|search\.brave|yahoo|kagi|yandex|baidu|qwant|startpage'),
    ('Community sites', 'discovery', r'reddit|news\.ycombinator|hacker ?news|lobste\.rs|stacker\.news|substack'),
]
OTHER = ('Other sites', 'discovery')

PRIORITIES = [
    ('1. Recognition of the research identity', 'Do people come to us by name and come back?'),
    ('2. Connected reading', 'Do readers go from one finding to the research around it?'),
    ('3. Which channels bring new and returning readers', 'Judge each channel by the readers and subscribers it brings.'),
    ('4. External citation and dataset reuse', 'Do others use the work without being asked?'),
    ('5. A record of quality and independence', 'Is the record of checks, corrections and challenges growing?'),
]

# The footprint (founder decision, December 10, 2026): a small fixed set, reported when 8 studies are
# published (milestones.py opens the task) and in every monthly report until then. Cumulative values are since launch.
FOOTPRINT = [
    ('readers', 'Monthly readers', 'GoatCounter visitors in the month'),
    ('discovery_share', 'Share of readers from discovery channels', 'visitors arriving by search, posts, data sites, '
     'scholarly indexes, AI answers or other sites, as a share of all visitors in the month'),
    ('channels_bringing', 'Channels that bring readers', 'channels with at least 5% of the month\'s visitors'),
    ('subscribers', 'Email subscribers', 'active Buttondown subscribers at the end of the month'),
    ('email_returning', 'Returning email readers', 'subscribers who opened or clicked an email in the month'),
    ('citations', 'Citations of study DOIs', 'citing works found in OpenAlex, cumulative'),
    ('downloads', 'Dataset downloads', 'Zenodo downloads across studies, cumulative'),
    ('reuse', 'Credited reuse and outside mentions', 'GitHub references, classified reuse, sites and works mentioning us'),
]


def channel(name, scheme=''):
    """(channel, kind) for a GoatCounter referrer or campaign name."""
    n = (name or '').strip().lower()
    n = re.sub(r'^https?://', '', n)
    n = re.sub(r'^www\.', '', n)
    for ch, kind, pat in CHANNELS:
        if re.search(pat, n):
            return ch, kind
    return OTHER


def http(url, headers=None):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json', **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


# ---- GoatCounter ----------------------------------------------------------------------------------------------------

def goatcounter(code, token, since, until, get=http):
    """{'refs': [(name, scheme, visitors)], 'pages': [(path, visitors)], 'total': n}."""
    base = f'https://{code}.goatcounter.com/api/v0'
    h = {'Authorization': f'Bearer {token}'}
    q = {'start': since, 'end': until}
    refs, offset = [], 0
    while True:
        r = get(f'{base}/stats/toprefs?' + urllib.parse.urlencode({**q, 'limit': 100, 'offset': offset}), h)
        rows = r.get('stats') or []
        refs += [(x.get('name') or '', x.get('ref_scheme') or '', int(x.get('count') or 0)) for x in rows]
        if not r.get('more') or not rows or offset > 2000:
            break
        offset += len(rows)
    pages = get(f'{base}/stats/hits?' + urllib.parse.urlencode({**q, 'limit': 100}), h)
    total = get(f'{base}/stats/total?' + urllib.parse.urlencode(q), h)
    try:   # countries only (GoatCounter keeps no finer location); a failure here never loses the rest of the month
        loc = get(f'{base}/stats/locations?' + urllib.parse.urlencode({**q, 'limit': 100}), h)
        countries = [(x.get('name') or x.get('id') or 'unknown', int(x.get('count') or 0)) for x in loc.get('stats') or []]
    except Exception:
        countries = None
    return {'refs': refs, 'pages': [(x.get('path'), int(x.get('count') or 0)) for x in pages.get('hits') or []],
            'total': int(total.get('total') or 0), 'countries': countries}


def goatcounter_public(code, since, until, paths, get=None):
    """Without an API token: GoatCounter's public visitor counter (the "Allow adding visitor counts on your website"
    setting, already on in GoatCounter). It gives visitors per page and for the whole site in a date range,
    but no referrers, so channels stay unmeasured. {'public': True, 'refs': [], 'pages': [(path, n)], 'total': n}."""
    def fetch(path):
        url = (f'https://{code}.goatcounter.com/counter/{urllib.parse.quote(path, safe="")}.json?'
               + urllib.parse.urlencode({'start': since, 'end': until}))
        try:
            r = (get or http)(url)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 0
            raise
        return int(re.sub(r'\D', '', str(r.get('count', ''))) or 0)
    return {'public': True, 'refs': [], 'pages': [(p, fetch(p)) for p in paths], 'total': fetch('TOTAL')}


def published_pages(root=ROOT):
    """Every published study and methods note: [{'path', 'title', 'kind'}]."""
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    out = [{'path': f'/research/{s["slug"]}/', 'title': s['title'], 'kind': s.get('kind') or 'study'}
           for s in reg['studies'] if s.get('published') and s.get('slug')]
    d = os.path.join(root, 'content', 'methods-notes')
    for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if fn.endswith('.html'):
            head = open(os.path.join(d, fn), encoding='utf-8').read(4000)
            m = re.search(r'<!--\s*(\{.*?\})\s*-->', head, re.S)
            meta = json.loads(m.group(1)) if m else {}
            if meta.get('path') and meta.get('title') and not meta.get('draft'):
                out.append({'path': meta['path'], 'title': meta['title'], 'kind': 'methods-note'})
    return out


def public_paths(root=ROOT):
    """The home page, the research register and every published study and methods note."""
    return ['/', '/research/'] + [it['path'] for it in published_pages(root)]


def by_channel(refs, total):
    """{channel: {'kind', 'visitors'}}; visitors without a referrer row count as direct."""
    out = {}
    for name, scheme, n in refs:
        ch, kind = channel(name, scheme)
        out.setdefault(ch, {'kind': kind, 'visitors': 0})['visitors'] += n
    known = sum(v['visitors'] for v in out.values())
    if total > known:
        d = 'Direct (typed, bookmarked or unknown)'
        out.setdefault(d, {'kind': 'follower', 'visitors': 0})['visitors'] += total - known
    return out


# ---- Buttondown -----------------------------------------------------------------------------------------------------

def buttondown(key, since, until, get=http):
    """Aggregates only: {'new': {channel: n}, 'new_pages': {page: n}, 'active': n, 'unsubscribed': n,
    'returning': n (opened or clicked in the window), 'clicked': n}."""
    h = {'Authorization': f'Token {key}'}

    def pages(params):
        page, seen = 1, 0
        while page < 200:
            r = get('https://api.buttondown.com/v1/subscribers?' + urllib.parse.urlencode({**params, 'page': page}, doseq=True), h)
            rows = r.get('results') or []
            yield from rows
            seen += len(rows)
            if not rows or ('next' in r and not r['next']) or ('count' in r and seen >= int(r['count'] or 0)):
                return
            page += 1

    new, new_pages = {}, {}
    for s in pages({'type': ['regular'], 'date__start': since, 'date__end': until}):
        src = s.get('utm_source') or ''
        if not src and s.get('referrer_url'):
            host = urllib.parse.urlparse(s['referrer_url']).hostname or ''
            src = '' if host.endswith('theeconomicnode.com') else host
        ch = channel(src)[0] if src else 'Our site (no outside referrer recorded)'
        new[ch] = new.get(ch, 0) + 1
        pg = s.get('utm_campaign') or (urllib.parse.urlparse(s.get('referrer_url') or '').path or 'unknown')
        new_pages[pg] = new_pages.get(pg, 0) + 1
    active = returning = clicked = 0
    for s in pages({'type': ['regular']}):
        active += 1
        o = (s.get('last_open_date') or '')[:10] >= since
        c = (s.get('last_click_date') or '')[:10] >= since
        returning += o or c
        clicked += c
    unsub = sum(1 for s in pages({'type': ['unsubscribed']}) if since <= (s.get('unsubscription_date') or '')[:10] <= until)
    return {'new': new, 'new_pages': new_pages, 'active': active, 'unsubscribed': unsub, 'returning': returning, 'clicked': clicked}


def emails(key, since, until, get=http):
    """Per-email results for emails sent in the window, from Buttondown's own analytics (aggregates only):
    [{'date', 'recipients', 'deliveries', 'opens', 'clicks', 'unsubscriptions'}]. Buttondown overwrites each
    subscriber's last open and click date, so these are the numbers that cannot be rebuilt later."""
    h = {'Authorization': f'Token {key}'}
    out, page = [], 1
    while page < 50:
        r = get('https://api.buttondown.com/v1/emails?' + urllib.parse.urlencode({'status': 'sent', 'page': page}), h)
        rows = r.get('results') or []
        for e in rows:
            day = (e.get('publish_date') or e.get('creation_date') or '')[:10]
            if not (since <= day <= until) or not e.get('id'):
                continue
            a = get(f'https://api.buttondown.com/v1/emails/{urllib.parse.quote(str(e["id"]))}/analytics', h)
            out.append({'date': day, **{k: int(a.get(k) or 0) for k in
                                        ('recipients', 'deliveries', 'opens', 'clicks', 'unsubscriptions')}})
        if not rows or not r.get('next'):
            break
        page += 1
    return sorted(out, key=lambda x: x['date'])


def email_rates(mails):
    """Totals over the month's emails: opens and clicks as a share of deliveries."""
    d = sum(m['deliveries'] for m in mails)
    o, c = sum(m['opens'] for m in mails), sum(m['clicks'] for m in mails)
    return {'emails': len(mails), 'deliveries': d, 'opens': o, 'clicks': c,
            'open_rate': round(o / d, 4) if d else None, 'click_rate': round(c / d, 4) if d else None}


def signup_places(new_pages):
    """New subscribers by where on a study page they signed up: the box inside the article (the form's utm_campaign
    ends in #mid), the box at the end of the article, or any other page. Counts only."""
    out = {'mid': 0, 'end': 0, 'other': 0}
    for pg, n in (new_pages or {}).items():
        pg = str(pg)
        out['mid' if pg.startswith('/research/') and pg.endswith('#mid') else 'end' if pg.startswith('/research/') else 'other'] += n
    return out


def return_and_signup(gc, bd, mails):
    """The "Return and sign-up" lines (return, sign-up and trust audit, founder approval December 20, 2026): simulated
    readers cannot judge how many people sign up or come back, so these real counts do. Each line says "not connected"
    where its source is missing; nothing is estimated."""
    L = ['#### Return and sign-up', '',
         'Measured, never simulated: a simulation cannot tell how many readers sign up or come back.', '']
    if bd:
        sp = signup_places(bd.get('new_pages'))
        L += [f'- New subscribers by place: box inside a study article (removed December 26, 2026, counts only older sign-ups) {sp["mid"]}, box at the end of a study article {sp["end"]}, '
              f'other pages {sp["other"]}',
              f'- Came back by email: {bd["returning"]} of {bd["active"]} subscribers opened or clicked this month ({pct(bd["returning"], bd["active"])})']
    else:
        L += ['- New subscribers by place and readers who came back by email: not connected (Buttondown)']
    for m in mails or []:
        L.append(f'- Email of {m["date"]}: delivered {m["deliveries"]}, opened {m["opens"]} ({pct(m["opens"], m["deliveries"])}), '
                 f'clicked {m["clicks"]} ({pct(m["clicks"], m["deliveries"])})')
    guesses = sorted((str(p), n) for p, n in ((gc or {}).get('pages') or []) if str(p or '').lstrip('/').startswith('guess-'))
    if guesses:
        L.append('- Guess taps (a count per question and answer, nothing about the reader): '
                 + '; '.join(f'{p.lstrip("/")} {n}' for p, n in guesses))
    return L + ['']


# ---- The report -----------------------------------------------------------------------------------------------------

def pct(a, b):
    return f'{100 * a / b:.0f}%' if b else 'n/a'


def footprint(gc, bd, impact):
    """{key: value or None}; None means the source is not connected."""
    F = dict.fromkeys(k for k, _, _ in FOOTPRINT)
    if gc and gc.get('public'):
        F['readers'] = gc['total']
    elif gc:
        ch = by_channel(gc['refs'], gc['total'])
        tot = sum(v['visitors'] for v in ch.values())
        F['readers'] = tot
        F['discovery_share'] = pct(sum(v['visitors'] for v in ch.values() if v['kind'] == 'discovery'), tot)
        F['channels_bringing'] = sum(1 for v in ch.values() if tot and v['visitors'] / tot >= 0.05)
    if bd:
        F['subscribers'], F['email_returning'] = bd['active'], bd['returning']
    if impact is not None:
        F['citations'] = len(impact.get('citations', []))
        F['downloads'] = sum(int(r[2] or 0) for r in impact.get('stats', []))
        F['reuse'] = (len(impact.get('credited', [])) + len(impact.get('mentions', []))
                      + sum(1 for r in impact.get('classified', []) if r[0] == 'reuse of a chart, dataset or method'))
    return F


def report(gc, bd, impact, repo, month, errors=(), mails=None):
    """Markdown lines. gc/bd are None when not connected; impact is impact.run()'s result; repo holds counts read from
    the repository (published, relations, corrections, protocols, challenges)."""
    impact = impact or {}
    L = ['## Readers by channel, under the five priorities', '',
         'Founder decision, December 10, 2026: judge channels by the readers and subscribers they bring, not by activity. '
         'Counts, not targets: nothing here changes what we research or conclude (PLAYBOOK.md section 13). No new marketing '
         'automation is built until 8 studies are published; this section is how we learn what works first.', '']
    public = bool(gc and gc.get('public'))
    gc_note = None if gc else ('GoatCounter could not be read (public visitor counter off, or no goatcounter code in '
                               'site.json).')
    ch_note = (None if gc and not public else 'Visitors by channel need a GoatCounter API token (secret '
               'GOATCOUNTER_API_TOKEN, distribution/SETUP.md section 7, step 5): the public counter gives visitor totals '
               'per page, not where visitors came from.')
    bd_note = None if bd else 'Buttondown is not connected for reports (BUTTONDOWN_API_KEY).'
    ch = by_channel(gc['refs'], gc['total']) if gc and not public else {}
    tot = gc['total'] if public else sum(v['visitors'] for v in ch.values())
    pages = dict(gc['pages']) if gc else {}

    # 1. Recognition
    L += [f'### {PRIORITIES[0][0]}', '', PRIORITIES[0][1], '']
    if public:
        L += [f'- Visitors this month: {tot} (GoatCounter public counter)']
    elif gc:
        d = ch.get('Direct (typed, bookmarked or unknown)', {}).get('visitors', 0)
        L += [f'- Visitors this month: {tot}', f'- Direct visits (typed, bookmarked or unknown): {d} ({pct(d, tot)})']
        if gc.get('countries'):
            top = sorted(gc['countries'], key=lambda x: -x[1])[:10]
            L += ['- Top countries: ' + ', '.join(f'{c} {n} ({pct(n, tot)})' for c, n in top)]
    else:
        L += [f'- {gc_note}']
    L += [f'- Mentions of theeconomicnode.com without a DOI citation: {len(impact.get("mentions", []))}',
          f'- GitHub repositories referencing us: {len(impact.get("credited", []))}',
          '- Whether AI answer engines cite us: the monthly sample in monitor/ai-answers/.', '']

    # 2. Connected reading
    L += [f'### {PRIORITIES[1][0]}', '', PRIORITIES[1][1], '']
    if gc:
        study = {p: n for p, n in pages.items() if p and p.startswith('/research/') and p.count('/') == 3}
        L += [f'- Visitors to the research register (/research/): {pages.get("/research/", 0)}',
              f'- Publication pages read this month: {len(study)}; visitors across them: {sum(study.values())}']
    else:
        L += [f'- {gc_note}']
    L += [f'- Declared relations between published studies: {repo.get("relations", 0)}',
          f'- Signups from a study page\'s "Get the next finding" box: '
          + (str(sum(n for p, n in bd['new_pages'].items() if str(p).startswith('/research/'))) if bd else 'n/a'), '']

    # 3. Channels
    L += [f'### {PRIORITIES[2][0]}', '', PRIORITIES[2][1] + ' Follower channels are routes used by people who already '
          'follow us; discovery channels are routes by which people find us. GoatCounter keeps no visitor identity, so '
          'this split is by channel, and social posts (which also reach followers) count as discovery.', '']
    gch = gc and not public
    if gch or bd:
        new = bd['new'] if bd else {}
        names = sorted(set(ch) | set(new), key=lambda c: (-ch.get(c, {}).get('visitors', 0), c))
        L += ['| Channel | Kind | Visitors | Share | New subscribers |', '|---|---|---:|---:|---:|']
        for c in names:
            v = ch.get(c, {}).get('visitors', 0)
            kind = ch.get(c, {}).get('kind') or dict((x[0], x[1]) for x in CHANNELS).get(c, '')
            L.append(f'| {c} | {kind} | {v if gch else "n/a"} | {pct(v, tot) if gch else "n/a"} | {new.get(c, 0) if bd else "n/a"} |')
        L.append('')
        if gch:
            disc = sum(v['visitors'] for v in ch.values() if v['kind'] == 'discovery')
            L += [f'- Discovery channels: {disc} visitors ({pct(disc, tot)}); follower channels: {tot - disc} ({pct(tot - disc, tot)})']
        if bd:
            L += [f'- Email: {bd["active"]} active subscribers; {sum(bd["new"].values())} new and {bd["unsubscribed"]} '
                  f'unsubscribed this month; returning email readers (opened or clicked this month): '
                  f'{bd["returning"]}, of whom {bd["clicked"]} clicked through']
        if mails is not None:
            er = email_rates(mails)
            L += [f'- Emails sent this month: {er["emails"]}; delivered {er["deliveries"]}, opened {er["opens"]} '
                  f'({pct(er["opens"], er["deliveries"])}), clicked {er["clicks"]} ({pct(er["clicks"], er["deliveries"])}), '
                  'as Buttondown counts them (opens are approximate: some mail apps block or pre-load images)']
    for n in (gc_note, ch_note, bd_note):
        if n:
            L.append(f'- {n}')
    L.append('')
    L += return_and_signup(gc if gch else None, bd, mails)

    # 4. Citation and reuse
    dl = sum(int(r[2] or 0) for r in impact.get('stats', []))
    data_visits = ch.get('Data and code sites', {}).get('visitors', 0)
    L += [f'### {PRIORITIES[3][0]}', '', PRIORITIES[3][1], '',
          f'- Citations of study DOIs found: {len(impact.get("citations", []))}',
          f'- Zenodo downloads (all studies): {dl}',
          f'- Visitors sent by data and code sites (Kaggle, Hugging Face, Zenodo, GitHub): {data_visits if gc and not public else "n/a (needs the API token)"}',
          f'- Credited reuse found: {len(impact.get("credited", [])) + sum(1 for r in impact.get("classified", []) if r[0] == "reuse of a chart, dataset or method")}',
          f'- Uncredited reuse of our dataset files on GitHub: {len(impact.get("uncredited", []))}', '']

    # 5. Quality and independence
    L += [f'### {PRIORITIES[4][0]}', '', PRIORITIES[4][1], '',
          f'- Published studies: {repo.get("published", 0)}',
          f'- With a timestamped protocol: {repo.get("protocols", 0)}',
          f'- Corrections documented: {repo.get("corrections", 0)}',
          f'- Challenges opened by readers this window: {len(impact.get("challenges", []))}', '']

    # Footprint
    F = footprint(gc, bd, impact if impact else None)
    n = repo.get('published', 0)
    L += ['## Footprint (reported at 8 studies)', '',
          f'The measurable footprint the founder will review when 8 studies are published ({n} now). '
          'Defined December 10, 2026; the definitions do not change once reported. "not connected" means the source has no key '
          'or, for the channel measures, that only GoatCounter\'s public counter is available.', '',
          '| Measure | This month | Definition |', '|---|---:|---|']
    for k, label, defn in FOOTPRINT:
        v = F.get(k)
        L.append(f'| {label} | {"not connected" if v is None else v} | {defn} |')
    L.append('')
    if errors:
        L += [f'- Could not read: {e}' for e in errors] + ['']
    return L


def repo_counts(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    pub = [s for s in reg.get('studies', []) if s.get('published')]
    rel = protos = fixes = 0
    for s in pub:
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        sj = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
        rel += len(sj.get('related') or [])
        proto = (sj.get('protocol') or {}).get('file')
        protos += bool(proto and os.path.isfile(os.path.join(root, 'studies', s['slug'], proto + '.ots')))
        fixes += sum(1 for c in sj.get('changelog') or [] if c.get('type') == 'correction')
    return {'published': len(pub), 'relations': rel, 'protocols': protos,
            'corrections': len(reg.get('corrections') or []) + fixes}


def snapshot(gc, bd, mails, impact, repo, since, until, errors=()):
    """The month's audience record as data (founder, December 16, 2026: kept monthly from now on because it cannot be
    rebuilt later). Aggregates only: no addresses, no visitor identity. None means the source was not connected."""
    public = bool(gc and gc.get('public'))
    ch = by_channel(gc['refs'], gc['total']) if gc and not public else {}
    return {
        'month': since[:7], 'window': [since, until], 'schema': 1,
        'footprint': footprint(gc, bd, impact if impact else None),
        'readers': None if not gc else {
            'visitors': gc['total'], 'source': 'public counter' if public else 'api',
            'channels': {c: v for c, v in sorted(ch.items())} or None,
            'top_pages': sorted(gc['pages'], key=lambda x: -x[1])[:25],
            'countries': None if public else gc.get('countries')},
        'email': None if not bd else {
            'active': bd['active'], 'new': sum(bd['new'].values()), 'new_by_channel': bd['new'],
            'unsubscribed': bd['unsubscribed'], 'returning': bd['returning'], 'clicked': bd['clicked'],
            'sends': mails, 'totals': email_rates(mails) if mails is not None else None},
        'downloads': {'zenodo': sum(int(r[2] or 0) for r in (impact or {}).get('stats', []))} if impact else None,
        'repo': repo, 'errors': list(errors)}


def run(since, until, impact=None, env=os.environ, get=http, root=ROOT, json_out=None):
    site = json.load(open(os.path.join(root, 'site.json'), encoding='utf-8'))
    errors, gc, bd = [], None, None
    code, tok = site.get('goatcounter'), env.get('GOATCOUNTER_API_TOKEN', '').strip()
    if code and tok:
        try:
            gc = goatcounter(code, tok, since, until, get)
        except Exception as e:
            errors.append(f'GoatCounter: {type(e).__name__}: {e}')
    elif code:
        try:
            gc = goatcounter_public(code, since, until, public_paths(root), get)
        except Exception as e:
            errors.append(f'GoatCounter public counter: {type(e).__name__}: {e}')
    key = env.get('BUTTONDOWN_API_KEY', '').strip()
    if key:
        try:
            bd = buttondown(key, since, until, get)
        except Exception as e:
            errors.append(f'Buttondown: {type(e).__name__}: {e}')
        try:
            mails = emails(key, since, until, get)
        except Exception as e:
            mails = None
            errors.append(f'Buttondown email analytics: {type(e).__name__}: {e}')
    else:
        mails = None
    month, repo = since[:7], repo_counts(root)
    if json_out:
        os.makedirs(os.path.dirname(json_out), exist_ok=True)
        with open(json_out, 'w', encoding='utf-8') as f:
            json.dump(snapshot(gc, bd, mails, impact, repo, since, until, errors), f, indent=1, sort_keys=True)
            f.write('\n')
    return '\n'.join(report(gc, bd, impact, repo, month, errors, mails)) + '\n'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state')
    last = dt.date.today().replace(day=1) - dt.timedelta(days=1)
    ap.add_argument('--since', default=last.replace(day=1).isoformat())
    ap.add_argument('--until', default=last.isoformat())
    a = ap.parse_args(argv)
    text = run(a.since, a.until)
    print(text)
    if a.state:
        out = os.path.join(a.state, 'monitor', 'readers', f'{a.since[:7]}.md')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(text)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
