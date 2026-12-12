#!/usr/bin/env python3
"""
Reasoning-effort test for the translation review (founder, Dec 11, 2026: "apply savings").

Sends study #1's current translations in all five languages to the translation reviewer twice, once at reasoning
effort "high" (today's setting) and once at "medium", with the same brief, in one Batch API job, then writes
results.json (tokens, cost, findings per arm) and RESULTS.md here. Run by the temporary workflow in the pull request
that added it; needs OPENAI_API_KEY (the capped translation key). Cost: about $1.50.

Pass rule, set before the run: medium passes if (1) it flags at least 90% of the segments that high flags as
critical, and (2) its output tokens are clearly lower. Run variation means neither arm finds exactly the same set.
"""
import json, os, subprocess, sys, time, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'translate'))
import translation as T, review as R

PAGE = '/research/does-anyone-price-in-bitcoin/'
ARMS = ('high', 'medium')

def main():
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    if not key: sys.exit('no key')
    subprocess.run([sys.executable, os.path.join(ROOT, 'build.py')], cwd=ROOT, check=True, capture_output=True)
    doc = open(T.dist_file(os.path.join(ROOT, 'dist'), PAGE), encoding='utf-8').read()
    system = R.system_prompt()   # brief + glossary (the glossary moved out of the user message on Dec 11, 2026)
    lines = []
    for lang in T.LANGS:
        user, _ = R.bundle(PAGE, doc, lang)
        for arm in ARMS: lines.append(R.request_line(f'{arm}:{lang}', system, user, effort=arm))
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="effort.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    up = R.api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    batch = R.api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                       'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    print('batch', batch['id'], flush=True)
    for _ in range(170):   # up to about 85 minutes
        time.sleep(30)
        st = R.api(key, 'GET', f'/batches/{batch["id"]}')
        print(st['status'], st.get('request_counts'), flush=True)
        if st['status'] not in ('validating', 'in_progress', 'finalizing'): break
    if st['status'] != 'completed': sys.exit(f'batch ended as {st["status"]}')
    res = {}
    for line in R.api(key, 'GET', f'/files/{st["output_file_id"]}/content', raw=True).decode().splitlines():
        if line.strip():
            x = json.loads(line); arm, lang = x['custom_id'].split(':')
            bd = x['response']['body']; u = bd.get('usage', {})
            try: out = json.loads(bd['choices'][0]['message']['content'])
            except ValueError: out = {'findings': [], 'verdict': 'unparseable'}
            res.setdefault(arm, {})[lang] = {
                'tokens_in': u.get('prompt_tokens'), 'tokens_out': u.get('completion_tokens'),
                'reasoning': (u.get('completion_tokens_details') or {}).get('reasoning_tokens'),
                'cost_usd': round(u.get('prompt_tokens', 0) / 1e6 * R.PRICE[0] + u.get('completion_tokens', 0) / 1e6 * R.PRICE[1], 4),
                'verdict': out.get('verdict', ''), 'findings': out.get('findings') or []}
    json.dump({'page': PAGE, 'model': R.MODEL, 'brief_sha256': T.sha(system), 'batch': batch['id'], 'results': res},
              open(os.path.join(HERE, 'results.json'), 'w'), ensure_ascii=False, indent=1)
    md = ['# Translation review: reasoning effort high vs medium', '', f'Study #1, five languages, {R.MODEL}, Batch API, same brief.', '',
          '| Lang | Arm | Tokens out (reasoning) | Cost | Critical | Major | Other |', '|---|---|---|---|---|---|---|']
    tot = {a: [0, 0.0] for a in ARMS}; crit = {a: set() for a in ARMS}
    for lang in T.LANGS:
        for arm in ARMS:
            r = res.get(arm, {}).get(lang)
            if not r: continue
            sev = [str(f.get('severity', '')).lower() for f in r['findings']]
            for f in r['findings']:
                if str(f.get('severity', '')).lower() == 'critical': crit[arm].add((lang, f.get('segment')))
            tot[arm][0] += r['tokens_out'] or 0; tot[arm][1] += r['cost_usd']
            md.append(f'| {lang} | {arm} | {r["tokens_out"]} ({r["reasoning"]}) | ${r["cost_usd"]:.3f} | {sev.count("critical")} | {sev.count("major")} | {len(sev) - sev.count("critical") - sev.count("major")} |')
    flagged_med = {(l, f.get('segment')) for l, r in res.get('medium', {}).items() for f in r['findings']}
    hit = len([c for c in crit['high'] if c in flagged_med])
    md += ['', f'Totals: high {tot["high"][0]} tokens out, ${tot["high"][1]:.2f}; medium {tot["medium"][0]} tokens out, ${tot["medium"][1]:.2f}.',
           f'Segments high flagged critical: {len(crit["high"])}; of those, flagged by medium at any severity: {hit}.']
    open(os.path.join(HERE, 'RESULTS.md'), 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))

if __name__ == '__main__':
    main()
