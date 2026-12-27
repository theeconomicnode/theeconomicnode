#!/usr/bin/env python3
"""
shadow_review.py: two-week side-by-side test of Claude as post reviewer (founder, December 26, 2026, decision card
"Yes, run the test": "Claude reviews posts alongside the current outside reviewer for two weeks; I report catch rate
and cost").

The outside reviewer (review_posts.py) stays the only gate. Nothing here is read by check.py or publish.py, and no
record is written into the repository: the pairs live in the project's shared files (--store), so the test cannot
block, release or change a post.

  export --store DIR --work DIR   for every queued post that has an outside review of its exact current text and no
                                  Claude review of that text yet: write <work>/<post id>.request.txt (the same brief,
                                  post text and published source the outside reviewer was sent, one post per request)
                                  and <work>/manifest.json. Run after laying the post-reviews branch over
                                  distribution/reviews (overlay_reviews.py), or reviews of posts on main are missed.
  record --store DIR --work DIR --model NAME
                                  read each <work>/<post id>.answer.json (the reviewer's JSON answer), and save the pair
                                  (outside record, Claude record) as <store>/pairs/<post id>.<sha8>.json
  report --store DIR              agreement on blocking, the disagreements to judge by hand, and cost per review

The Claude reviewer must be a FRESH session that sees only the request file (it must not have written the post).
The test ends on END; `export` then writes nothing.
"""
import argparse, datetime as dt, glob, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q        # noqa: E402

START = dt.date(2026, 12, 26)
END = dt.date(2027, 1, 9)     # last day a post is taken into the test
SINGLE = ('Review the one post below against the published source that follows it, exactly as the brief says. Answer '
          'with JSON only: {"verdict": ..., "findings": [...], "could_not_verify": [...]}, with the fields the brief '
          'asks for.')

def pair_path(store, pid, sha):
    return os.path.join(store, 'pairs', f'{pid}.{sha[:8]}.json')


def findings_of(out):
    return [{'id': f'F{i}', 'severity': str(f.get('severity', 'major')).lower(), 'rule': f.get('rule'),
             'where': f.get('where', ''), 'problem': f.get('problem', ''), 'fix': f.get('fix', '')}
            for i, f in enumerate(out.get('findings') or [], 1) if isinstance(f, dict)]


def criticals(rec):
    return [x for x in (rec or {}).get('findings', []) if x.get('severity') == 'critical']


def export(store, work, today=None, limit=12):
    import review_posts as RP
    today = today or dt.date.today()
    os.makedirs(work, exist_ok=True)
    manifest = []
    if today > END:   # the last days' manifest stays as it is, so `record` can still save its answers
        print(f'The test ended on {END}: nothing exported. Run `report`.')
        return manifest
    system = RP.system_prompt()
    posts, _ = q.load_all()
    for p in sorted(posts, key=lambda p: str(p.scheduled)):
        if len(manifest) >= limit:
            break
        if not q.needs_review(p):
            continue
        _, rec = q.current_review(p)
        if not rec or rec.get('reviewer') != 'openai' or rec.get('date', '') < START.isoformat():
            continue
        sha = rec['post_sha256']
        if os.path.isfile(pair_path(store, p.id, sha)):
            continue
        if rec.get('source_sha256') and rec['source_sha256'] != RP.source_sha(p):
            print(f'Skipped {p.id}: its page changed after the outside review, so the two would not see the same source.')
            continue
        src = RP.source_text(p)
        request = (system + '\n\n===== REQUEST =====\n' + SINGLE + f'\n\n===== POST {p.id} =====\n' + RP.post_text(p)
                   + '\n\n' + (src or '(no published source text found for this post)'))
        open(os.path.join(work, f'{p.id}.request.txt'), 'w', encoding='utf-8').write(request)
        old = os.path.join(work, f'{p.id}.answer.json')
        if os.path.isfile(old):   # an answer left from an earlier text of this post
            os.remove(old)
        manifest.append({'post': p.id, 'post_sha256': sha, 'request_chars': len(request), 'outside': rec,
                         'brief_sha256': hashlib.sha256(system.encode()).hexdigest()})
        print(f'Exported {p.id}')
    json.dump(manifest, open(os.path.join(work, 'manifest.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(f'{len(manifest)} post(s) to review; answers go to {work}/<post id>.answer.json')
    return manifest


def record(store, work, model, today=None):
    today = today or dt.date.today()
    os.makedirs(os.path.join(store, 'pairs'), exist_ok=True)
    saved = 0
    for m in json.load(open(os.path.join(work, 'manifest.json'), encoding='utf-8')):
        f = os.path.join(work, f'{m["post"]}.answer.json')
        try:
            raw = open(f, encoding='utf-8').read()
            out = json.loads(raw)
            if isinstance(out, dict) and isinstance(out.get('posts'), list) and len(out['posts']) == 1:
                out = out['posts'][0]
            assert isinstance(out, dict) and 'verdict' in out and isinstance(out.get('findings'), list)
        except (OSError, ValueError, AssertionError):
            print(f'No usable answer for {m["post"]}: left for the next run.')
            continue
        claude = {'post': m['post'], 'post_sha256': m['post_sha256'], 'reviewer': 'claude', 'model': model,
                  'date': today.isoformat(), 'brief_sha256': m.get('brief_sha256'), 'request_chars': m['request_chars'], 'answer_chars': len(raw),
                  'verdict': out.get('verdict', ''), 'findings': findings_of(out),
                  'could_not_verify': out.get('could_not_verify') or []}
        json.dump({'post': m['post'], 'post_sha256': m['post_sha256'], 'outside': m['outside'], 'claude': claude},
                  open(pair_path(store, m['post'], m['post_sha256']), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        saved += 1
    print(f'{saved} pair(s) saved under {store}/pairs')
    return saved


def report(store):
    pairs = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(store, 'pairs', '*.json')))]
    L = [f'# Claude as post reviewer, side by side ({START:%b %d, %Y} to {END:%b %d, %Y})', '',
         'The outside reviewer stayed the only gate. Claude reviewed the same text of the same posts with the same brief.', '']
    if not pairs:
        return '\n'.join(L + ['No pairs yet.']) + '\n'
    both = [x for x in pairs if criticals(x['outside']) and criticals(x['claude'])]
    only_out = [x for x in pairs if criticals(x['outside']) and not criticals(x['claude'])]
    only_claude = [x for x in pairs if criticals(x['claude']) and not criticals(x['outside'])]
    neither = len(pairs) - len(both) - len(only_out) - len(only_claude)
    out_cost = [x['outside'].get('cost_usd') or 0 for x in pairs]
    model = pairs[-1]['claude']['model']
    tin = sum(x['claude']['request_chars'] for x in pairs) / 4
    tout = sum(x['claude']['answer_chars'] for x in pairs) / 4
    L += [f'Reviews compared: {len(pairs)}', '',
          '| | Claude blocks | Claude passes |', '|---|---|---|',
          f'| Outside reviewer blocks | {len(both)} | {len(only_out)} |',
          f'| Outside reviewer passes | {len(only_claude)} | {neither} |', '',
          f'Outside reviewer ({pairs[-1]["outside"].get("model")}): ${sum(out_cost):.2f} billed, about '
          f'${sum(out_cost) / len(pairs):.3f} a review.',
          f'Claude ({model}): $0 billed (runs inside the Claude plan); about {tin + tout:,.0f} tokens in all, '
          f'{(tin + tout) / len(pairs):,.0f} a review (estimated from text length).']
    L += ['', 'A block by one reviewer alone is not a catch until a person judges it against the page. '
          'Each one-sided block is listed for that:', '']
    for name, group, side in (('Outside reviewer blocked, Claude passed', only_out, 'outside'),
                              ('Claude blocked, outside reviewer passed', only_claude, 'claude')):
        L += [f'## {name} ({len(group)})', '']
        for x in group:
            L += [f'- {x["post"]}: ' + ' / '.join(c['problem'] for c in criticals(x[side]))]
        L += ['' if group else 'None.', '']
    return '\n'.join(L) + '\n'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('export', 'record', 'report'))
    ap.add_argument('--store', required=True)
    ap.add_argument('--work')
    ap.add_argument('--model', default='claude-sonnet-5-6')
    ap.add_argument('--max', type=int, default=12)
    a = ap.parse_args(argv)
    if a.cmd == 'report':
        print(report(a.store))
        return 0
    if not a.work:
        ap.error('--work is needed')
    export(a.store, a.work, limit=a.max) if a.cmd == 'export' else record(a.store, a.work, a.model)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
