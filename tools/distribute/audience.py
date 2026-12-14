#!/usr/bin/env python3
"""
audience.py: the daily X follow queue, follow-back tracking and the daily audience report (founder brief, Dec 10, 2026;
distribution/PLAYBOOK.md section 12d).

  python3 tools/distribute/audience.py daily --store <private>/follows --state <distribution-log checkout> [--dry-run]

X: we never operate X. The tool only picks up to 20 X accounts a day for the founder to follow by hand, ranked, each with
a direct profile link, the reason, a category and a score. Candidates come from:
  * X handles that accounts put on their own Bluesky or Nostr profiles (discovered.jsonl, written by follows.py);
  * <store>/x-research.jsonl: accounts found by the daily research session (one JSON object per line:
    {"handle", "name", "why", "evidence", "category", "score" 0-5, "date"});
Free only (founder decision, Dec 10, 2026: "free only, no API"): the tool never calls X at all. Links are built from
the handle the account published itself, so they are marked untested. <store>/x-recommended.jsonl keeps every
recommendation, so nobody is listed twice, and FOLLOWS.md lists them day by day next to the automatic follows.

Instagram, Threads and TikTok (Dec 14, 2026) work the same way: none has a follow API and automating their apps breaks
their terms, so each gets a short daily list ([hand_queue] in follows.toml) from the links accounts put on their own
Bluesky/Nostr profiles (discovered.jsonl "hand_handles") and <store>/<platform>-research.jsonl, with history in
<store>/<platform>-recommended.jsonl.

Everything that names an account stays in <store> (the private research repository). This script prints counts only.
"""
import argparse, datetime as dt, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import follows as F

HANDLE_RE = re.compile(r'^[A-Za-z0-9_]{1,15}$')

# Platforms followed by hand (no follow API; automating their apps breaks their terms). X since Dec 10, 2026; Instagram,
# Threads and TikTok since Dec 14, 2026 (founder: "same as tik tok auto add if possible": not possible, so by hand).
HAND = {
    'x': {'label': 'X', 'url': 'https://x.com/{h}', 're': HANDLE_RE},
    'instagram': {'label': 'Instagram', 'url': 'https://www.instagram.com/{h}/', 're': re.compile(r'^[a-z0-9._]{1,30}$')},
    'threads': {'label': 'Threads', 'url': 'https://www.threads.com/@{h}', 're': re.compile(r'^[a-z0-9._]{1,30}$')},
    'tiktok': {'label': 'TikTok', 'url': 'https://www.tiktok.com/@{h}', 're': re.compile(r'^[a-z0-9._]{2,24}$')},
}
OTHER_HAND = ('instagram', 'threads', 'tiktok')


def log(msg):
    print(msg, flush=True)


def read_jsonl(path):
    if not os.path.isfile(path):
        return []
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def append_jsonl(path, rows):
    with open(path, 'a') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n')


def qcfg(cfg, platform='x'):
    if platform == 'x':
        x = dict(cfg.get('x_queue', {}))
        x['size'] = max(0, min(int(x.get('size', 20)), 20))
    else:
        x = dict(cfg.get('hand_queue', {}))
        x['size'] = max(0, min(int(x.get(platform, x.get('size', 5))), 20))
    x.setdefault('min_score', 2)
    return x


def hist_name(platform):
    return f'{platform}-recommended.jsonl'


def research_name(platform):
    return f'{platform}-research.jsonl'


# ---- candidates ---------------------------------------------------------------------------------------------------

def gather(store_root, cfg, veto, history, platform='x'):
    """Unique candidates for one hand-follow platform from the audience record and the research file, minus history
    and vetoes, best first."""
    rx = HAND[platform]['re']
    done = {h['handle'].lower() for h in history}
    pool = {}
    for r in read_jsonl(os.path.join(store_root, 'discovered.jsonl')):
        h = ((r.get('x_handle') if platform == 'x' else (r.get('hand_handles') or {}).get(platform)) or '').lower()
        if not h or not rx.match(h) or not F.passes_screen(r, cfg):
            continue
        score = (3 if r['signal'] == 'cited' else 1) + min(len(r.get('categories', [])), 3)
        if r.get('followers') is not None and r['followers'] < 5000:
            score += 0.5
        why = (f'cited or discussed our work on {r["platform"]}' if r['signal'] == 'cited' else
               f'posts on our topics on {r["platform"]} ({r.get("source", "")})')
        cand = {'handle': h, 'name': r.get('name') or r.get('handle') or h, 'score': score, 'why': why,
                'category': ', '.join(r.get('categories', [])[:2]) or 'bitcoin economics',
                'evidence': r.get('evidence', ''), 'source': f'{r["platform"]} profile'}
        if h not in pool or pool[h]['score'] < score:
            pool[h] = cand
    for r in read_jsonl(os.path.join(store_root, research_name(platform))):
        h = (r.get('handle') or '').lstrip('@').lower()
        if not rx.match(h):
            continue
        cand = {'handle': h, 'name': r.get('name') or h, 'score': float(r.get('score', 2)), 'why': r.get('why', ''),
                'category': r.get('category', ''), 'evidence': r.get('evidence', ''), 'source': 'web research'}
        if h not in pool or pool[h]['score'] < cand['score']:
            pool[h] = cand
    out = [c for h, c in pool.items() if h not in done and not F.is_vetoed(veto, platform, {'id': h, 'handle': h})]
    return sorted(out, key=lambda c: -c['score'])


# ---- daily queue --------------------------------------------------------------------------------------------------

def build_queue(cfg, store_root, veto, now, platform='x'):
    """Today's queue for one platform (X up to 20, best first) from free sources, appended to the history."""
    xq = qcfg(cfg, platform)
    hist_path = os.path.join(store_root, hist_name(platform))
    history = read_jsonl(hist_path)
    today = [dict(h, tested=False) for h in history
             if h.get('status') == 'recommended' and h['date'][:10] == now.date().isoformat()]
    if today:     # a second run on the same day shows the same list rather than a new one
        return today, {'candidates': len(today)}
    pool = [c for c in gather(store_root, cfg, veto, history, platform) if c['score'] >= xq['min_score']]
    rows = [dict(c, tested=False) for c in pool[: xq['size']]]
    append_jsonl(hist_path, [{'date': F.iso(now), 'handle': r['handle'], 'name': r['name'], 'score': r['score'],
                              'why': r['why'], 'category': r['category'], 'evidence': r['evidence'],
                              'source': r['source'], 'status': 'recommended'} for r in rows])
    return rows, {'candidates': len(pool)}


def queue_markdown(rows, stats, platform='x'):
    label = HAND[platform]['label']
    if not rows:
        return f'No new {label} accounts today ({stats["candidates"]} new candidates).\n'
    lines = []
    for i, r in enumerate(rows, 1):
        name = r['name'].replace('[', '(').replace(']', ')')
        lines.append(f'{i}. [{name} (@{r["handle"]})]({HAND[platform]["url"].format(h=r["handle"])}) · {r["why"]} · '
                     f'{r["category"] or "general"} · score {r["score"]:g}')
    return '\n'.join(lines) + ('\n\nEach handle is one the account published on its own profile or site. Links are not '
                                f'checked against {label} (free only), so skip any that no longer open.\n')


# ---- follow-backs -------------------------------------------------------------------------------------------------

def follow_backs(store, clients):
    """{platform: set of account ids that follow us back}, from each platform's own data."""
    out = {}
    for platform, client in clients.items():
        ids = sorted({e['account']['id'] for e in store.entries if e['platform'] == platform and e['action'] == 'follow'})
        if not ids:
            continue
        try:
            out[platform] = client.followed_by(ids)
        except Exception as e:
            log(f'{platform}: follow-back check failed ({type(e).__name__})')
    return out


# ---- report -------------------------------------------------------------------------------------------------------

def report(store, rows, xstats, backs, now, targets, submissions, directory_notes='', hand=None):
    day = now.date()
    since = now - dt.timedelta(days=1)
    week = now - dt.timedelta(days=7)
    disc = read_jsonl(os.path.join(store.root, 'discovered.jsonl'))
    hist = read_jsonl(os.path.join(store.root, 'x-recommended.jsonl'))
    out = [f'# Audience report, {day.isoformat()}', '']
    out += ['## A. X: accounts to follow by hand', '', queue_markdown(rows, xstats)]
    for p in OTHER_HAND:
        if hand and p in hand:
            prow, pst = hand[p]
            out += [f'### {HAND[p]["label"]}: accounts to follow by hand', '', queue_markdown(prow, pst, p)]
    out += ['## B. Bluesky and Nostr', '']
    for p in ('bluesky', 'nostr'):
        d24 = sum(1 for r in disc if r['platform'] == p and F.parse_time(r['date']) >= since)
        f24 = sum(1 for e in store.entries if e['platform'] == p and e['action'] == 'follow'
                  and F.parse_time(e['time']) >= since)
        total = sum(1 for e in store.entries if e['platform'] == p and e['action'] == 'follow')
        fb = len(backs.get(p, set()))
        pause = store.paused(p, now)
        out.append(f'- **{p.capitalize()}:** {d24} relevant accounts found, {f24} followed in the last 24 hours '
                   f'({total} in all, {fb} follow us back).' + (f' **Paused:** {pause["reason"][:160]}' if pause else ''))
    out += ['', '## C. Directories and resource lists', '']
    status = {}
    for t in targets.values():
        status[t.get('status', '?')] = status.get(t.get('status', '?'), 0) + 1
    opened = [s for s in submissions if s.get('status') == 'opened']
    failed = [s for s in submissions if s.get('status') == 'failed']
    out.append(f'- Targets: {status.get("verified", 0)} verified, {status.get("candidate", 0)} to check, '
               f'{status.get("not-a-fit", 0)} not a fit.')
    out.append(f'- Submissions opened: {len(opened)} in all' + (f'; {len(failed)} failed' if failed else '') + '.')
    if directory_notes:
        out.append(directory_notes)
    out += ['', '## D. What is working', '']
    by_src = {}
    for e in store.entries:
        if e['action'] != 'follow' or F.parse_time(e['time']) > now - dt.timedelta(days=3):
            continue
        src = e['why'].get('signal', '?')
        n, b = by_src.get(src, (0, 0))
        by_src[src] = (n + 1, b + (e['account']['id'] in backs.get(e['platform'], set())))
    if by_src:
        out.append('- Follow-back rate by how we found them (follows older than 3 days): ' + '; '.join(
            f'{ {"cited": "cited us", "topic": "topic search", "network": "second-degree"}.get(k, k)} {b}/{n}'
            for k, (n, b) in sorted(by_src.items())) + '.')
    cats = {}
    for r in disc:
        if F.parse_time(r['date']) >= week:
            for c in r.get('categories', []) or ['other']:
                cats[c] = cats.get(c, 0) + 1
    if cats:
        out.append('- Accounts found this week by field: ' + ', '.join(
            f'{k} {v}' for k, v in sorted(cats.items(), key=lambda kv: -kv[1])[:6]) + '.')
    rec = [h for h in hist if h.get('status') == 'recommended']
    if rec:
        out.append(f'- X: {len(rec)} accounts recommended so far.')
    if len(out) and out[-1] == '':
        out.pop()
    return '\n'.join(out).rstrip() + '\n'


def load_submissions(state):
    d = os.path.join(state or '', 'submissions')
    if not state or not os.path.isdir(d):
        return []
    out = []
    for fn in sorted(os.listdir(d)):
        with open(os.path.join(d, fn)) as f:
            out.append(json.load(f))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('command', choices=['daily'])
    ap.add_argument('--store', required=True)
    ap.add_argument('--state', help='distribution-log checkout (submission records)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    cfg = F.load_config()
    on, why = F.switched_on(cfg)
    now = F.utcnow()
    store = F.Store(a.store)
    veto = F.load_veto(os.path.join(a.store, 'veto.txt'))
    rows, xstats = [], {'candidates': 0}
    hand = {}
    if not on:
        log(f'Follows are off ({why}): no X list today.')
    elif a.dry_run:
        pool = gather(a.store, cfg, veto, read_jsonl(os.path.join(a.store, 'x-recommended.jsonl')))
        log(f'dry run: {len(pool)} X candidates; nothing recorded')
    else:
        rows, xstats = build_queue(cfg, a.store, veto, now)
        for p in OTHER_HAND:
            hand[p] = build_queue(cfg, a.store, veto, now, p)
            log(f'{p} list: {len(hand[p][0])} accounts ({hand[p][1]["candidates"]} candidates)')
    log(f'x list: {len(rows)} accounts ({xstats["candidates"]} candidates)')
    clients = {}
    if on and not a.dry_run:
        for p in ('bluesky', 'nostr'):
            try:
                clients[p] = F.make_client(p, store)
            except Exception as e:
                log(f'{p}: no follow-back check ({type(e).__name__})')
    backs = follow_backs(store, clients)
    import submit
    text = report(store, rows, xstats, backs, now, submit.load_targets(), load_submissions(a.state), hand=hand)
    if a.dry_run:
        log(f'dry run: report of {len(text.splitlines())} lines not saved')
        return 0
    with open(os.path.join(a.store, 'followbacks.json'), 'w') as f:
        json.dump({p: sorted(v) for p, v in backs.items()}, f, indent=1)
        f.write('\n')
    store.write_report()
    os.makedirs(os.path.join(a.store, 'reports'), exist_ok=True)
    for name in (f'{now.date().isoformat()}.md', 'latest.md'):
        with open(os.path.join(a.store, 'reports', name), 'w') as f:
            f.write(text)
    log(f'report written ({len(text.splitlines())} lines)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
