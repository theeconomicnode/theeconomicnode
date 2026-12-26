#!/usr/bin/env python3
"""
collect.py: weekly collection for the research-question discovery system (research tooling, not distribution).

Gathers QUESTIONS people ask about Bitcoin's economics from free, official or openly published sources, and writes
them to the private research repository (<store>/raw/<date>.jsonl). Claude triages them there each week into the idea
intake (procedure: research repo discovery/README.md). Nothing here writes articles, posts, replies or follows.

Sources (all free; each one is official API access or a feed its owner publishes):
  stackexchange  Bitcoin Stack Exchange, API v2.3 (no key; shared anonymous quota)
  hn             Hacker News via the Algolia search API
  delving        Delving Bitcoin (Discourse JSON: /latest.json, /t/<id>.json)
  bitcoindev     bitcoin-dev mailing list archive (public-inbox Atom feed)
  github         GitHub issue search in Bitcoin protocol repositories (Actions token)
  reader         research questions readers suggest on our study pages (our own reader-question issues)
  stacker        Stacker News RSS (all territories; Bitcoin context required)
  bluesky        Bluesky post search (our own account's app password; skipped without it)
  nostr          NIP-50 search relays (public relay data)
Theory-led track (same run): for the concepts due in <store>/concepts.jsonl (the private concept index), searches
arXiv (official API) and Crossref (REST API) for each concept and its synonyms together with Bitcoin terms, and saves
scholarly leads (title, year, venue, link) to <store>/literature/<date>.jsonl for the weekly prior-work check.
Current-events track (same run, Sundays and Wednesdays): headlines from owner-published RSS feeds of Bitcoin and
macro news (NEWS_FEEDS) from the last 8 days, kept when they touch Bitcoin or a macro/monetary subject, saved to
<store>/news/<date>.jsonl (headline, link, date, short scrubbed summary). Claude keeps only events our node can test
through a real mechanism (discovery/README.md "Current-events track").
Prediction-market track (same run, Sundays only; founder approved Dec 26, 2026): titles and trading volume of open
Polymarket (public Gamma search API) and Kalshi (public events feed) markets that touch our topics (MARKET_TOPICS),
saved to <store>/markets/<date>.jsonl. A reading list for how people word questions about Bitcoin, quantum, old
coins, fees and the dollar, so answer pages can use the wording people search. It never picks studies, stores no
odds or prices, and makes no prediction. Claude triages it with the weekly pass (research repo discovery/README.md
"Prediction-market track").
Not used: X (founder refused its API, Dec 10, 2026); Reddit (new API access needs a pre-approved application under
its Responsible Builder Policy; unauthenticated scraping is not a permitted route); Google Trends (API is an
invitation-only alpha; scraping is not permitted); Bitcointalk (its RSS answers automated clients with 403
Forbidden, Dec 11, 2026; not worked around).

Privacy: stored items keep the question text, a link and a date only. Handles, @mentions, npub/nprofile strings and
e-mail addresses are removed from text; Bluesky links use the post's DID form, not the handle. This run's public log
prints counts per source, never text or links. The output folder is the private repository only.

Usage: collect.py --store <research checkout>/discovery [--days N] [--only src,src] [--dry-run]
"""
import argparse, datetime as dt, glob, hashlib, html, json, os, re, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = 'TheEconomicNode-research-discovery/1.0 (+https://theeconomicnode.com)'
TIMEOUT = 30
PER_SOURCE_CAP = 200
FIRST_RUN_DAYS = 90          # no state yet: look back this far once, to seed recurrence
DEFAULT_DAYS = 8             # weekly run, one day of overlap (duplicates are dropped by id)

# A question is kept only if it touches an economic subject. Bitcoin context is required for general sources.
ECON_TERMS = [
    r'fees?', r'fee ?rates?', r'mempool', r'block ?space', r'utxos?', r'coin ?age', r'dust', r'consolidat\w*', r'batch\w*',
    r'hodl\w*', r'hold(?:ing|ers?)', r'sav(?:e|ing|ings|ers?)', r'spend\w*', r'velocity', r'adoption', r'merchants?',
    r'payments?', r'salar\w*', r'wages?', r'denominat\w*', r'unit of account', r'medium of exchange', r'store of value',
    r'inflation\w*', r'deflation\w*', r'supply', r'halving\w*', r'subsid\w*', r'miner revenue', r'security budget',
    r'issuance', r'lost coins?', r'dormant', r'concentrat\w*', r'inequalit\w*', r'distribution', r'gini', r'whales?',
    r'custod\w*', r'self[- ]custody', r'stablecoins?', r'dollars?', r'currenc\w*', r'remittances?', r'capital controls?',
    r'econom\w*', r'monetary', r'money', r'hyperbitcoini[sz]ation', r'gresham', r'cantillon', r'thiers', r'incentives?',
    r'demand', r'prices? in (?:bitcoin|btc|sats)', r'priced in', r'round (?:numbers?|amounts?)', r'exchange rates?',
    r'transaction (?:sizes?|volume|count)s?', r'on-?chain (?:activity|volume|data|use)', r'ordinals?', r'inscriptions?',
    r'barter', r'credit', r'free[- ]rid\w*', r'entropy', r'queu\w*', r'liquidity', r'spreads?', r'lifespans?',
    r'inherit\w*', r'contagio\w*', r'accounting', r'fair value', r'game theory', r'timelocks?', r'time preference',
    r'quantum', r'cost', r'wealth', r'treasur\w*', r'etfs?', r'collateral', r'lending', r'debt', r'savers?',
]
ECON_RE = re.compile(r'\b(?:' + '|'.join(ECON_TERMS) + r')\b', re.I)
BTC_RE = re.compile(r'\b(?:bitcoin|btc|sats?|satoshis?|on-?chain|utxos?|mempool|lightning|halving|segwit|taproot)\b', re.I)
# Speculation and personal-finance asks are not research questions.
NOISE_RE = re.compile(r'\b(?:should i (?:buy|sell)|price (?:target|prediction)|will (?:btc|bitcoin) (?:hit|reach|go)'
                      r'|to the moon|when moon|airdrop|giveaway|pump|signals? group|which (?:coin|altcoin)|altcoins?'
                      r'|lost my (?:wallet|seed|password)|recover my|help me recover|scam(?:med)?'
                      r'|trading this|sentiment:|in your inbox|subscribe|repost|affiliates?|invite offer)\b', re.I)
BITCOIN_ONLY_SOURCES = {'stackexchange', 'delving', 'bitcoindev', 'github'}


# ---- text helpers -------------------------------------------------------------------------------------------------

def strip_html(s):
    s = re.sub(r'<(script|style|pre|code)\b.*?</\1>', ' ', s or '', flags=re.S | re.I)
    s = re.sub(r'<br\s*/?>|</p>|</li>|</h\d>', '\n', s, flags=re.I)
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))


def scrub(s):
    """Remove what could identify a person: e-mails, @handles, nostr keys and profile links, quoted reply headers."""
    s = re.sub(r'(?m)^\s*(?:On .{0,200}wrote:|>.*)$', ' ', s or '')
    s = re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+', '[email]', s)
    s = re.sub(r'(?:nostr:)?n(?:pub|profile)1[02-9ac-hj-np-z]{20,}', '[account]', s)
    s = re.sub(r'https?://\S*(?:/profile/|/user/|/u/|/users/|/@)\S*', '[account link]', s)
    s = re.sub(r'(?<![\w/])@[A-Za-z0-9_][\w.-]{1,40}', '@[account]', s)
    return re.sub(r'\s+', ' ', s).strip()


def sentences(text):
    return [p.strip() for p in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9"“(])', text) if p.strip()]


def questions_in(text, max_q=4):
    """Sentences that end in a question mark, 6-60 words, economic subject, not noise."""
    out = []
    for s in sentences(text):
        if not s.endswith('?'):
            continue
        n = len(s.split())
        if 6 <= n <= 60 and ECON_RE.search(s) and not NOISE_RE.search(s):
            out.append(s[:400])
        if len(out) >= max_q:
            break
    return out


def relevant(source, title, body):
    text = f'{title}\n{body}'
    if NOISE_RE.search(title or ''):
        return False
    if source not in BITCOIN_ONLY_SOURCES and not BTC_RE.search(text):
        return False
    return bool(ECON_RE.search(text))


def make_item(source, url, when, title='', body='', signals=None, title_is_question=False):
    title, body = scrub(strip_html(title)), scrub(strip_html(body))
    if not relevant(source, title, body):
        return None
    qs = []
    if title and (title_is_question or title.endswith('?')) and not NOISE_RE.search(title):
        qs.append(title[:400])
    qs += [q for q in questions_in(body) if q not in qs]
    if not qs:
        return None
    return {'id': hashlib.sha1(url.encode()).hexdigest()[:16], 'source': source, 'url': url,
            'date': when.strftime('%Y-%m-%d'), 'title': title[:300], 'questions': qs, 'excerpt': body[:600],
            'econ_terms': sorted({m.group(0).lower() for m in ECON_RE.finditer(f'{title} {body}')})[:12],
            'signals': signals or {}}


# ---- HTTP ---------------------------------------------------------------------------------------------------------

def get(url, params=None, headers=None, as_json=True):
    if params:
        url += ('&' if '?' in url else '?') + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'identity', **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        raw = r.read()
    return json.loads(raw) if as_json else raw


def ts(t):
    return dt.datetime.fromtimestamp(int(t), dt.timezone.utc)


def parse_time(s):
    s = (s or '').strip()
    for fmt in ('%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%S.%f%z', '%a, %d %b %Y %H:%M:%S %z', '%a, %d %b %Y %H:%M:%S %Z'):
        try:
            t = dt.datetime.strptime(s.replace('Z', '+00:00'), fmt)
            return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)
        except ValueError:
            continue
    return None


# ---- sources ------------------------------------------------------------------------------------------------------

def src_stackexchange(since, now):
    out, page = [], 1
    while page <= 10:
        d = get('https://api.stackexchange.com/2.3/questions', {
            'site': 'bitcoin', 'fromdate': int(since.timestamp()), 'todate': int(now.timestamp()), 'sort': 'creation',
            'order': 'desc', 'pagesize': 100, 'page': page, 'filter': 'withbody'})
        for q in d.get('items', []):
            it = make_item('stackexchange', q['link'], ts(q['creation_date']), q.get('title', ''), q.get('body', ''),
                           {'score': q.get('score', 0), 'answers': q.get('answer_count', 0),
                            'answered': bool(q.get('is_answered')), 'views': q.get('view_count', 0),
                            'tags': q.get('tags', [])}, title_is_question=True)
            if it:
                out.append(it)
        if not d.get('has_more'):
            break
        time.sleep(max(1, d.get('backoff', 0)))
        page += 1
    return out


def src_hn(since, now):
    out = []
    for tags in ('story', 'comment'):
        for page in range(5):
            d = get('https://hn.algolia.com/api/v1/search_by_date', {
                'query': 'bitcoin', 'tags': tags, 'hitsPerPage': 200, 'page': page,
                'numericFilters': f'created_at_i>{int(since.timestamp())},created_at_i<{int(now.timestamp())}'})
            for h in d.get('hits', []):
                url = f'https://news.ycombinator.com/item?id={h["objectID"]}'
                it = make_item('hn', url, ts(h['created_at_i']), h.get('title') or '',
                               h.get('story_text') or h.get('comment_text') or '',
                               {'points': h.get('points') or 0, 'comments': h.get('num_comments') or 0, 'kind': tags})
                if it:
                    out.append(it)
            if page + 1 >= d.get('nbPages', 0):
                break
    return out


def src_delving(since, now):
    out, base = [], 'https://delvingbitcoin.org'
    for page in range(4):
        d = get(f'{base}/latest.json', {'page': page, 'order': 'created'})
        topics = d.get('topic_list', {}).get('topics', [])
        fresh = [t for t in topics if (parse_time(t.get('created_at')) or now) >= since]
        for t in fresh:
            time.sleep(1)
            try:
                td = get(f'{base}/t/{t["id"]}.json')
                first = (td.get('post_stream', {}).get('posts') or [{}])[0].get('cooked', '')
            except Exception:
                first = t.get('excerpt', '')
            it = make_item('delving', f'{base}/t/{t.get("slug", "topic")}/{t["id"]}', parse_time(t['created_at']),
                           t.get('title', ''), first, {'replies': t.get('posts_count', 1) - 1, 'views': t.get('views', 0),
                                                        'likes': t.get('like_count', 0)})
            if it:
                out.append(it)
        if len(fresh) < len(topics) or not topics:
            break
    return out


def atom_or_rss(xml_bytes):
    """(title, link, time, body) for each entry of an Atom or RSS feed."""
    root = ET.fromstring(xml_bytes)
    ns = {'a': 'http://www.w3.org/2005/Atom'}
    rows = []
    for e in root.findall('.//a:entry', ns):
        link = e.find('a:link', ns)
        body = e.find('a:content', ns) if e.find('a:content', ns) is not None else e.find('a:summary', ns)
        rows.append((e.findtext('a:title', '', ns), link.get('href') if link is not None else '',
                     parse_time(e.findtext('a:published', '', ns) or e.findtext('a:updated', '', ns)),
                     ''.join(body.itertext()) if body is not None else ''))
    for e in root.findall('.//item'):
        rows.append((e.findtext('title', ''), e.findtext('link', ''), parse_time(e.findtext('pubDate', '')),
                     e.findtext('description', '')))
    return rows


def src_feed(source, url, since):
    out, seen_subjects = [], set()
    for title, link, when, body in atom_or_rss(get(url, as_json=False)):
        if not link or not when or when < since:
            continue
        subject = re.sub(r'^(?:re|fwd?):\s*', '', title or '', flags=re.I).strip().lower()
        if source == 'bitcoindev' and subject in seen_subjects:
            continue                       # one item per thread a week; replies add questions to the first
        seen_subjects.add(subject)
        it = make_item(source, link, when, title, body)
        if it:
            out.append(it)
    return out


def src_bitcoindev(since, now):
    return src_feed('bitcoindev', 'https://mailing-list.bitcoindevs.xyz/bitcoindev/new.atom', since)


def src_stacker(since, now):
    return src_feed('stacker', 'https://stacker.news/rss', since)


def src_github(since, now):
    token = os.environ.get('GITHUB_TOKEN', '').strip()
    headers = {'Accept': 'application/vnd.github+json', **({'Authorization': f'Bearer {token}'} if token else {})}
    out = []
    for terms in ('fee OR fees OR mempool OR dust OR utxo', 'economic OR incentive OR consolidation OR batching'):
        q = f'{terms} org:bitcoin created:>={since:%Y-%m-%d}'
        d = get('https://api.github.com/search/issues', {'q': q, 'per_page': 100}, headers)
        for i in d.get('items', []):
            it = make_item('github', i['html_url'], parse_time(i['created_at']), i.get('title', ''), i.get('body') or '',
                           {'comments': i.get('comments', 0), 'reactions': (i.get('reactions') or {}).get('total_count', 0)})
            if it:
                out.append(it)
        time.sleep(3)
    return out


def form_sections(body):
    """Sections of a GitHub issue form body: '### Label' headings followed by the answer."""
    out, key = {}, None
    for line in (body or '').splitlines():
        if line.startswith('### '):
            key = line[4:].strip().lower(); out[key] = []
        elif key is not None:
            out[key].append(line)
    return {k: '\n'.join(v).strip() for k, v in out.items() if '\n'.join(v).strip() not in ('', '_No response_')}


def src_reader(since, now):
    """Research questions readers suggest on our study pages ("Suggest a research question", founder decision, December
    11, 2026): issues labelled reader-question on our own repository. Kept whole (no question-mark or keyword filter:
    triage decides), scrubbed of people; the item records the study that prompted it and origin reader_question.
    Questions sent by email reach the founder's inbox, not this collector."""
    token = os.environ.get('GITHUB_TOKEN', '').strip()
    repo = os.environ.get('GITHUB_REPOSITORY', 'theeconomicnode/theeconomicnode')
    headers = {'Accept': 'application/vnd.github+json', **({'Authorization': f'Bearer {token}'} if token else {})}
    d = get(f'https://api.github.com/repos/{repo}/issues', {'labels': 'reader-question', 'state': 'all', 'since': f'{since:%Y-%m-%dT00:00:00Z}', 'per_page': 100}, headers)
    out = []
    for i in d:
        if i.get('pull_request') or parse_time(i['created_at']) < since: continue
        sec = form_sections(i.get('body') or '')
        q = scrub(strip_html(sec.get('your question') or i.get('title', '').removeprefix('Question:').strip()))
        if not q: continue
        study = re.sub(r'[^a-z0-9-]', '', (sec.get('which study prompted it (optional)') or '').lower())[:120]
        out.append({'id': hashlib.sha1(i['html_url'].encode()).hexdigest()[:16], 'source': 'reader', 'url': i['html_url'],
                    'date': parse_time(i['created_at']).strftime('%Y-%m-%d'), 'title': q[:300], 'questions': [q[:600]],
                    'excerpt': scrub(strip_html(sec.get('why it matters (optional)', '')))[:600],
                    'econ_terms': sorted({m.group(0).lower() for m in ECON_RE.finditer(q)})[:12],
                    'signals': {'study': study, 'origin': 'reader_question'}})
    return out


BLUESKY_QUERIES = ['bitcoin economics', 'bitcoin fees', 'bitcoin adoption', 'bitcoin money', 'bitcoin savings',
                   'bitcoin payments', 'bitcoin inflation', 'bitcoin supply', 'bitcoin dollar', 'bitcoin on-chain']
# Field themes (founder Dec 13): questions people ask about bitcoin through other fields' lenses.
FIELD_QUERIES = ['bitcoin barter debt history', 'bitcoin free rider nodes', 'bitcoin information theory',
                 'bitcoin queue mempool', 'bitcoin market microstructure', 'bitcoin lost coins lifespan',
                 'bitcoin adoption contagion', 'bitcoin cultural evolution', 'bitcoin psychology round numbers',
                 'bitcoin law inheritance', 'bitcoin accounting fair value', 'bitcoin game theory',
                 'bitcoin timelock self control', 'bitcoin biology', 'bitcoin network science', 'bitcoin physics',
                 'bitcoin linguistics', 'bitcoin fiat time preference']
BLUESKY_QUERIES += FIELD_QUERIES


def src_bluesky(since, now):
    if not (os.environ.get('BLUESKY_HANDLE') and os.environ.get('BLUESKY_APP_PASSWORD')):
        raise SkipSource('no Bluesky login in this environment')
    service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
    req = urllib.request.Request(f'{service}/xrpc/com.atproto.server.createSession', method='POST',
                                 data=json.dumps({'identifier': os.environ['BLUESKY_HANDLE'].strip(),
                                                  'password': os.environ['BLUESKY_APP_PASSWORD'].strip()}).encode(),
                                 headers={'Content-Type': 'application/json', 'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        jwt = json.loads(r.read())['accessJwt']
    out = []
    for q in BLUESKY_QUERIES:
        d = get(f'{service}/xrpc/app.bsky.feed.searchPosts', {
            'q': q, 'sort': 'top', 'limit': 100, 'since': since.strftime('%Y-%m-%dT%H:%M:%SZ'), 'lang': 'en'},
            {'Authorization': f'Bearer {jwt}'})
        for p in d.get('posts', []):
            did, rkey = p['author']['did'], p['uri'].rsplit('/', 1)[1]
            it = make_item('bluesky', f'https://bsky.app/profile/{did}/post/{rkey}',
                           parse_time(p.get('indexedAt') or p['record'].get('createdAt')), '', p['record'].get('text', ''),
                           {'likes': p.get('likeCount', 0), 'replies': p.get('replyCount', 0), 'reposts': p.get('repostCount', 0)})
            if it:
                out.append(it)
        time.sleep(1)
    return out


NOSTR_QUERIES = ['bitcoin economics', 'bitcoin fees', 'bitcoin adoption', 'bitcoin savings', 'bitcoin payments',
                 'bitcoin money', 'bitcoin inflation', 'bitcoin utxo'] + FIELD_QUERIES


def src_nostr(since, now):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'distribute'))
    try:
        import follows
    except Exception as e:                                  # websockets/coincurve missing outside CI
        raise SkipSource(f'Nostr helpers unavailable ({type(e).__name__})')
    relays = (os.environ.get('NOSTR_SEARCH_RELAYS', '').strip() or follows.DEFAULT_SEARCH_RELAYS).split()
    out = []
    for q in NOSTR_QUERIES:
        evs, _ = follows.query_relays(relays, [{'kinds': [1], 'search': q, 'since': int(since.timestamp()), 'limit': 100}])
        words = q.lower().split()
        for ev in evs:
            text = ev.get('content', '')
            if not all(w in text.lower() for w in words[:1]):
                continue                                    # relays without search support return anything
            it = make_item('nostr', f'https://njump.me/{ev["id"]}', ts(ev['created_at']), '', text, {})
            if it:
                out.append(it)
    return out


# ---- theory-led track: scholarly leads per concept ------------------------------------------------------------------

CONCEPTS_PER_RUN = 6
TERMS_PER_CONCEPT = 4


def concepts_due(store, state, n=CONCEPTS_PER_RUN):
    try:
        with open(os.path.join(store, 'concepts.jsonl')) as f:
            cs = [json.loads(line) for line in f if line.strip()]
    except OSError:
        return []
    checked = state.get('literature', {})
    cs = [c for c in cs if c.get('status') in ('indexed', 'assessed')]
    cs.sort(key=lambda c: (checked.get(c['id'], ''), c.get('priority', 99), c['id']))
    return cs[:n]


def arxiv_search(term):
    q = f'all:"{term}" AND (all:bitcoin OR all:blockchain OR all:cryptocurrency)'
    raw = get('https://export.arxiv.org/api/query', {'search_query': q, 'max_results': 10, 'sortBy': 'relevance'},
              as_json=False)
    ns = {'a': 'http://www.w3.org/2005/Atom'}
    out = []
    for e in ET.fromstring(raw).findall('a:entry', ns):
        authors = [a.findtext('a:name', '', ns).split()[-1] for a in e.findall('a:author', ns)][:3]
        out.append({'title': re.sub(r'\s+', ' ', e.findtext('a:title', '', ns)).strip(),
                    'year': e.findtext('a:published', '', ns)[:4], 'venue': 'arXiv',
                    'url': e.findtext('a:id', '', ns), 'authors': authors})
    return out


def crossref_search(term):
    d = get('https://api.crossref.org/works', {'query.bibliographic': f'{term} bitcoin', 'rows': 10,
                                               'select': 'DOI,title,issued,container-title,author'})
    out = []
    for w in d.get('message', {}).get('items', []):
        title = (w.get('title') or [''])[0]
        if not title or not BTC_RE.search(title + ' ' + ' '.join(w.get('container-title') or [])) and 'crypto' not in title.lower():
            continue
        out.append({'title': title, 'year': str(((w.get('issued') or {}).get('date-parts') or [[None]])[0][0] or ''),
                    'venue': (w.get('container-title') or [''])[0], 'url': f'https://doi.org/{w["DOI"]}',
                    'authors': [a.get('family', '') for a in (w.get('author') or [])][:3]})
    return out


def literature(store, state, now, dry_run=False):
    due = concepts_due(store, state)
    seen = set()
    for path in glob.glob(os.path.join(store, 'literature', '*.jsonl')):
        with open(path) as f:
            seen.update((r.get('concept'), r.get('url')) for r in map(json.loads, filter(str.strip, f)))
    rows, failed = [], 0
    for c in due:
        for term in [c['concept']] + c.get('synonyms', [])[:TERMS_PER_CONCEPT - 1]:
            for name, fn in (('arxiv', arxiv_search), ('crossref', crossref_search)):
                try:
                    hits = fn(term)
                except Exception:
                    failed += 1
                    continue
                for h in hits:
                    if (c['id'], h['url']) not in seen:
                        seen.add((c['id'], h['url']))
                        rows.append({'concept': c['id'], 'term': term, 'source': name, 'found': f'{now:%Y-%m-%d}', **h})
                time.sleep(3)
        state.setdefault('literature', {})[c['id']] = now.strftime('%Y-%m-%d')
    print(f'literature     {len(due)} concepts, {len(rows)} new scholarly leads' + (f', {failed} searches failed' if failed else ''))
    if rows and not dry_run:
        os.makedirs(os.path.join(store, 'literature'), exist_ok=True)
        with open(os.path.join(store, 'literature', f'{now:%Y-%m-%d}.jsonl'), 'a') as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
    return rows


# ---- current-events track: news headlines ------------------------------------------------------------------------

NEWS_FEEDS = {
    'coindesk': 'https://www.coindesk.com/arc/outboundfeeds/rss/',
    'bitcoinmagazine': 'https://bitcoinmagazine.com/feed',
    'optech': 'https://bitcoinops.org/feed.xml',
    'federalreserve': 'https://www.federalreserve.gov/feeds/press_all.xml',
    'ecb': 'https://www.ecb.europa.eu/rss/press.html',
    'imf': 'https://www.imf.org/en/News/rss?language=eng',
}
MACRO_RE = re.compile(r'\b(?:federal reserve|fed|fomc|ecb|central bank|interest rates?|rate (?:cut|hike)s?|inflation|cpi|'
                      r'dollar|currenc\w*|devaluation|capital controls?|stablecoins?|etfs?|tariffs?|sanctions?|bank(?:s|ing)? '
                      r'(?:failure|run|crisis)|recession|liquidity|treasur\w*|reserve|cbdc|legal tender|tax\w*|regulat\w*|'
                      r'soft fork|fork|quantum|mining|miners?|hashrate|fees?|mempool|halving)\b', re.I)


def news(store, now, dry_run=False, days=DEFAULT_DAYS):
    since = now - dt.timedelta(days=days)
    seen = set()
    for path in glob.glob(os.path.join(store, 'news', '*.jsonl')):
        with open(path) as f:
            seen.update(json.loads(line)['id'] for line in f if line.strip())
    rows, status = [], {}
    for name, url in NEWS_FEEDS.items():
        try:
            entries = atom_or_rss(get(url, as_json=False))
        except Exception as e:
            status[name] = f'failed {type(e).__name__}'
            continue
        kept = 0
        for title, link, when, body in entries:
            if not link or not when or when < since:
                continue
            text = f'{title} {strip_html(body)}'
            if not (BTC_RE.search(text) or MACRO_RE.search(text)):
                continue
            i = hashlib.sha1(link.encode()).hexdigest()[:16]
            if i in seen:
                continue
            seen.add(i)
            kept += 1
            rows.append({'id': i, 'feed': name, 'url': link, 'date': when.strftime('%Y-%m-%d'),
                         'title': scrub(strip_html(title))[:300], 'summary': scrub(strip_html(body))[:400]})
        status[name] = f'ok {kept}'
    print('news           ' + ', '.join(f'{k} {v}' for k, v in status.items()) + f'; {len(rows)} new headlines')
    if rows and not dry_run:
        os.makedirs(os.path.join(store, 'news'), exist_ok=True)
        with open(os.path.join(store, 'news', f'{now:%Y-%m-%d}.jsonl'), 'a') as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
    return rows, status


# ---- prediction-market track: market titles people search ---------------------------------------------------------

POLYMARKET_SEARCH = 'https://gamma-api.polymarket.com/public-search'
KALSHI_EVENTS = 'https://api.elections.kalshi.com/trade-api/v2/events'
# Search terms for Polymarket and the keyword filter for Kalshi. Topics only: no price or odds data is stored.
MARKET_TOPICS = ['bitcoin', 'satoshi', 'quantum', 'stablecoin', 'halving', 'hashrate', 'bitcoin reserve', 'bitcoin etf',
                 'strategy bitcoin', 'fed rate', 'inflation', 'dollar']
MARKET_RE = re.compile(r'\b(?:bitcoin|btc|satoshi|quantum|rsa|sha-?256|stablecoins?|usdt|usdc|halving|hash ?rate|mining|'
                       r'crypto\w*|fed(?:eral)? (?:funds|reserve|rate)\w*|rate cuts?|cpi|inflation|dollar|tether)\b', re.I)
MARKET_CAP_PER_TOPIC = 40


def markets(store, now, dry_run=False):
    seen = set()
    for path in glob.glob(os.path.join(store, 'markets', '*.jsonl')):
        with open(path) as f:
            seen.update(json.loads(line)['id'] for line in f if line.strip())
    rows, status = [], {}

    def add(platform, url, title, volume, topic):
        title = scrub(strip_html(title))[:300]
        i = hashlib.sha1(url.encode()).hexdigest()[:16]
        if not title or i in seen:
            return 0
        seen.add(i)
        rows.append({'id': i, 'platform': platform, 'url': url, 'date': f'{now:%Y-%m-%d}', 'title': title,
                     'volume_usd': round(float(volume or 0)), 'topic': topic})
        return 1

    kept = 0
    try:
        for topic in MARKET_TOPICS:
            data = get(POLYMARKET_SEARCH, {'q': topic, 'limit_per_type': MARKET_CAP_PER_TOPIC, 'events_status': 'active'})
            for ev in (data.get('events') or [])[:MARKET_CAP_PER_TOPIC]:
                if ev.get('slug') and MARKET_RE.search(ev.get('title', '')):
                    kept += add('polymarket', f'https://polymarket.com/event/{ev["slug"]}', ev.get('title', ''),
                                ev.get('volume'), topic)
            time.sleep(1)
        status['polymarket'] = f'ok {kept}'
    except Exception as e:
        status['polymarket'] = f'failed {type(e).__name__}'
    kept, cursor = 0, None
    try:
        for _ in range(10):
            params = {'status': 'open', 'limit': 200}
            if cursor:
                params['cursor'] = cursor
            data = get(KALSHI_EVENTS, params)
            for ev in data.get('events') or []:
                if ev.get('event_ticker') and MARKET_RE.search(ev.get('title', '')):
                    kept += add('kalshi', f'https://kalshi.com/events/{ev["event_ticker"]}', ev.get('title', ''), 0,
                                (ev.get('category') or '').lower())
            cursor = data.get('cursor')
            if not cursor:
                break
            time.sleep(1)
        status['kalshi'] = f'ok {kept}'
    except Exception as e:
        status['kalshi'] = f'failed {type(e).__name__}'
    print('markets        ' + ', '.join(f'{k} {v}' for k, v in status.items()) + f'; {len(rows)} new titles')
    if rows and not dry_run:
        os.makedirs(os.path.join(store, 'markets'), exist_ok=True)
        with open(os.path.join(store, 'markets', f'{now:%Y-%m-%d}.jsonl'), 'a') as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
    return rows, status


class SkipSource(Exception):
    pass


SOURCES = {'stackexchange': src_stackexchange, 'hn': src_hn, 'delving': src_delving, 'bitcoindev': src_bitcoindev,
           'github': src_github, 'reader': src_reader, 'stacker': src_stacker, 'bluesky': src_bluesky,
           'nostr': src_nostr}


def rank_key(it):
    s = it['signals']
    return -(s.get('score', 0) * 3 + s.get('answers', 0) + s.get('points', 0) + s.get('comments', 0) + s.get('replies', 0)
             + s.get('likes', 0) + s.get('views', 0) / 500 + len(it['questions']))


# ---- run ----------------------------------------------------------------------------------------------------------

def load_state(store):
    try:
        with open(os.path.join(store, 'state.json')) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def seen_ids(store):
    ids = set()
    raw = os.path.join(store, 'raw')
    if os.path.isdir(raw):
        for name in os.listdir(raw):
            if name.endswith('.jsonl'):
                with open(os.path.join(raw, name)) as f:
                    for line in f:
                        try:
                            ids.add(json.loads(line)['id'])
                        except (ValueError, KeyError):
                            pass
    return ids


def run(store, days=None, only=None, dry_run=False, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    state = load_state(store)
    known = seen_ids(store)
    summary, items = {}, []
    for name, fn in SOURCES.items():
        if only and name not in only:
            continue
        last = parse_time(state.get('sources', {}).get(name, {}).get('last_ok', ''))
        back = days if days is not None else (DEFAULT_DAYS if last else FIRST_RUN_DAYS)
        since = now - dt.timedelta(days=back)
        try:
            got = fn(since, now)
            new = [i for i in sorted(got, key=rank_key) if i['id'] not in known]
            uniq, ids, wordings = [], set(), set()
            for i in new:                                   # bot reposts: one copy of identical wording
                w = re.sub(r'\W+', ' ', i['questions'][0].lower()).strip()
                if w not in wordings and i['id'] not in ids:
                    wordings.add(w)
                    ids.add(i['id'])
                    uniq.append(i)
            uniq = uniq[:PER_SOURCE_CAP]
            items += uniq
            known.update(i['id'] for i in uniq)
            summary[name] = {'status': 'ok', 'kept': len(uniq), 'days': back}
            state.setdefault('sources', {})[name] = {'last_ok': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'kept': len(uniq)}
        except SkipSource as e:
            summary[name] = {'status': 'skipped', 'reason': str(e)}
        except Exception as e:                              # one source failing never stops the others
            summary[name] = {'status': 'failed', 'reason': f'{type(e).__name__}: {str(e)[:120]}'}
            state.setdefault('sources', {}).setdefault(name, {})['last_error'] = now.strftime('%Y-%m-%dT%H:%M:%SZ')
    for name, s in summary.items():                         # counts only: this log is public
        print(f'{name:14s} {s["status"]:8s} ' + (f'{s["kept"]} new items ({s["days"]} days)' if s['status'] == 'ok'
                                                    else s.get('reason', '')))
    print(f'total          {len(items)} new items')
    if not only or 'news' in only:
        try:
            _, state['news'] = news(store, now, dry_run)
        except Exception as e:
            print(f'news           failed {type(e).__name__}')
    if (only and 'markets' in only) or (not only and now.weekday() == 6):     # Sundays only (weekday 6)
        try:
            _, state['markets'] = markets(store, now, dry_run)
        except Exception as e:
            print(f'markets        failed {type(e).__name__}')
    if not only or 'literature' in only:
        try:
            literature(store, state, now, dry_run)
        except Exception as e:
            print(f'literature     failed {type(e).__name__}')
    if dry_run:
        return summary, items
    os.makedirs(os.path.join(store, 'raw'), exist_ok=True)
    if items:
        path = os.path.join(store, 'raw', f'{now:%Y-%m-%d}.jsonl')
        with open(path, 'a') as f:
            for it in items:
                f.write(json.dumps(it, ensure_ascii=False) + '\n')
    state['last_run'] = {'at': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'items': len(items), 'sources': summary}
    with open(os.path.join(store, 'state.json'), 'w') as f:
        json.dump(state, f, indent=1, sort_keys=True)
        f.write('\n')
    return summary, items


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--store', required=True, help='discovery folder of the private research checkout')
    ap.add_argument('--days', type=int, help='look back this many days (default: 8, or 90 on the first run)')
    ap.add_argument('--only', help='comma-separated source names')
    ap.add_argument('--dry-run', action='store_true', help='fetch and count, write nothing')
    a = ap.parse_args()
    summary, _ = run(a.store, a.days, set(a.only.split(',')) if a.only else None, a.dry_run)
    ok = sum(1 for s in summary.values() if s['status'] == 'ok')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
