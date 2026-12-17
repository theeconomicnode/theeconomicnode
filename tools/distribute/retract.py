#!/usr/bin/env python3
"""
retract.py: deletes posts that already went out, where the platform lets us, and records what it did.

  python3 tools/distribute/retract.py --state <distribution-log folder> [--dry-run]

Reads distribution/retract.toml (one [[retract]] entry per post: id, reason, optional platforms). For each entry and
platform that has a sent record at <state>/posts/<id>/<platform>.json and no record yet at
<state>/retracted/<id>/<platform>.json, it deletes the post and writes that record. The sent record stays where it is,
so the publisher never sends the old text again.

What can be deleted from here:
  bluesky   com.atproto.repo.deleteRecord for every part of the post
  x         DELETE /2/tweets/:id for every part (the rotating OAuth 2.0 token, as in publish.py)
  nostr     a NIP-09 deletion request (kind 5) for the post's notes; relays that honour NIP-09 drop them. The long-form
            article copy of a study (naddr) is the study itself and is kept.
What can't: YouTube (our token is upload-only), and Instagram, TikTok and Threads (sent through Buffer, whose API deletes
only its own copy). Those are listed under "by hand" in the record, for the founder to delete in the apps.

Founder decision, December 16, 2026: posts that answer a question the reader never sees, or are too technical, are
deleted on every platform and replaced by plain, standalone posts ("delete and redo any that are like that. you can
repost"). An entry here is approved by the merge of the pull request that adds it.
"""
import argparse, datetime as dt, json, os, sys, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q
import platforms as P

AUTO = ('bluesky', 'x', 'nostr')
BY_HAND = ('youtube', 'instagram', 'tiktok', 'threads', 'facebook')
LIST = os.path.join(q.ROOT, 'distribution', 'retract.toml')


def entries(path=LIST):
    if not os.path.isfile(path):
        return []
    with open(path, 'rb') as f:
        return tomllib.load(f).get('retract', [])


def check(path=LIST):
    """Errors in retract.toml: every entry needs an id that names a post we hold and a reason."""
    E = []
    held = {d for base in ('queue', 'held') for d in os.listdir(os.path.join(q.ROOT, 'distribution', base))
            if os.path.isdir(os.path.join(q.ROOT, 'distribution', base))}
    for i, e in enumerate(entries(path)):
        if not e.get('id') or not e.get('reason'):
            E.append(f'retract.toml entry {i + 1}: needs id and reason')
        elif e['id'] not in held:
            E.append(f'retract.toml entry {i + 1}: no post {e["id"]} in distribution/queue or distribution/held')
        for p in e.get('platforms', []):
            if p not in AUTO + BY_HAND:
                E.append(f'retract.toml {e.get("id")}: unknown platform {p}')
    return E


def delete_bluesky(ids):
    import requests
    service = os.environ.get('BLUESKY_SERVICE', '').strip() or 'https://bsky.social'
    s = requests.Session()
    sess = P._check(s.post(f'{service}/xrpc/com.atproto.server.createSession', timeout=P.TIMEOUT,
                           json={'identifier': P._env('BLUESKY_HANDLE'), 'password': P._env('BLUESKY_APP_PASSWORD')})).json()
    s.headers['Authorization'] = f'Bearer {sess["accessJwt"]}'
    done = []
    for uri in reversed(ids):          # replies first, then the root
        repo, coll, rkey = uri[len('at://'):].split('/')
        r = s.post(f'{service}/xrpc/com.atproto.repo.deleteRecord', timeout=P.TIMEOUT,
                   json={'repo': repo, 'collection': coll, 'rkey': rkey})
        if not r.ok and r.status_code != 400:
            P._check(r)
        done.append(uri)
    return done


def delete_x(ids):
    import requests
    h = {'Authorization': f'Bearer {P.x_access_token()}'}
    done = []
    for tid in reversed(ids):
        r = requests.delete(f'https://api.x.com/2/tweets/{tid}', headers=h, timeout=P.TIMEOUT)
        if r.status_code == 404:
            done.append(tid)
            continue
        P._check(r)
        done.append(tid)
    return done


def delete_nostr(ids, reason):
    notes = [i for i in ids if len(i) == 64 and all(c in '0123456789abcdef' for c in i)]
    if not notes:
        return []
    key, pubkey = P.nostr_keys()
    ev = P.nostr_event(key, pubkey, 5, reason, [['e', i] for i in notes] + [['k', '1']])
    P.nostr_send(ev)
    return notes


def run(state, dry_run=False):
    P.STATE_DIR = state
    out = []
    for e in entries():
        pid, reason = e['id'], e['reason']
        plats = e.get('platforms') or list(AUTO + BY_HAND)
        for plat in plats:
            sent = os.path.join(state, 'posts', pid, f'{plat}.json')
            done = os.path.join(state, 'retracted', pid, f'{plat}.json')
            if not os.path.isfile(sent) or os.path.isfile(done):
                continue
            rec = json.load(open(sent))
            ids, urls = rec.get('ids') or [], rec.get('urls') or []
            if rec.get('status') != 'posted' or not ids:
                continue
            row = {'reason': reason, 'urls': urls, 'retracted_at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}
            if plat in BY_HAND or (plat in AUTO and not P.configured(plat)):
                row['status'] = 'by hand'
                out.append(f'BY HAND {pid} {plat}: ' + ' '.join(urls))
            elif dry_run:
                out.append(f'would delete {pid} {plat}: ' + ' '.join(urls))
                continue
            else:
                try:
                    gone = {'bluesky': delete_bluesky, 'x': delete_x}[plat](ids) if plat != 'nostr' else delete_nostr(ids, reason)
                    row.update(status='deleted', ids=gone)
                    out.append(f'deleted {pid} {plat}: {len(gone)} item(s)')
                except Exception as ex:
                    out.append(f'FAILED {pid} {plat}: {type(ex).__name__}: {str(ex)[:300]}')
                    continue
            if not dry_run:
                os.makedirs(os.path.dirname(done), exist_ok=True)
                with open(done, 'w') as f:
                    json.dump(row, f, indent=2)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    if os.environ.get('DISTRIBUTION_ENABLED', '').lower() != 'true' and not a.dry_run:
        print('DISTRIBUTION_ENABLED is not true: nothing deleted')
        return 0
    lines = run(a.state, a.dry_run)
    print('\n'.join(lines) or 'nothing to retract')
    return 1 if any(l.startswith('FAILED') for l in lines) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
