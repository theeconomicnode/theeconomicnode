#!/usr/bin/env python3
"""
review.py: the outside AI review of each translation, through OpenAI's Batch API (half price; results usually within
hours, at most 24). Same reviewer model as tools/review/review.py.

Runs in CI (.github/workflows/translation-review.yml) on translation pull requests:

  python3 tools/translate/review.py submit     send every translation that passes the mechanical check and has no review
                                               of its exact current text (at most 2 rounds each) as one batch; the
                                               batch id is kept in translations/_batch.json on the branch
  python3 tools/translate/review.py collect    if that batch is finished, write translations/<page>/review-<lang>.json
                                               (machine-readable, tied to the translation's sha256) and review-<lang>.md,
                                               and remove _batch.json
  python3 tools/translate/review.py submit --dry-run    show what would be sent

Nothing is sent but the published English text and its translation. The key comes from the environment (GitHub secret
OPENAI_TRANSLATION_KEY: a separate OpenAI project key with a hard monthly budget, never the founder's main key).
Answering a finding: fix the translation (the next batch reviews the new text), or decline it by adding
"responses": {"F2": "rejected: <reason>"} to review-<lang>.json. Critical and major findings block publication until
one or the other is done.
"""
import argparse, datetime as dt, json, os, subprocess, sys, time, urllib.error, urllib.request, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T

MODEL = 'gpt-6.2-sol'
PRICE = (1.00, 5.00)    # batch USD per 1M tokens (input, output), as in tools/review/review.py; check openai.com/api/pricing
API = 'https://api.openai.com/v1'
STATE = os.path.join(T.TDIR, '_batch.json')
HERE = os.path.dirname(os.path.abspath(__file__))
BRIEF = os.path.join(HERE, 'brief-translation.md')
GLOSSARY = os.path.join(T.TDIR, 'GLOSSARY.md')
MAX_BYTES = 400_000
EFFORT = 'high'   # reasoning effort; see tools/review-calibration/2026-12-11-effort/
MAX_ROUNDS = 2        # founder rule, Dec 11, 2026 (was 3): at most 2 review rounds per translation of one English version,
                      # until a language's traffic justifies more (translations/README.md, 'When a language finds readers')

def bundle(path, doc, lang):
    t = T.load(T.tfile(path, lang)); segs = T.extract(doc); trs, _ = T.match(segs, t)
    rows = [f'[{i}] ({s["kind"]})\nEN: {s["en"]}\nTR: {tr}' for i, (s, tr) in enumerate(zip(segs, trs), 1)]
    return (f'Target language: {lang} ({T.LANGS[lang]["name"]})\nPage: {path}\n\n===== GLOSSARY =====\n'
            + open(GLOSSARY, encoding='utf-8').read() + '\n\n===== SEGMENTS =====\n\n' + '\n\n'.join(rows)), t

def api(key, method, path, body=None, headers=None, raw=False):
    req = urllib.request.Request(API + path, data=body, method=method, headers={'Authorization': 'Bearer ' + key, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=300) as r: data = r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f'OpenAI error {e.code}: {e.read().decode(errors="replace")[:400]}')
    return data if raw else json.loads(data)

def request_line(cid, system, user, effort=None):
    return json.dumps({'custom_id': cid, 'method': 'POST', 'url': '/v1/chat/completions',
                       'body': {'model': MODEL, 'reasoning_effort': effort or EFFORT, 'response_format': {'type': 'json_object'},
                                'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}},
                      ensure_ascii=False)

def source_sha(t): return T.sha(json.dumps([s['en'] for s in t['segments']], ensure_ascii=False))

def rounds_done(path, lang, t):
    r = T.load(T.rfile(path, lang)) or {}
    return r.get('round', 1) if r.get('source_sha256') == source_sha(t) else 0

def write_review(path, lang, t, res, brief_sha, size):
    rnd = rounds_done(path, lang, t) + 1
    msg = res['choices'][0]['message']['content']; u = res.get('usage', {})
    try: out = json.loads(msg)
    except ValueError: out = {'verdict': 'Reviewer did not return JSON; treated as blocking.', 'findings': [
        {'severity': 'critical', 'segment': 0, 'problem': 'unparseable review output', 'fix': 'rerun the review'}], 'raw': msg}
    findings = [{'id': f'F{i}', 'severity': str(f.get('severity', 'major')).lower(), 'segment': f.get('segment'),
                 'problem': f.get('problem', ''), 'fix': f.get('fix', '')} for i, f in enumerate(out.get('findings') or [], 1)]
    cost = u.get('prompt_tokens', 0) / 1e6 * PRICE[0] + u.get('completion_tokens', 0) / 1e6 * PRICE[1]
    rec = {'page': path, 'lang': lang, 'translation_sha256': T.tr_hash(t), 'source_sha256': source_sha(t), 'round': rnd, 'reviewer': 'openai', 'model': MODEL,
           'date': dt.date.today().isoformat(), 'brief_sha256': brief_sha, 'bytes_sent': size,
           'tokens_in': u.get('prompt_tokens'), 'tokens_out': u.get('completion_tokens'), 'cost_usd': round(cost, 4),
           'verdict': out.get('verdict', ''), 'findings': findings, 'could_not_verify': out.get('could_not_verify') or [],
           'responses': {}}
    f = T.rfile(path, lang)
    with open(f, 'w', encoding='utf-8') as fh: fh.write(json.dumps(rec, ensure_ascii=False, indent=1) + '\n')
    md = [f'# Translation review: {T.tr_path(path, lang)}', '',
          f'Outside AI review, not peer review. Round {rnd} of at most {MAX_ROUNDS}. Reviewer {MODEL} (OpenAI), {rec["date"]}; brief sha256 `{brief_sha}`; '
          f'translation sha256 `{rec["translation_sha256"]}`; {rec["tokens_in"]} tokens in, {rec["tokens_out"]} out; about ${cost:.2f}.', '',
          '## Verdict', '', rec['verdict'], '', '## Findings', '']
    md += [f'- **{x["id"]}** ({x["severity"]}, segment {x["segment"]}): {x["problem"]}  \n  Proposed fix: {x["fix"]}' for x in findings] or ['None.']
    md += ['', '## Could not verify', ''] + ([f'- {x}' for x in rec['could_not_verify']] or ['Nothing listed.'])
    with open(f[:-5] + '.md', 'w', encoding='utf-8') as fh: fh.write('\n'.join(md) + '\n')
    return rec

def pending(build_first=True):
    """Translations waiting for a review: [(path, doc, lang)]."""
    if build_first:
        r = subprocess.run([sys.executable, os.path.join(T.ROOT, 'build.py')], cwd=T.ROOT, capture_output=True, text=True)
        if r.returncode: sys.exit('build.py failed:\n' + r.stdout + r.stderr)
    todo = []
    for path in T.pages_with_translations():
        f = T.dist_file(os.path.join(T.ROOT, 'dist'), path)
        if not os.path.isfile(f): continue
        doc = open(f, encoding='utf-8').read()
        for lang in T.LANGS:
            st, _ = T.status(path, doc, lang)
            if st == 'unreviewed': todo.append((path, doc, lang))
            elif st in ('incomplete', 'failing'): print(f'Not sent for review (fix the mechanical check first): {T.tr_path(path, lang)}')
    return todo

def submit(a, key):
    if os.path.isfile(STATE):
        print(f'A review batch is already pending ({T.load(STATE)["batch"]}); collect it first.'); return
    system = open(BRIEF, encoding='utf-8').read()
    lines, items = [], []
    for path, doc, lang in pending():
        user, t = bundle(path, doc, lang); size = len(user.encode()) + len(system.encode())
        done = rounds_done(path, lang, t)
        if done >= MAX_ROUNDS and not a.extra_round:
            print(f'Not sent: {T.tr_path(path, lang)} has had {done} rounds (limit {MAX_ROUNDS}). Restore the last reviewed text and '
                  'decline the remaining findings that are wrong, with reasons, or leave it blocked: build.py keeps it offline and English stays live. '
                  '--extra-round is only for a critical fix the founder asks for.'); continue
        if size > MAX_BYTES: print(f'Not sent: {T.tr_path(path, lang)} is {size:,} bytes (limit {MAX_BYTES:,})'); continue
        cid = f'r{len(items)}'
        lines.append(request_line(cid, system, user))
        items.append({'id': cid, 'page': path, 'lang': lang, 'translation_sha256': T.tr_hash(t), 'bytes': size})
        print(f'{"Would send" if a.dry_run or not key else "Sending"}: {T.tr_path(path, lang)} (round {done + 1}, about {size // 4:,} tokens)')
    if not items: print('Nothing to review: every complete translation has a review of its current text.'); return
    if a.dry_run: return
    if not key: print('No key (secret OPENAI_TRANSLATION_KEY not set); nothing sent.'); return
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="translations.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    up = api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    batch = api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                     'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    state = {'batch': batch['id'], 'submitted': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), 'brief_sha256': T.sha(system), 'items': items}
    with open(STATE, 'w', encoding='utf-8') as fh: fh.write(json.dumps(state, ensure_ascii=False, indent=1) + '\n')
    print(f'Submitted {len(items)} review(s) as batch {batch["id"]}.')

def collect(a, key):
    st = T.load(STATE)
    if not st: print('No review batch pending.'); return
    if not key: print('No key; cannot collect.'); return
    b = api(key, 'GET', f'/batches/{st["batch"]}')
    if b['status'] in ('validating', 'in_progress', 'finalizing'):
        print(f'Batch {st["batch"]}: {b["status"]} (submitted {st["submitted"]}).'); return
    if b['status'] != 'completed' or not b.get('output_file_id'):
        os.remove(STATE); print(f'Batch {st["batch"]} ended as {b["status"]} without results; it will be resubmitted.'); return
    results = {}
    for line in api(key, 'GET', f'/files/{b["output_file_id"]}/content', raw=True).decode().splitlines():
        if line.strip():
            x = json.loads(line); results[x['custom_id']] = x
    for it in st['items']:
        t = T.load(T.tfile(it['page'], it['lang']))
        res = results.get(it['id'])
        if not res or (res.get('response') or {}).get('status_code') != 200:
            print(f'No result for {T.tr_path(it["page"], it["lang"])}; it will be resubmitted.'); continue
        if not t or T.tr_hash(t) != it['translation_sha256']:
            print(f'Translation changed since it was sent: {T.tr_path(it["page"], it["lang"])}; its new text will be reviewed next.'); continue
        rec = write_review(it['page'], it['lang'], t, res['response']['body'], st['brief_sha256'], it['bytes'])
        blocking = sum(1 for x in rec['findings'] if x['severity'] in T.BLOCK_SEVERITIES)
        print(f'Reviewed {T.tr_path(it["page"], it["lang"])} (round {rec["round"]}): {len(rec["findings"])} findings, '
              f'{blocking} critical or major, about ${rec["cost_usd"]:.3f}')
    os.remove(STATE)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['submit', 'collect'])
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--extra-round', action='store_true', help=f'allow one review beyond {MAX_ROUNDS} rounds (only for a critical fix)')
    a = ap.parse_args()
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    submit(a, key) if a.cmd == 'submit' else collect(a, key)

if __name__ == '__main__':
    main()
