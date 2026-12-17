#!/usr/bin/env python3
"""
Shared-English cache test for the translation review (founder, Dec 17, 2026: "run it anyway").

Today each language's review request carries the English and the translation side by side, segment by segment, after
the cached brief and glossary. The idea under test puts the page's English segments in the cached prefix (brief,
glossary, English), so the other languages of the same page read the English from OpenAI's prompt cache, and sends only
the numbered translations in the user message. Same model, reasoning effort, brief and glossary.

Three arms in one Batch API job, study #1, the five languages whose complete translations are on main:
  current   today's layout
  current2  today's layout again (run-to-run noise: no two runs flag exactly the same segments)
  shared    English in the cached prefix
Pass rule, set before the run: shared passes if (1) of the segments `current` flags critical, it flags at least
min(90%, the share current2 flags) at any severity, and (2) its cost is lower than current's. Cost: about $1.50.
Run by a temporary workflow in the pull request that adds it; needs OPENAI_API_KEY (the capped translation key).
"""
import json, os, subprocess, sys, time, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'translate'))
import translation as T, review as R

PAGE = '/research/does-anyone-price-in-bitcoin/'
LANGS = ('es', 'pt-BR', 'zh-Hans', 'ja', 'ko')
ARMS = ('current', 'current2', 'shared')
NOTE = ('The English segments of this page are listed above, numbered. The translation follows below with the same '
        'numbers; review each translated segment against the English segment with the same number, exactly as the brief says.')


def shared_request(cid, system, english, user):
    body = {'model': R.MODEL, 'reasoning_effort': R.EFFORT, 'response_format': {'type': 'json_object'},
            'prompt_cache_options': {'mode': 'explicit'},
            'messages': [{'role': 'system', 'content': [
                {'type': 'text', 'text': system},
                {'type': 'text', 'text': english, 'prompt_cache_breakpoint': {'mode': 'explicit'}}]},
                {'role': 'user', 'content': user}]}
    return json.dumps({'custom_id': cid, 'method': 'POST', 'url': '/v1/chat/completions', 'body': body}, ensure_ascii=False)


def split_bundle(doc, lang):
    t = T.load(T.tfile(PAGE, lang)); segs = T.extract(doc); trs, _ = T.match(segs, t)
    if None in trs: sys.exit(f'{lang} translation is incomplete on this branch')
    english = (f'Page: {PAGE}\n\n===== ENGLISH SEGMENTS =====\n\n'
               + '\n\n'.join(f'[{i}] ({s["kind"]})\nEN: {s["en"]}' for i, s in enumerate(segs, 1)))
    user = (f'{NOTE}\n\nTarget language: {lang} ({T.LANGS[lang]["name"]})\nPage: {PAGE}\n\n===== TRANSLATED SEGMENTS =====\n\n'
            + '\n\n'.join(f'[{i}]\nTR: {tr}' for i, tr in enumerate(trs, 1)))
    return english, user


def main():
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    if not key: sys.exit('no key')
    subprocess.run([sys.executable, os.path.join(ROOT, 'build.py')], cwd=ROOT, check=True, capture_output=True)
    doc = T.source_doc(os.path.join(ROOT, 'dist'), PAGE)
    system = R.system_prompt()
    lines = []
    for lang in LANGS:
        user, _ = R.bundle(PAGE, doc, lang)
        lines.append(R.request_line(f'current:{lang}', system, user))
        lines.append(R.request_line(f'current2:{lang}', system, user))
        english, short = split_bundle(doc, lang)
        lines.append(shared_request(f'shared:{lang}', system, english, short))
    saved = os.path.join(HERE, 'batch_id.txt')   # a batch already paid for: fetch it, never send again
    if os.path.isfile(saved):
        batch = {'id': open(saved).read().strip()}
        lines = []
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="cache.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    if lines:
      up = R.api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
      batch = R.api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                         'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    print('batch', batch['id'], flush=True)
    for _ in range(20):    # ten more minutes, then cancel
        time.sleep(30)
        st = R.api(key, 'GET', f'/batches/{batch["id"]}')
        print(st['status'], st.get('request_counts'), flush=True)
        if st['status'] not in ('validating', 'in_progress', 'finalizing'): break
    if st['status'] in ('validating', 'in_progress', 'finalizing'):
        # Dec 17: 13 of 15 done after three hours; cancel to get the finished ones (already paid) and compare the
        # languages where all three arms returned
        R.api(key, 'POST', f'/batches/{batch["id"]}/cancel', b'', {'Content-Type': 'application/json'})
        for _ in range(60):
            time.sleep(30)
            st = R.api(key, 'GET', f'/batches/{batch["id"]}')
            print(st['status'], st.get('request_counts'), flush=True)
            if st['status'] not in ('cancelling', 'in_progress', 'finalizing'): break
    if st['status'] not in ('completed', 'cancelled') or not st.get('output_file_id'): sys.exit(f'batch ended as {st["status"]}')
    res = {}
    for line in R.api(key, 'GET', f'/files/{st["output_file_id"]}/content', raw=True).decode().splitlines():
        if not line.strip(): continue
        x = json.loads(line); arm, lang = x['custom_id'].split(':')
        if (x.get('response') or {}).get('status_code') != 200:
            res.setdefault(arm, {})[lang] = {'error': x.get('error') or x.get('response')}; continue
        bd = x['response']['body']; u = bd.get('usage', {})
        try: out = json.loads(bd['choices'][0]['message']['content'])
        except ValueError: out = {'findings': [], 'verdict': 'unparseable'}
        cached = (u.get('prompt_tokens_details') or {}).get('cached_tokens') or 0
        res.setdefault(arm, {})[lang] = {
            'tokens_in': u.get('prompt_tokens'), 'cached_in': cached, 'tokens_out': u.get('completion_tokens'),
            'reasoning': (u.get('completion_tokens_details') or {}).get('reasoning_tokens'),
            # cost as review.py records it (input at the plain batch rate), and with cached input at a tenth
            'cost_usd': round(u.get('prompt_tokens', 0) / 1e6 * R.PRICE[0] + u.get('completion_tokens', 0) / 1e6 * R.PRICE[1], 4),
            'cost_cached_usd': round(((u.get('prompt_tokens', 0) - cached) + cached * 0.1) / 1e6 * R.PRICE[0]
                                     + u.get('completion_tokens', 0) / 1e6 * R.PRICE[1], 4),
            'usage': u, 'verdict': out.get('verdict', ''), 'findings': out.get('findings') or []}
    json.dump({'page': PAGE, 'model': R.MODEL, 'effort': R.EFFORT, 'batch': batch['id'], 'results': res},
              open(os.path.join(HERE, 'results.json'), 'w'), ensure_ascii=False, indent=1)
    sev = lambda f: str(f.get('severity', '')).lower()
    md = ['# Translation review: English in the cached prefix (shared) vs today\'s layout', '',
          f'Study #1, {len(LANGS)} languages, {R.MODEL}, effort {R.EFFORT}, Batch API, same brief and glossary.', '',
          '| Lang | Arm | Tokens in (cached) | Tokens out | Cost (cached input at 10%) | Critical | Major |', '|---|---|---|---|---|---|---|']
    full = [l for l in LANGS if all(l in res.get(a, {}) and 'error' not in res[a][l] for a in ARMS)]
    md.insert(3, f'Compared: {", ".join(full)} (languages where all three arms returned).')
    tot = {a: [0.0, 0, 0] for a in ARMS}
    flagged = {a: set() for a in ARMS}; crit = set()
    for lang in full:
        for arm in ARMS:
            r = res.get(arm, {}).get(lang)
            if not r or 'error' in r:
                md.append(f'| {lang} | {arm} | error | | | | |'); continue
            for f in r['findings']:
                flagged[arm].add((lang, str(f.get('segment'))))
                if arm == 'current' and sev(f) == 'critical': crit.add((lang, str(f.get('segment'))))
            s = [sev(f) for f in r['findings']]
            tot[arm][0] += r['cost_cached_usd']; tot[arm][1] += r['tokens_in'] or 0; tot[arm][2] += r['cached_in']
            md.append(f'| {lang} | {arm} | {r["tokens_in"]} ({r["cached_in"]}) | {r["tokens_out"]} | ${r["cost_cached_usd"]:.3f} | '
                      f'{s.count("critical")} | {s.count("major")} |')
    hit = {a: len([c for c in crit if c in flagged[a]]) for a in ('current2', 'shared')}
    n = len(crit) or 1
    bar = min(0.9, hit['current2'] / n)
    ok = hit['shared'] / n >= bar and tot['shared'][0] < tot['current'][0]
    md += ['', 'Totals (cost with cached input at a tenth of the input price):']
    md += [f'- {a}: ${tot[a][0]:.3f}; {tot[a][1]} tokens in, {tot[a][2]} read from cache' for a in ARMS]
    md += ['', f'Segments `current` flagged critical: {len(crit)}. Flagged at any severity by current2 (noise baseline): '
           f'{hit["current2"]} ({hit["current2"] / n:.0%}); by shared: {hit["shared"]} ({hit["shared"] / n:.0%}).',
           f'Bar: min(90%, current2) = {bar:.0%}. Result: **{"PASS" if ok else "FAIL"}**.']
    open(os.path.join(HERE, 'RESULTS.md'), 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))

if __name__ == '__main__':
    main()
