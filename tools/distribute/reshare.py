#!/usr/bin/env python3
"""
reshare.py: picks a well-received post from 60 to 90 days ago for a second life (founder approval, December 10, 2026;
PLAYBOOK.md section 7d).

  python3 tools/distribute/reshare.py --state <distribution-log checkout> [--today YYYY-MM-DD] [--max 1]

Reads the newest metrics snapshot (<state>/metrics/<date>.json, written weekly by metrics.py), adds up each post's
interactions over its platforms, and lists at most --max candidates that:
  - were sent 60 to 90 days ago, are study posts (launch thread, discovery post or a content-bank post) and carried a
    chart or card;
  - did clearly well: at least MIN_INTERACTIONS and in the top quarter of the posts sent in the window;
  - were never deleted (retracted/ in the state folder), and have numbers (missing is not zero);
  - have no reshare yet (no bank post with reshare_of naming them).
It prints what an agent needs to write the reshare into the study's bank: a NEW post (not the old text reworded: the
bank check refuses more than 50% word overlap), with a chart, reshare_of = the original, status reserve. Then
`bank.py release --count 1` queues it on the next free day, inside the four-days-a-week cap, and the usual checks and
outside review apply. This tool writes nothing and never posts.
"""
import argparse, datetime as dt, glob, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bank as B  # noqa: E402

AGE_MIN, AGE_MAX = 60, 90
MIN_INTERACTIONS = 5


def interactions(c):
    return sum((c or {}).get(k, 0) or 0 for k in ('likes', 'reposts', 'replies', 'quotes'))


def latest_snapshot(state):
    files = sorted(glob.glob(os.path.join(state, 'metrics', '20*.json')))
    return json.load(open(files[-1])) if files else []


def origin(post_id, banks):
    """(slug, reshare_of value) for a study post id, or None for posts that can't be reshared."""
    for b in banks:
        slug = b['slug']
        if post_id.endswith(f'-{slug}-thread'):
            return slug, 'announcement'
        if post_id.endswith(f'-{slug}-discovery'):
            return slug, 'discovery'
        if f'-{slug}-bank-' in post_id:
            return slug, post_id.rsplit('-bank-', 1)[1]
    return None


def already(banks):
    return {(b['slug'], p['reshare_of']) for b in banks for p in b.get('post', []) if p.get('reshare_of')}


def withdrawn(state):
    root = os.path.join(state, 'retracted')
    return set(os.listdir(root)) if os.path.isdir(root) else set()


def candidates(snapshot, banks, today, limit=1, gone=()):
    by = {}
    for r in snapshot:
        if not r.get('counts') or r['post'] in gone:
            continue
        sent = dt.datetime.fromisoformat(r['scheduled']).date()
        e = by.setdefault(r['post'], {'post': r['post'], 'sent': sent, 'score': 0, 'urls': [], 'labels': r.get('labels', {})})
        e['score'] += interactions(r['counts'])
        e['urls'] += r.get('urls', [])[:1]
    if not by:
        return []
    cut = max(MIN_INTERACTIONS, statistics.quantiles([e['score'] for e in by.values()], n=4)[-1] if len(by) >= 4 else MIN_INTERACTIONS)
    done = already(banks)
    out = []
    for e in sorted(by.values(), key=lambda e: -e['score']):
        age = (today - e['sent']).days
        o = origin(e['post'], banks)
        if not (AGE_MIN <= age <= AGE_MAX) or e['score'] < cut or not o or o in done:
            continue
        if o[1] not in ('announcement', 'discovery') and e['labels'].get('visual') not in ('chart', 'card'):
            continue
        out.append({**e, 'slug': o[0], 'reshare_of': o[1], 'age_days': age, 'threshold': cut})
        if len(out) >= limit:
            break
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state', required=True)
    ap.add_argument('--today')
    ap.add_argument('--max', type=int, default=1)
    a = ap.parse_args(argv)
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    cands = candidates(latest_snapshot(a.state), B.all_banks(), today, a.max, withdrawn(a.state))
    if not cands:
        print(f'No reshare candidate today (posts {AGE_MIN}-{AGE_MAX} days old, top quarter, at least {MIN_INTERACTIONS} interactions).')
        return 0
    for c in cands:
        print(f'Reshare candidate: {c["post"]} ({c["age_days"]} days ago, {c["score"]} interactions; threshold {c["threshold"]:g})')
        print(f'  original: {", ".join(c["urls"])}')
        print(f'  write into distribution/bank/{c["slug"]}.toml a NEW [[post]] with reshare_of = "{c["reshare_of"]}", '
              'status = "reserve", a chart or card, claims; then bank.py check and bank.py release --count 1')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
