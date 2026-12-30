#!/usr/bin/env python3
"""
review_catches.py: after a reviewer eval (tools/review_evals.py), checks that each catch was made for a real reason
(founder, Dec 30, 2026, outside assurance audit). The score counts any critical finding on a bad post, and any critical or
major finding near a known fault in a translation, so a wrong reason can pass. The agent who changed the model or the
instructions reads the stored answers next to the known faults. No model call, no new run.

  python3 tools/review_catches.py show <result.json> --sets <research>/evals/reviewers
        every catch of each arm that was sent: its id, the known fault, what the reviewer said
  python3 tools/review_catches.py record <result.json> --sets ... --root <checkout of the branch> [--wrong ID ...]
        --wrong lists the catches that name neither the known fault nor another real one ("arm|case" for a post,
        "arm|case|segment" for a translation; the ids show prints). They stop counting: a candidate whose recall falls
        below the baseline's becomes FAIL, in the result file and in the branch's tools/review_models.json, so its routing
        check fails. Run it again with the right ids to correct a mistake. Commit both files. A baseline reused from earlier runs keeps its unchecked recall, which is the stricter comparison.
"""
import argparse, datetime as dt, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_evals as E   # noqa: E402


def catches(arm, sets):
    """[(id, known fault, what the reviewer said)] for one arm of a result."""
    cases = {c['id']: c for c in E.requests_for(arm['job'], os.path.join(sets, arm['set']))[0]}
    out = []
    for cid, r in arm['cases'].items():
        gold = cases[cid].get('gold') or []
        if arm['job'] == 'posts':
            if r['label'] == 'block' and r.get('blocked'):
                out.append((f'{arm["arm"]}|{cid}', '; '.join(g['problem'] for g in gold) or '(not stored)', r['critical']))
        else:
            for seg, said in (r.get('catches') or {}).items():
                known = '; '.join(g['problem'] for g in gold if str(g['segment']) == seg)
                out.append((f'{arm["arm"]}|{cid}|{seg}', known or '(not stored)', said))
    return out


def recall(arm, wrong):
    """The arm's recall without the wrong catches, by the same formula as review_evals.score."""
    if arm['job'] == 'posts':
        blk = [(k, c) for k, c in arm['cases'].items() if c['label'] == 'block']
        return sum(bool(c['blocked']) and f'{arm["arm"]}|{k}' not in wrong for k, c in blk) / max(1, len(blk))
    shares = []
    for k, c in arm['cases'].items():
        if c.get('unusable'):
            shares.append(0.0)
            continue
        bad = sum(f'{arm["arm"]}|{k}|{s}' in wrong for s in c['catches'])
        shares.append((c['caught'] - bad) / c['gold'])
    return sum(shares) / max(1, len(shares))


def record(d, sets, wrong):
    """Adds the checked recall to each arm that was sent and fails a candidate that falls below its baseline."""
    sent = [a for a in d['arms'] if not a.get('cached_baseline')]
    known = {c[0] for a in sent for c in catches(a, sets)}
    if set(wrong) - known:
        raise SystemExit('Not a catch in this result: ' + ', '.join(sorted(set(wrong) - known)))
    today = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')
    for a in sent:
        own = [c[0] for c in catches(a, sets)]
        a['catches'] = {'checked': len(own), 'wrong': [i for i in own if i in wrong], 'recall': round(recall(a, wrong), 3), 'date': today}
    for a in sent:
        base = next(b for b in d['arms'] if b['job'] == a['job'] and b['arm'] == 'baseline')
        floor = (base.get('catches') or {}).get('recall', round(base['recall'], 3))
        if 'run_verdict' not in a:   # what the run itself said, so a corrected record starts from it again
            a['run_verdict'], a['run_why'] = a.get('verdict'), a.get('why') or []
        if a['run_verdict']:
            a['verdict'], a['why'] = a['run_verdict'], list(a['run_why'])
        if a is not base and a.get('verdict') == 'PASS' and a['catches']['recall'] < floor:
            a['verdict'] = 'FAIL'
            a['why'] += [f'recall {a["catches"]["recall"]:.2f} once wrong reasons are left out < baseline {floor:.2f}']


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['show', 'record'])
    ap.add_argument('result')
    ap.add_argument('--sets', required=True)
    ap.add_argument('--root', help='checkout whose tools/review_models.json holds the recorded pass')
    ap.add_argument('--wrong', nargs='*', default=[])
    a = ap.parse_args(argv)
    with open(a.result, encoding='utf-8') as f:
        d = json.load(f)
    for x in d['arms']:
        if not x.get('set_sha256') or E.set_sha(x['job'], os.path.join(a.sets, x['set'])) != x['set_sha256']:
            raise SystemExit(f'{x["job"]}: this result carries no set identity, or the set changed since; it cannot be checked.')
    if a.cmd == 'show':
        for x in d['arms']:
            for cid, known, said in [] if x.get('cached_baseline') else catches(x, a.sets):
                print(f'{cid}\n  known: {known}\n  said:  ' + '\n         '.join(said))
        return 0
    if not a.root:
        ap.error('record needs --root')
    record(d, a.sets, a.wrong)
    p = os.path.join(a.root, 'tools', 'review_models.json')
    with open(p, encoding='utf-8') as f:
        m = json.load(f)
    matched = 0
    for x in d['arms']:
        if not x.get('catches'):
            continue
        print(f'{x["job"]} {x["arm"]}: {x["catches"]["checked"]} catches checked, {len(x["catches"]["wrong"])} wrong, '
              f'recall {x["catches"]["recall"]:.2f}, {x.get("verdict", "reference")}')
        ev = m['jobs'][x['job']].get('eval') or {}
        same = all(ev.get(k) == x.get(k) for k in ('arm', 'model', 'effort', 'prompt_sha256', 'set_sha256'))
        if same and os.path.basename(ev.get('result', '')) == os.path.basename(a.result):
            ev['catches'] = {k: (len(v) if k == 'wrong' else v) for k, v in x['catches'].items()}
            ev['verdict'] = 'FAIL' if x.get('verdict') == 'FAIL' else 'PASS'
            matched += 1
            print(f'  updated the recorded pass for {x["job"]}: {ev["verdict"]}')
    if not matched:
        print('No recorded pass from this result in --root (is the branch pulled after the eval run?). Nothing written.')
        return 1
    with open(a.result, 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
