#!/usr/bin/env python3
"""
review_evals.py: runs the fixed reviewer eval set (founder, Dec 17, 2026) and decides whether a cheaper model, a
different reasoning effort or a changed reviewer prompt may replace the current setup of an outside-review job.

The set lives in the private research repository, evals/reviewers/<version>/ (built once from real past cases by its
tools/evals/build_reviewer_evals.py; README there). Runs in .github/workflows/review-evals.yml; by hand:

  OPENAI_API_KEY=... python3 tools/review_evals.py --sets <research>/evals/reviewers --job posts \\
      --candidate-root <checkout of the branch to test> [--models gpt-6-luna,gpt-6.1-terra] --out <research>/evals/reviewers/results
  python3 tools/review_evals.py --sets ... --job both --dry-run     cost estimate only, nothing sent

Arms: "baseline" = this checkout's routing (tools/review_models.json) and prompts, i.e. main; one candidate arm per
--models entry (or, without --models, the candidate checkout's own routing), each with the candidate checkout's prompts.
All arms go in one Batch API job (half price) on the same cases, so they share conditions.

Cost savers (founder, Dec 20, 2026: evals were $13.7 of the $105.7 billed Dec 10-20, about half of it repeat baselines):
  --job auto        tests only the jobs whose prompt files or routing differ between this checkout (main) and the
                    candidate checkout; a posts-brief edit no longer also runs the translation eval
  baseline reuse    when --out holds earlier results for the same job, model, effort, prompt hash and eval set, the
                    baseline arm is not sent again: its scores are the mean of those earlier baseline runs (the reference
                    is then steadier than one run, since one sol baseline scored recall 0.70 to 0.80 on the same cases).
                    Pass --fresh-baseline to send it anyway.

Evidence identity (founder, Dec 30, 2026, outside assurance audit): each job names its current set and that set's hash in
tools/review_models.json ("eval_set"). A run uses that set unless --set names another, stops when the files differ from the
hash, and records set, hash and scoring version (SCORING) with every result. Only results with the same identity stand in
for a baseline, may be resumed, or count as the job's recorded pass. A run on another set is for information: never recorded.
To adopt a new set, change "eval_set" on the branch (the stopped run prints the hash), then run the eval.
After a run, the agent checks each catch names the known fault: tools/review_catches.py.

Scores (fixed Dec 17, 2026, before any run):
  posts         recall = share of "block" cases (posts that were really rewritten or held after a critical finding) that
                the arm blocks (any critical finding); false blocks = share of "pass" cases it blocks
  translations  recall = mean over cases of the share of gold segments (fixed after a critical/major finding) that the
                arm flags critical or major (within 2 segments, as reviewers misnumber by a few); false alarms = critical
                or major flags on clean segments (never flagged, never changed) per clean segment
  both          unusable = requests with no parseable answer (or a post missing from the answer)
PASS (candidate vs baseline in the same run): recall >= baseline recall, false-block / false-alarm rate <= baseline's
plus 0.10 (posts) or 0.02 (translations), unusable <= baseline's. "The score holds or rises"; any drop in recall fails.
One run decides; a rerun of a failed candidate needs a new reason (a changed prompt or model), never luck.
"""
import argparse, datetime as dt, json, os, sys, time, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'translate'))
import review_models as RM   # noqa: E402
import review as TR          # noqa: E402  the translation review's OpenAI helpers (api, request_line)

MULTI = ('This request holds several posts that draw on the same published source. Review each post on its own, exactly '
         'as the brief says, as if it were the only post. Answer with JSON only: {"posts": [{"post": "<post id>", "verdict": ..., '
         '"findings": [...], "could_not_verify": [...]}, ...]}, one entry per post, each with the fields the brief asks for.')
TOL = 2
SLACK = {'posts': 0.10, 'translations': 0.02}
SCORING = RM.SCORING   # raise it there when a change to the requests or to score() can move a score (a test pins both)


def read_jsonl(p):
    with open(p, encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]


def prompt_files(job, root):
    """The prompt files of a job as the checkout at root lists them (its tools/review_models.py PROMPTS), so a branch
    that adds a file to a reviewer's prompt is evaluated, and hashed, with that file (Dec 19, 2026). Falls back to
    this checkout's list."""
    import ast
    try:
        tree = ast.parse(open(os.path.join(root, 'tools', 'review_models.py'), encoding='utf-8').read())
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == 'PROMPTS' for t in node.targets):
                return list(ast.literal_eval(node.value)[job])
    except (OSError, SyntaxError, ValueError, KeyError):
        pass
    return list(RM.PROMPTS[job])


def prompt_sha(job, root):
    import hashlib
    h = hashlib.sha256()
    for rel in prompt_files(job, root):
        p = os.path.join(root, rel)
        h.update(rel.encode() + b'\0' + (open(p, 'rb').read() if os.path.isfile(p) else b'') + b'\0')
    return h.hexdigest()


# section headers as review_posts.py and tools/translate/review.py send them
HEADERS = {'distribution/VOICE.md': 'HOUSE VOICE GUIDE (distribution/VOICE.md)',
           'distribution/WRITING-STANDARD.md': 'HOUSE WRITING STANDARD (distribution/WRITING-STANDARD.md)'}


def system_prompt(job, root):
    """The job's system prompt from the checkout at root: its brief, then each further prompt file it lists, then (for
    translations) the glossary, which is left out of the hash on purpose (tools/review_models.py)."""
    files = prompt_files(job, root)
    s = open(os.path.join(root, files[0]), encoding='utf-8').read()
    for rel in files[1:]:
        p = os.path.join(root, rel)
        if os.path.isfile(p):
            s += f'\n\n===== {HEADERS.get(rel, rel)} =====\n' + open(p, encoding='utf-8').read()
    if job == 'translations':
        s += '\n\n===== GLOSSARY =====\n' + open(os.path.join(root, 'translations/GLOSSARY.md'), encoding='utf-8').read()
    return s


def requests_for(job, setdir):
    """[(request key, user message, [case ids])]"""
    if job == 'posts':
        cases = read_jsonl(os.path.join(setdir, 'posts', 'cases.jsonl'))
        by = {}
        for c in cases:
            by.setdefault(c['source'], []).append(c)
        out = []
        for src, cs in sorted(by.items()):
            text = open(os.path.join(setdir, 'posts', 'sources', src + '.txt'), encoding='utf-8').read()
            for i in range(0, len(cs), 4):   # production shares one call among the posts on one source
                g = cs[i:i + 4]
                user = (MULTI + '\n\n' + '\n\n'.join(f'===== POST {c["post"]} =====\n{c["post_text"]}' for c in g) + '\n\n' + text)
                out.append((f'posts-{src}-{i}', user, [c['id'] for c in g]))
        return cases, out
    cases = read_jsonl(os.path.join(setdir, 'translations', 'cases.jsonl'))
    return cases, [(c['id'], c['user'], [c['id']]) for c in cases]


def est_tokens(s):
    return int(len(s.encode()) / 3.2)


def changed_jobs(cand_root):
    """Jobs whose prompt files or routing (model, effort) or current eval set differ between this checkout and cand_root."""
    out = []
    try:
        cr = json.load(open(os.path.join(cand_root, 'tools', 'review_models.json'), encoding='utf-8'))['jobs']
    except (OSError, ValueError, KeyError):
        return ['posts', 'translations']
    for job in ('posts', 'translations'):
        base = RM.route(job)
        c = cr.get(job) or {}
        if (prompt_sha(job, ROOT) != prompt_sha(job, cand_root) or c.get('model') != base['model']
                or (c.get('effort') or 'high') != (base.get('effort') or 'high')
                or registered_set(job, cand_root) != registered_set(job, ROOT)):
            out.append(job)
    return out


def set_sha(job, setdir):
    """Hash of everything a job reads from an eval set: its cases and, for posts, every source text."""
    import glob, hashlib
    h = hashlib.sha256()
    files = [os.path.join(setdir, job, 'cases.jsonl')]
    if job == 'posts':
        files += sorted(glob.glob(os.path.join(setdir, 'posts', 'sources', '*.txt')))
    for p in files:
        with open(p, 'rb') as f:   # a missing file stops the run
            h.update(os.path.relpath(p, setdir).replace(os.sep, '/').encode() + b'\0' + hashlib.sha256(f.read()).digest())
    return h.hexdigest()


def registered_set(job, root):
    """The job's current eval set, {'name', 'sha256'}, as the checkout at root registers it; else as this one does."""
    for r in (root, ROOT):
        try:
            with open(os.path.join(r, 'tools', 'review_models.json'), encoding='utf-8') as f:
                s = json.load(f)['jobs'][job].get('eval_set')
        except (OSError, ValueError, KeyError):
            s = None
        if s:
            return s
    raise SystemExit(f'{job}: no eval_set in tools/review_models.json. Nothing sent.')


def identity(r):
    """What makes two scores comparable: the set, its contents and how it was scored."""
    return (r.get('set'), r.get('set_sha256'), r.get('scoring'))


def cached_baseline(out_dir, job, arm):
    """Mean score of earlier baseline runs with the same job, model, effort, prompt hash and identity
    (set, set hash, scoring), or None. Results from before Dec 31, 2026 carry no identity and never stand in."""
    import glob
    if not out_dir or not os.path.isdir(out_dir):
        return None
    runs = []
    for f in sorted(glob.glob(os.path.join(out_dir, '2*.json'))):
        try:
            d = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError):
            continue
        for r in d.get('arms') or []:
            if (r.get('arm') == 'baseline' and r.get('job') == job and r.get('model') == arm['model']
                    and r.get('effort') == arm['effort'] and r.get('prompt_sha256') == arm['prompt_sha256']
                    and r.get('set_sha256') and identity(r) == identity(arm)
                    and 'recall' in r and not r.get('cached_baseline') and not r.get('unusable')):   # only clean runs stand in
                runs.append(r)
    if not runs:
        return None
    n = len(runs)
    return {'recall': sum(r['recall'] for r in runs) / n, 'false_rate': sum(r['false_rate'] for r in runs) / n,
            'unusable': round(sum(r.get('unusable', 0) for r in runs) / n), 'runs': n}


def plan(args):
    roots = {'baseline': ROOT}
    arms = []
    cand_root = os.path.abspath(args.candidate_root or ROOT)
    if args.job == 'auto' and (args.models or args.effort or cand_root == os.path.abspath(ROOT)):
        jobs = ['posts', 'translations']   # a model or effort test, or a reference run of main: nothing to diff, test both
        print('Reference or model/effort run: both jobs.')
    elif args.job == 'auto':
        jobs = changed_jobs(cand_root)
        print('Jobs changed since main: ' + (', '.join(jobs) or 'none'))
    else:
        jobs = ['posts', 'translations'] if args.job == 'both' else [args.job]
    for job in jobs:
        reg = registered_set(job, cand_root)
        name = args.set or reg['name']
        setdir = os.path.join(args.sets, name)
        sha = set_sha(job, setdir)
        if name == reg['name'] and sha != reg['sha256']:
            raise SystemExit(f'{job}: eval set {name} does not match the hash in tools/review_models.json. Nothing sent. If the '
                             f'set was edited, undo that; for a new set, put "eval_set": {{"name": "{name}", "sha256": "{sha}"}} '
                             'on the branch.')
        ident = {'set': name, 'set_sha256': sha, 'scoring': SCORING}
        print(f'  {job}: eval set {name}' + ('' if name == reg['name'] else f' (not the current set, {reg["name"]}: for information, never recorded)'))
        base = RM.route(job)
        arm = {'job': job, 'arm': 'baseline', 'model': base['model'], 'effort': base.get('effort') or 'high', 'root': ROOT,
               'prompt_sha256': prompt_sha(job, ROOT), **ident}
        cb = None if getattr(args, 'fresh_baseline', False) else cached_baseline(args.out, job, arm)
        if cb:
            arm['cached'] = cb
            print(f'  {job} baseline: reusing the mean of {cb["runs"]} earlier run(s) (recall {cb["recall"]:.2f}, '
                  f'false {cb["false_rate"]:.3f}); not sent again')
        arms.append(arm)
        roots['candidate'] = cand_root
        cr = json.load(open(os.path.join(cand_root, 'tools', 'review_models.json'), encoding='utf-8'))['jobs'][job]
        models = [m for m in (args.models or '').split(',') if m] or [cr['model']]
        for m in models:
            effort = args.effort or cr.get('effort') or 'high'
            arms.append({'job': job, 'arm': f'candidate:{m}:{effort}', 'model': m, 'effort': effort, 'root': cand_root,
                         'prompt_sha256': prompt_sha(job, cand_root), **ident})
    return arms


def build(args, arms):
    lines, items, est = {}, [], 0.0   # lines per model: the Batch API takes one model per batch
    for a in arms:
        if a.get('cached'):
            continue   # the baseline stands in from earlier runs
        system = system_prompt(a['job'], a['root'])
        _, reqs = requests_for(a['job'], os.path.join(args.sets, a['set']))
        pin, pout = RM.price(a['model'])
        for key, user, ids in reqs:
            cid = f'r{len(items)}'   # plain ids; the item keeps arm, job and cases
            lines.setdefault(a['model'], []).append(TR.request_line(cid, system, user, effort=a['effort'], model=a['model']))
            items.append({'id': cid, 'job': a['job'], 'arm': a['arm'], 'cases': ids})
            out_tok = 1500 * len(ids) if a['job'] == 'posts' else 4000
            est += (est_tokens(system) + est_tokens(user)) / 1e6 * pin + out_tok / 1e6 * pout
    return lines, items, est


def submit(key, lines):
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="evals.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    up = TR.api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    res = TR.api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                      'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    return res['id']


def wait(key, batches, minutes):
    """Polls every batch until all are done; returns {batch id: batch} or None on timeout."""
    end, done = time.time() + minutes * 60, {}
    while True:
        for bid in batches:
            if bid in done:
                continue
            b = TR.api(key, 'GET', f'/batches/{bid}')
            print(f'{time.strftime("%H:%M:%S")} batch {bid}: {b["status"]} {b.get("request_counts")}', flush=True)
            if b['status'] not in ('validating', 'in_progress', 'finalizing'):
                done[bid] = b
                if b.get('errors'):
                    print(f'Batch {bid} errors: {json.dumps(b["errors"])[:800]}')
        if len(done) == len(batches):
            return done
        if time.time() > end:
            return None
        time.sleep(60)


def parse(msg):
    try:
        return json.loads(msg)
    except (ValueError, TypeError):
        return None


def flagged_segments(out):
    """{segment: [problem, ...]} of the critical and major findings."""
    s = {}
    for f in (out or {}).get('findings') or []:
        if str(f.get('severity', '')).lower() in ('critical', 'major'):
            try:
                s.setdefault(int(f.get('segment')), []).append(str(f.get('problem', ''))[:300])
            except (TypeError, ValueError):
                pass
    return s


def score(arms, items, results, sets):
    cases = {}
    for job, name in {(a['job'], a['set']) for a in arms}:
        cases.update({c['id']: c for c in requests_for(job, os.path.join(sets, name))[0]})
    per = {a['arm'] + '|' + a['job']: {'job': a['job'], 'arm': a['arm'], 'model': a['model'], 'effort': a['effort'],
                                      'prompt_sha256': a['prompt_sha256'], 'set': a['set'], 'set_sha256': a['set_sha256'],
                                      'scoring': a['scoring'], 'cases': {}, 'unusable': 0, 'cost_usd': 0.0}
           for a in arms}
    for a in arms:
        if a.get('cached'):
            c = a['cached']
            per[a['arm'] + '|' + a['job']].update({'recall': c['recall'], 'false_rate': c['false_rate'], 'unusable': c['unusable'],
                                                   'cached_baseline': c['runs']})
    for it in items:
        r = per[it['arm'] + '|' + it['job']]
        res = results.get(it['id'])
        body = (res or {}).get('response', {}).get('body') if (res or {}).get('response', {}).get('status_code') == 200 else None
        out = parse(body['choices'][0]['message']['content']) if body else None
        if not body and len(r.setdefault('errors', [])) < 3:   # e.g. a model that refuses an option: say why
            r['errors'].append(json.dumps((res or {}).get('error') or (res or {}).get('response', {}).get('body') or 'no result')[:300])
        if body:
            u = body.get('usage', {})
            pin, pout = RM.price(r['model'])
            r['cost_usd'] += u.get('prompt_tokens', 0) / 1e6 * pin + u.get('completion_tokens', 0) / 1e6 * pout
        if it['job'] == 'posts':
            per_post = {}
            if isinstance(out, dict):
                per_post = {str(x.get('post')): x for x in out.get('posts') or [] if isinstance(x, dict)}
                if not per_post and len(it['cases']) == 1 and 'findings' in out:
                    per_post = {cases[it['cases'][0]]['post']: out}
            for cid in it['cases']:
                x = per_post.get(cases[cid]['post'])
                if x is None:
                    r['unusable'] += 1
                    r['cases'][cid] = {'label': cases[cid]['label'], 'blocked': None}
                    continue
                crit = [f.get('problem', '')[:300] for f in x.get('findings') or [] if str(f.get('severity', '')).lower() == 'critical']
                r['cases'][cid] = {'label': cases[cid]['label'], 'blocked': bool(crit), 'critical': crit}
        else:
            cid = it['cases'][0]
            c = cases[cid]
            if not isinstance(out, dict):
                r['unusable'] += 1
                r['cases'][cid] = {'recall': 0.0, 'false_alarms': 0, 'clean': len(c['clean_segments']), 'unusable': True}
                continue
            fl = flagged_segments(out)
            hit = [g for g in c['gold_segments'] if any(abs(g - s) <= TOL for s in fl)]
            fa = [s for s in fl if s in set(c['clean_segments']) and not any(abs(g - s) <= TOL for g in c['gold_segments'])]
            r['cases'][cid] = {'recall': len(hit) / len(c['gold_segments']), 'gold': len(c['gold_segments']), 'caught': len(hit),
                               'false_alarms': len(fa), 'clean': len(c['clean_segments']), 'flagged': len(fl),
                               'catches': {str(g): [p for s in sorted(fl) if abs(g - s) <= TOL for p in fl[s]] for g in hit}}
    for r in per.values():
        if r.get('cached_baseline'):
            continue
        cs = r['cases'].values()
        if r['job'] == 'posts':
            blk = [c for c in cs if c['label'] == 'block']
            pas = [c for c in cs if c['label'] == 'pass']
            r['recall'] = sum(bool(c['blocked']) for c in blk) / max(1, len(blk))
            r['false_rate'] = sum(bool(c['blocked']) for c in pas) / max(1, len(pas))
        else:
            cs = list(cs)
            r['recall'] = sum(c['recall'] for c in cs) / max(1, len(cs))
            r['false_rate'] = sum(c['false_alarms'] for c in cs) / max(1, sum(c['clean'] for c in cs))
        r['cost_usd'] = round(r['cost_usd'], 4)
    n_cases = {job: sum(1 for c in cases.values() if (c['id'].startswith('post-') if job == 'posts' else c['id'].startswith('tr-')))
               for job in {r['job'] for r in per.values()}}
    for r in per.values():
        if r['arm'] == 'baseline':
            continue
        b = per['baseline|' + r['job']]
        if b['unusable'] > n_cases[r['job']] // 4:   # the reference itself did not run: nothing can pass
            r['verdict'], r['why'] = 'INVALID', [f'baseline returned {b["unusable"]} unusable answers of {n_cases[r["job"]]}']
            continue
        why = []
        if r['recall'] < b['recall']:
            why.append(f'recall {r["recall"]:.2f} < baseline {b["recall"]:.2f}')
        if r['false_rate'] > b['false_rate'] + SLACK[r['job']]:
            why.append(f'false rate {r["false_rate"]:.3f} > baseline {b["false_rate"]:.3f} + {SLACK[r["job"]]}')
        if r['unusable'] > b['unusable']:
            why.append(f'{r["unusable"]} unusable answers > baseline {b["unusable"]}')
        r['verdict'] = 'FAIL' if why else 'PASS'
        r['why'] = why
    return per


def report(per, meta):
    L = [f'# Reviewer eval {meta["date"]}: {meta["job"]}', '',
         f'Set {meta["set"]}; batch {meta["batch"]}; candidate prompts from `{meta["ref"]}`. Rule and scores: public repo '
         'tools/review_evals.py (fixed Dec 17, 2026). Outside AI review, not peer review.', '',
         '| Job | Arm | Model | Effort | Recall | False rate | Unusable | Cost (batch) | Verdict |', '|---|---|---|---|---|---|---|---|---|']
    for r in sorted(per.values(), key=lambda r: (r['job'], r['arm'] != 'baseline', r['arm'])):
        L.append(f'| {r["job"]} | {r["arm"].split(":")[0]} | {r["model"]} | {r["effort"]} | {r["recall"]:.2f} | {r["false_rate"]:.3f} | '
                 f'{r["unusable"]} | ${r["cost_usd"]:.3f} | {r.get("verdict", "reference")}'
                 + (f' (mean of {r["cached_baseline"]} earlier run(s), not re-sent)' if r.get('cached_baseline') else '') + ' |')
    for r in per.values():
        if r.get('errors'):
            L.append(f'\n{r["job"]} {r["model"]}: request errors, e.g. ' + ' | '.join(r['errors']))
        if r.get('why'):
            L.append(f'\n{r["job"]} {r["model"]} {r["effort"]}: ' + '; '.join(r['why']))
    return '\n'.join(L) + '\n'


def stamp(per, cand_root, result_rel, date):
    """Records the eval in the candidate checkout's tools/review_models.json. Per job: the cheapest passing candidate
    becomes the job's model (and effort), with its eval. Only a run on the job's current set and hash is recorded. If no candidate passes but the candidate checkout's routing and
    prompt are the same as the baseline's (a reference run), the baseline is recorded as the reference. Returns the jobs
    recorded."""
    f = os.path.join(cand_root, 'tools', 'review_models.json')
    data = json.load(open(f, encoding='utf-8'))
    changed = []
    for job in sorted({r['job'] for r in per.values()}):
        base = per['baseline|' + job]
        j = data['jobs'][job]
        reg = registered_set(job, cand_root)
        if (base.get('set'), base.get('set_sha256')) != (reg['name'], reg['sha256']):
            print(f'{job}: tested on {base.get("set")}, not the current eval set {reg["name"]}; not recorded')
            continue
        if any(r.get('verdict') == 'INVALID' for r in per.values() if r['job'] == job):
            continue
        ok = sorted((r for r in per.values() if r['job'] == job and r.get('verdict') == 'PASS'),
                    key=lambda r: (sum(RM.price(r['model'])), r['model']))
        if ok:
            r = ok[0]
        elif (j['model'], j.get('effort'), prompt_sha(job, cand_root)) == (base['model'], base['effort'], base['prompt_sha256']):
            r = base
        else:
            continue
        j['model'], j['effort'] = r['model'], r['effort']
        j['eval_set'] = reg
        j['eval'] = {'model': r['model'], 'effort': r['effort'], 'prompt_sha256': r['prompt_sha256'], 'verdict': 'PASS',
                     'date': date, 'result': result_rel, 'arm': r['arm'], 'set': r['set'], 'set_sha256': r['set_sha256'], 'scoring': r['scoring'], 'recall': round(r['recall'], 3), 'false_rate': round(r['false_rate'], 4),
                     'baseline': {'model': base['model'], 'effort': base['effort'], 'recall': round(base['recall'], 3),
                                  'false_rate': round(base['false_rate'], 4)}}
        changed.append(f'{job} -> {r["model"]}/{r["effort"]}' + (' (reference)' if r is base else ''))
    if changed:
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    return changed


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sets', required=True, help='evals/reviewers in a research checkout')
    ap.add_argument('--set', help='eval set version for every job, e.g. v5 (default: each job\'s current set in review_models.json)')
    ap.add_argument('--job', choices=['posts', 'translations', 'both', 'auto'], required=True)
    ap.add_argument('--candidate-root', help='checkout whose prompts (and routing, without --models) are tested; default this one')
    ap.add_argument('--ref', default='main', help='name of the candidate branch, for the record')
    ap.add_argument('--models', help='comma-separated candidate models (each its own arm)')
    ap.add_argument('--effort', help='reasoning effort for the candidate arms (default: the candidate routing\'s)')
    ap.add_argument('--out', help='results folder (evals/reviewers/results in the research checkout)')
    ap.add_argument('--stamp', action='store_true', help='record the result in the candidate checkout\'s review_models.json (see stamp())')
    ap.add_argument('--stamp-required', action='store_true', help='exit 1 unless every job tested was recorded')
    ap.add_argument('--max-usd', type=float, default=3.0, help='stop sending when the run would cost more than this (founder, Dec 27, 2026: evals about $2 a month; was 8)')
    ap.add_argument('--wait-min', type=float, default=320)
    ap.add_argument('--resume', help='a pending-*.json written by an earlier run that timed out')
    ap.add_argument('--fresh-baseline', action='store_true', help='send the baseline arm even when earlier runs can stand in')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    if a.resume:
        st = json.load(open(a.resume, encoding='utf-8'))
        arms, items, batches, est = st['arms'], st['items'], st['batches'], st['estimate_usd']
        a.job, a.ref = st['job'], st['ref']
        for x in arms:   # the answers can only be scored against exactly what was sent
            now = (x.get('set'), set_sha(x['job'], os.path.join(a.sets, x['set'])) if x.get('set') else None, SCORING)
            if not x.get('set_sha256') or identity(x) != now:
                print(f'{x["job"]}: the pending run was sent with set {x.get("set")} ({str(x.get("set_sha256"))[:12]}, scoring '
                      f'{x.get("scoring")}); now {now[0]} ({str(now[1])[:12]}, scoring {now[2]}). Not scored, nothing recorded.')
                return 1
    else:
        arms = plan(a)
        if not arms:
            print('Nothing to test: no prompt or routing change on the candidate. Nothing sent.')
            return 0
        lines, items, est = build(a, arms)
        if not lines:
            print('Nothing to send.')
            return 0
        print(f'{len(arms)} arm(s), {sum(map(len, lines.values()))} request(s) in {len(lines)} batch(es), estimated ${est:.2f} at batch prices')
        for x in arms:
            print(f'  {x["job"]} {x["arm"]}: prompt {x["prompt_sha256"][:12]}')
        if a.dry_run:
            return 0
        if est > a.max_usd:
            print(f'Estimate above --max-usd {a.max_usd}; nothing sent.')
            return 1
        if not key:
            print('No OPENAI_API_KEY; nothing sent.')
            return 1
        batches = [submit(key, ls) for ls in lines.values()]
        print(f'Submitted batches {", ".join(batches)}')
    date = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')
    stem = f'{date}-{a.job}-{batches[0][-8:]}'
    done = wait(key, batches, a.wait_min)
    if done is None:
        if a.out:
            os.makedirs(a.out, exist_ok=True)
            p = os.path.join(a.out, f'pending-{stem}.json')
            json.dump({'batches': batches, 'arms': arms, 'items': items, 'job': a.job, 'ref': a.ref, 'estimate_usd': est},
                      open(p, 'w', encoding='utf-8'), indent=1)
            print(f'Not finished in time; resume with --resume {p}')
        return 3
    results = {}
    for bid, b in done.items():
        n = 0
        for fid in (b.get('output_file_id'), b.get('error_file_id')):
            if not fid:
                continue
            for line in TR.api(key, 'GET', f'/files/{fid}/content', raw=True).decode().splitlines():
                if line.strip():
                    x = json.loads(line)
                    results[x['custom_id']] = x
                    n += 1
        print(f'Collected batch {bid}: {n} result(s).')   # read by the monthly API cost check
    batch = ','.join(batches)
    per = score(arms, items, results, a.sets)
    meta = {'date': date, 'job': a.job, 'set': ', '.join(sorted({f'{x["job"]} {x["set"]}' for x in arms})),
            'batch': batch, 'ref': a.ref}
    md = report(per, meta)
    print(md)
    for r in per.values():
        print(f'Eval arm {r["job"]} {r["model"]} {r["effort"]}: about ${r["cost_usd"]:.3f} billed')
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        json.dump({'meta': meta, 'arms': list(per.values())}, open(os.path.join(a.out, stem + '.json'), 'w', encoding='utf-8'),
                  indent=1, ensure_ascii=False)
        open(os.path.join(a.out, stem + '.md'), 'w', encoding='utf-8').write(md)
        line = (f'- {date} {a.job} ref `{a.ref}` set {meta["set"]} batch {batches[0][-8:]}: '
                + '; '.join(f'{r["job"]} {r["model"]}/{r["effort"]} recall {r["recall"]:.2f} false {r["false_rate"]:.3f} '
                            f'{r.get("verdict", "baseline")}' for r in per.values()) + '\n')
        log = os.path.join(a.out, 'LOG.md')
        if not os.path.isfile(log):
            open(log, 'w', encoding='utf-8').write('# Reviewer eval log\n\nOne line per run (public repo tools/review_evals.py).\n\n')
        open(log, 'a', encoding='utf-8').write(line)
        if a.resume:
            os.remove(a.resume)
    if any(r.get('verdict') == 'INVALID' for r in per.values()):
        print('INVALID run: the reference arm returned too few answers; nothing recorded. Fix the cause, then run again.')
        return 1
    print('Next: check that each catch names the known fault or another real one (tools/review_catches.py).')
    if a.stamp:
        changed = stamp(per, a.candidate_root or ROOT, f'evals/reviewers/results/{stem}.json', date)
        print('Recorded in tools/review_models.json: ' + (', '.join(changed) or 'nothing (no passing candidate)'))
        if a.stamp_required and len(changed) < len({r['job'] for r in per.values()}):
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
