#!/usr/bin/env python3
"""Inputs for the Claude shadow post review (founder, Dec 30, 2026: test Claude as the post reviewer next to the OpenAI one;
the OpenAI review stays the real gate until Claude holds 90% recall on critical findings under the current brief).

  python3 tools/distribute/shadow_inputs.py --since 2026-12-31 --out /tmp/shadow

Writes, for every post whose OpenAI review (distribution/reviews/<id>/review.json or the post's own folder) is dated on or
after --since: <out>/system.txt (the reviewer brief and voice guide exactly as OpenAI gets them), <out>/in/<n>.txt (one request
per source page, the same grouping as production), and <out>/openai.json (per post: the OpenAI verdict, whether it had a
critical finding, and the finding texts), so the Claude answers can be scored against it. No OpenAI call, no key."""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q, review_posts as R  # noqa: E402


def reviewed_since(p, since):
    for d in (os.path.join(q.ROOT, 'distribution', 'reviews', p.id), p.dir):
        f = os.path.join(d, 'review.json')
        if os.path.isfile(f):
            try: rec = json.load(open(f, encoding='utf-8'))
            except ValueError: continue
            if str(rec.get('date', '')) >= since: return rec
    return None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--since', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    os.makedirs(os.path.join(a.out, 'in'), exist_ok=True)
    posts, _ = q.load_all()
    work = [(p, r) for p in posts for r in [reviewed_since(p, a.since)] if r]
    open(os.path.join(a.out, 'system.txt'), 'w', encoding='utf-8').write(R.system_prompt())
    groups, ref = {}, {}
    for p, r in work:
        groups.setdefault(p.source or '', []).append(p)
        crit = [f.get('problem', '') for f in r.get('findings') or [] if str(f.get('severity', '')).lower() == 'critical']
        ref[p.id] = {'critical': bool(crit), 'findings': crit, 'verdict': r.get('verdict'), 'model': r.get('model'), 'date': r.get('date')}
    n = 0
    for src_url, group in groups.items():
        src = R.source_text(group[0])
        while group:
            batch, size = [], len(src.encode()) + len(R.MULTI.encode())
            for p in list(group):
                t = R.post_text(p)
                if batch and size + len(t.encode()) > R.MAX_BYTES: break
                batch.append((p, t)); size += len(t.encode()); group.remove(p)
            user = (R.MULTI + '\n\n' + '\n\n'.join(f'===== POST {p.id} =====\n{t}' for p, t in batch) + '\n\n'
                    + (src or '(no published source text found for these posts)'))
            open(os.path.join(a.out, 'in', f'{n}.txt'), 'w', encoding='utf-8').write(user); n += 1
    json.dump(ref, open(os.path.join(a.out, 'openai.json'), 'w'), indent=1)
    print(f'{len(work)} post(s) in {n} request(s) written to {a.out}')


if __name__ == '__main__':
    main()
