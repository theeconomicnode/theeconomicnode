#!/usr/bin/env python3
"""
Re-check calibration for translation review rounds 2 and 3 (founder, Dec 19, 2026: "do 2", to cut cost).

Rounds 2 and 3 only have to confirm that segments already flagged are fixed, so they may not need the strongest model
at high effort. This tests cheaper settings on that job, in the shape of the Dec 11 effort test.

Stage 1 (reference): study #1 in the five languages that are complete on main, whole page, gpt-6.2-sol at effort high
(today's setting). The segments it flags critical are the truth set.
Stage 2 (re-check): the same pages cut down to only the segments stage 1 flagged (critical or major), unfixed, so a
reviewer that misses one has failed to see a known error. Arms: ref2 (sol high again: run-to-run noise), sol-medium,
terra-high, terra-medium, luna-high. Same brief, writing standard and glossary. One Batch API job per stage.

Pass rule, set before the run: an arm passes if it flags at least 90% of the segments stage 1 called critical, at any
severity, AND costs less than ref2. The cheapest passing arm is adopted for rounds 2 and 3; if none passes nothing
changes. Run by a temporary workflow in the pull request that adds it (OPENAI_API_KEY = the capped translation key).
Cost: about $2.
"""
import json, os, re, subprocess, sys, time, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'translate')); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import translation as T, review as R, review_models as RM

PAGE = '/research/does-anyone-price-in-bitcoin/'
LANGS = ('es', 'pt-BR', 'zh-Hans', 'ja', 'ko')
ARMS = {'ref2': ('gpt-6.2-sol', 'high'), 'sol-medium': ('gpt-6.2-sol', 'medium'), 'terra-high': ('gpt-6.1-terra', 'high'),
        'terra-medium': ('gpt-6.1-terra', 'medium'), 'luna-high': ('gpt-6-luna', 'high')}

def run_batch(key, lines, name):
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{name}.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    up = R.api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    batch = R.api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                       'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    print(name, 'batch', batch['id'], flush=True)
    for _ in range(330):   # up to about 165 minutes
        time.sleep(30)
        st = R.api(key, 'GET', f'/batches/{batch["id"]}')
        print(name, st['status'], st.get('request_counts'), flush=True)
        if st['status'] not in ('validating', 'in_progress', 'finalizing'): break
    if st['status'] != 'completed': sys.exit(f'{name} batch ended as {st["status"]}: {json.dumps(st.get("errors"))[:600]}')
    res = {}
    for line in R.api(key, 'GET', f'/files/{st["output_file_id"]}/content', raw=True).decode().splitlines():
        if line.strip():
            x = json.loads(line); bd = x['response']['body']; u = bd.get('usage', {})
            try: out = json.loads(bd['choices'][0]['message']['content'])
            except ValueError: out = {'findings': [], 'verdict': 'unparseable'}
            res[x['custom_id']] = {'tokens_in': u.get('prompt_tokens'), 'tokens_out': u.get('completion_tokens'),
                                   'findings': [{'severity': str(f.get('severity', '')).lower(), 'segment': f.get('segment')} for f in out.get('findings') or []]}
    return res

def cost(model, r):
    pi, po = RM.price(model); return r['tokens_in'] / 1e6 * pi + r['tokens_out'] / 1e6 * po

def subset_user(user, keep):
    """The user message of R.bundle cut to the numbered segments in keep (numbers stay the full-page numbers)."""
    head, rows = user.split('===== SEGMENTS =====\n\n', 1)
    kept = [r for r in re.split(r'\n\n(?=\[\d+\] \()', rows) if int(re.match(r'\[(\d+)\]', r).group(1)) in keep]
    return head + '===== SEGMENTS =====\n\n' + '\n\n'.join(kept)

def main():
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    if not key: sys.exit('no key')
    subprocess.run([sys.executable, os.path.join(ROOT, 'build.py')], cwd=ROOT, check=True, capture_output=True)
    doc = open(T.dist_file(os.path.join(ROOT, 'dist'), PAGE), encoding='utf-8').read()
    system = R.system_prompt()
    users = {lang: R.bundle(PAGE, doc, lang)[0] for lang in LANGS}
    s1 = run_batch(key, [R.request_line(f'ref:{l}', system, users[l]) for l in LANGS], 'stage1')
    truth, flagged = {}, {}
    for l in LANGS:
        have = {int(m) for m in re.findall(r'^\[(\d+)\] \(', users[l], re.M)} - {int(m) for m in re.findall(r'^\[(\d+)\] \([^\n]*\)\nEN:[^\n]*\nTR: None$', users[l], re.M)}
        f = [x for x in s1[f'ref:{l}']['findings'] if x['segment'] in have]   # segments with no translation on main are not a test of the reviewer
        truth[l] = sorted({x['segment'] for x in f if x['severity'] == 'critical' and isinstance(x['segment'], int)})
        flagged[l] = sorted({x['segment'] for x in f if x['severity'] in ('critical', 'major') and isinstance(x['segment'], int)})
    print('truth', truth, 'flagged', flagged, flush=True)
    by_model = {}   # a Batch API job takes one model only
    for l in LANGS:
        if not flagged[l]: continue
        u = subset_user(users[l], set(flagged[l]))
        for arm, (model, eff) in ARMS.items(): by_model.setdefault(model, []).append(R.request_line(f'{arm}:{l}', system, u, effort=eff, model=model))
    s2 = {}
    for model, lines in by_model.items(): s2.update(run_batch(key, lines, 'stage2-' + model))
    arms = {}
    for arm, (model, eff) in ARMS.items():
        rows = {l: s2[f'{arm}:{l}'] for l in LANGS if f'{arm}:{l}' in s2}
        hit = sum(1 for l, r in rows.items() for s in truth[l] if s in {x['segment'] for x in r['findings']})
        crit = sum(1 for l, r in rows.items() for s in truth[l] if s in {x['segment'] for x in r['findings'] if x['severity'] == 'critical'})
        arms[arm] = {'model': model, 'effort': eff, 'cost': sum(cost(model, r) for r in rows.values()), 'hit_any': hit, 'hit_critical_sev': crit,
                     'tokens_out': sum(r['tokens_out'] for r in rows.values()), 'langs': len(rows)}
    total = sum(len(v) for v in truth.values())
    ref_cost = sum(cost('gpt-6.2-sol', s1[f'ref:{l}']) for l in LANGS)
    json.dump({'truth': truth, 'flagged': flagged, 'stage1': s1, 'stage2': s2, 'arms': arms, 'critical_total': total, 'stage1_cost': ref_cost},
              open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
    md = ['# Translation review rounds 2 and 3: cheaper re-check', '',
          'Study #1, five languages, Batch API, same brief. Stage 1 = whole page at gpt-6.2-sol high; stage 2 = only the segments stage 1 flagged (critical or major).', '',
          f'Stage 1 flagged {total} segments critical (cost ${ref_cost:.2f}); stage 2 input holds {sum(len(v) for v in flagged.values())} segments.', '',
          '| Arm | Model, effort | Cost | Tokens out | Critical segments flagged (any severity) | as critical | Verdict |', '|---|---|---|---|---|---|---|']
    base = arms['ref2']['cost']; best = None
    for arm, a in arms.items():
        share = a['hit_any'] / total if total else 0
        ok = arm != 'ref2' and share >= 0.9 and a['cost'] < base
        if ok and (best is None or a['cost'] < arms[best]['cost']): best = arm
        md.append(f'| {arm} | {a["model"]} {a["effort"]} | ${a["cost"]:.3f} | {a["tokens_out"]} | {a["hit_any"]}/{total} ({share:.0%}) | {a["hit_critical_sev"]} | '
                  f'{"reference (noise bar)" if arm == "ref2" else ("PASS" if ok else "FAIL")} |')
    md += ['', '## Outcome', '', (f'**{best}** passes (at least 90% of critical segments, lower cost than ref2).' if best else
           'No cheaper arm passes the 90% rule: rounds 2 and 3 stay on gpt-6.2-sol at high effort. Nothing changes.')]
    open(os.path.join(HERE, 'RESULTS.md'), 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))

if __name__ == '__main__':
    main()
