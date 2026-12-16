#!/usr/bin/env python3
"""
bsky_starter.py: the Bluesky starter pack "Bitcoin Economics" (founder approval, December 16, 2026).

  python3 tools/distribute/bsky_starter.py candidates --store <research checkout>/follows   find organisation candidates
  python3 tools/distribute/bsky_starter.py check                                            resolve the listed handles
  python3 tools/distribute/bsky_starter.py publish [--dry-run]                              create or update the pack

Settings: distribution/bluesky-starter-pack.toml (organisations only, never private individuals). The pack carries our
"Bitcoin Economics" feed (distribution/bluesky-feed.toml). Nothing here follows, messages, tags or asks anyone.
Candidate lists name accounts, so they are written only to the private research repository (AGENTS.md).
"""
import argparse, datetime as dt, json, os, sys, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsky_feed as FEED  # noqa: E402

ROOT = FEED.ROOT
CONFIG = os.path.join(ROOT, 'distribution', 'bluesky-starter-pack.toml')
# Founder, December 16, 2026: Bitcoin economics only, not general economics. Every candidate must name Bitcoin.
QUERIES = ['bitcoin research', 'bitcoin economics', 'bitcoin data', 'bitcoin policy', 'bitcoin institute',
           'bitcoin foundation', 'bitcoin developers', 'bitcoin education', 'bitcoin analytics', 'bitcoin mining research',
           'lightning network', 'bitcoin open source', 'bitcoin journal', 'bitcoin magazine', 'bitcoin conference',
           'bitcoin podcast', 'satoshi', 'sats', 'mempool', 'bitcoin nonprofit']
ORG_HINTS = ('institute', 'centre', 'center', 'research', 'journal', 'bank', 'university', 'foundation', 'official',
             'statistics', 'data', 'lab', 'review', 'press', 'society', 'association', 'council', 'school', 'department',
             'program', 'programme', 'initiative', 'project', 'we ', 'our ')


def load(path=CONFIG):
    with open(path, 'rb') as fh:
        return tomllib.load(fh)


def now():
    return dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


def looks_like_org(p):
    """A weak first filter only: a person still decides from the bio. True when the name or bio names Bitcoin and reads
    as an organisation."""
    text = f'{p.get("handle", "")} {p.get("displayName", "")} {p.get("description", "")}'.lower()
    return any(h in text for h in ORG_HINTS) and any(b in text for b in ('bitcoin', 'btc', 'lightning', 'sats', 'satoshi'))


def candidates(args, cfg):
    bs = FEED.Bluesky()
    seen, rows = set(), []
    for q in QUERIES:
        try:
            res = bs.call('get', 'app.bsky.actor.searchActors', params={'q': q, 'limit': 50}).get('actors', [])
        except RuntimeError as e:
            print('search failed:', q, e); continue
        for a in res:
            if a['did'] in seen or not looks_like_org(a):
                continue
            seen.add(a['did'])
            rows.append(a)
    dids = [r['did'] for r in rows]
    prof = {}
    for i in range(0, len(dids), 25):
        for p in bs.call('get', 'app.bsky.actor.getProfiles', params={'actors': dids[i:i + 25]}).get('profiles', []):
            prof[p['did']] = p
    rows = sorted((prof.get(r['did'], r) for r in rows), key=lambda p: -int(p.get('followersCount') or 0))
    os.makedirs(args.store, exist_ok=True)
    path = os.path.join(args.store, 'starter-pack-candidates.md')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(f'# Starter pack candidates ({now()[:10]})\n\nWritten by tools/distribute/bsky_starter.py candidates. '
                 'ORGANISATIONS ONLY go into distribution/bluesky-starter-pack.toml; skip every individual.\n\n'
                 '| Handle | Name | Followers | Posts | Bio |\n|---|---|---|---|---|\n')
        for p in rows:
            bio = ' '.join((p.get('description') or '').split())[:200].replace('|', '/')
            fh.write(f'| {p.get("handle")} | {(p.get("displayName") or "").replace("|", "/")} | {p.get("followersCount", "")} '
                     f'| {p.get("postsCount", "")} | {bio} |\n')
    print(f'{len(rows)} candidates written to the private store (names are not printed here)')


def resolve(bs, handles):
    found, missing = [], []
    for i in range(0, len(handles), 25):
        chunk = handles[i:i + 25]
        got = {p['handle'].lower(): p for p in bs.call('get', 'app.bsky.actor.getProfiles', params={'actors': chunk}).get('profiles', [])}
        for h in chunk:
            (found.append(got[h.lower()]) if h.lower() in got else missing.append(h))
    return found, missing


def check(args, cfg):
    bs = FEED.Bluesky()
    found, missing = resolve(bs, cfg['pack']['accounts'])
    for p in found:
        print(f'ok  {p["handle"]}  ({p.get("displayName", "")}, {p.get("followersCount", 0)} followers)')
    for h in missing:
        print(f'MISSING  {h}')
    if missing:
        sys.exit(1)


def list_items(bs, list_uri):
    """The list's items, read from our own repository (the app view can lag behind a list that was just created)."""
    items, cursor = [], None
    while True:
        params = {'repo': bs.did, 'collection': 'app.bsky.graph.listitem', 'limit': 100}
        if cursor: params['cursor'] = cursor
        res = bs.call('get', 'com.atproto.repo.listRecords', params=params)
        items += [{'subject': {'did': r['value']['subject']}, 'uri': r['uri']}
                  for r in res.get('records', []) if r.get('value', {}).get('list') == list_uri]
        cursor = res.get('cursor')
        if not cursor or not res.get('records'):
            return items


def unpublish(bs, pk, list_uri):
    """Take a published pack, its list and the list's items down (a pack that no longer meets its own rules)."""
    for it in list_items(bs, list_uri):
        bs.call('post', 'com.atproto.repo.deleteRecord', json={'repo': bs.did, 'collection': 'app.bsky.graph.listitem',
                                                                'rkey': it['uri'].rsplit('/', 1)[1]})
    for col in ('app.bsky.graph.starterpack', 'app.bsky.graph.list'):
        bs.call('post', 'com.atproto.repo.deleteRecord', json={'repo': bs.did, 'collection': col, 'rkey': pk['rkey']})
    print('starter pack taken down (deleting a record that does not exist is a no-op)')


def publish(args, cfg):
    pk = cfg['pack']; feed = FEED.load_config()['feed']
    bs = FEED.Bluesky()
    found, missing = resolve(bs, pk['accounts'])
    for h in missing:
        print(f'skipped (does not resolve): {h}')
    members = [bs.did] + [p['did'] for p in found if p['did'] != bs.did]
    list_uri = f'at://{bs.did}/app.bsky.graph.list/{pk["rkey"]}'
    if len(members) - 1 < int(pk.get('min_accounts', 7)):
        print(f'only {len(members) - 1} listed organisations resolve; the pack needs {pk.get("min_accounts", 7)}: not published')
        if not args.dry_run:
            unpublish(bs, pk, list_uri)
        return
    feed_uri = f'at://{bs.did}/app.bsky.feed.generator/{feed["rkey"]}'
    if args.dry_run:
        print(f'would publish {len(members)} accounts (ours included) with feed {feed_uri}'); return
    bs.put('app.bsky.graph.list', pk['rkey'], {'$type': 'app.bsky.graph.list', 'purpose': 'app.bsky.graph.defs#referencelist',
                                              'name': pk['name'], 'description': pk['description'][:300], 'createdAt': now()})
    have = {it['subject']['did']: it['uri'] for it in list_items(bs, list_uri)}
    for did in members:
        if did not in have:
            bs.call('post', 'com.atproto.repo.createRecord', json={'repo': bs.did, 'collection': 'app.bsky.graph.listitem', 'record': {
                '$type': 'app.bsky.graph.listitem', 'subject': did, 'list': list_uri, 'createdAt': now()}})
    for did, uri in have.items():
        if did not in members:
            bs.call('post', 'com.atproto.repo.deleteRecord', json={'repo': bs.did, 'collection': 'app.bsky.graph.listitem',
                                                                    'rkey': uri.rsplit('/', 1)[1]})
    bs.put('app.bsky.graph.starterpack', pk['rkey'], {'$type': 'app.bsky.graph.starterpack', 'name': pk['name'],
           'description': pk['description'][:300], 'list': list_uri, 'feeds': [{'uri': feed_uri}], 'createdAt': now()})
    print(f'starter pack saved with {len(members)} accounts: https://bsky.app/starter-pack/{bs.did}/{pk["rkey"]}')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('action', choices=['candidates', 'check', 'publish'])
    ap.add_argument('--store', default=None)
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args(argv)
    if args.action == 'candidates' and not args.store:
        ap.error('candidates needs --store (a private research checkout)')
    cfg = load()
    {'candidates': candidates, 'check': check, 'publish': publish}[args.action](args, cfg)


if __name__ == '__main__':
    main()
