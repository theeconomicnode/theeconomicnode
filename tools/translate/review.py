#!/usr/bin/env python3
"""
review.py: the outside AI review of each translation (OpenAI, the same reviewer model as tools/review/review.py).

Runs in CI (.github/workflows/translation-review.yml) on every pull request that changes a translation. For each
translation that passes the mechanical check and has no review of its exact current text, it sends the brief, the
glossary and the numbered EN/TR segment pairs, and writes translations/<page>/review-<lang>.json (machine-readable,
tied to the translation's sha256) and review-<lang>.md (readable). Nothing is sent but the published English text and
its translation.

  OPENAI_API_KEY=... python3 tools/translate/review.py [--max 6]
  python3 tools/translate/review.py --dry-run          show what would be reviewed and the estimated size

The key comes from the environment (GitHub secret OPENAI_TRANSLATION_KEY: a separate OpenAI project key with a hard
monthly budget, never the founder's main key). Without a key it does nothing and says so.
Answering a finding: fix the translation (the next run reviews the new text), or, for a finding you decline, add
"responses": {"F2": "rejected: <reason>"} to review-<lang>.json. Critical and major findings block publication until
one or the other is done.
"""
import argparse, datetime as dt, json, os, subprocess, sys, urllib.error, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T

MODEL = 'gpt-6.2-sol'
PRICE = (2.00, 10.00)   # USD per 1M tokens, standard (non-batch) rate, assumed at twice the batch rate in tools/review/review.py; check openai.com/api/pricing
HERE = os.path.dirname(os.path.abspath(__file__))
BRIEF = os.path.join(HERE, 'brief-translation.md')
GLOSSARY = os.path.join(T.TDIR, 'GLOSSARY.md')
MAX_BYTES = 400_000
MAX_ROUNDS = 3        # founder rule, Dec 10, 2026: at most 3 review rounds per translation of one English version

def bundle(path, doc, lang):
    t = T.load(T.tfile(path, lang)); segs = T.extract(doc); trs, _ = T.match(segs, t)
    rows = [f'[{i}] ({s["kind"]})\nEN: {s["en"]}\nTR: {tr}' for i, (s, tr) in enumerate(zip(segs, trs), 1)]
    return (f'Target language: {lang} ({T.LANGS[lang]["name"]})\nPage: {path}\n\n===== GLOSSARY =====\n'
            + open(GLOSSARY, encoding='utf-8').read() + '\n\n===== SEGMENTS =====\n\n' + '\n\n'.join(rows)), t

def call(key, system, user):
    body = json.dumps({'model': MODEL, 'reasoning_effort': 'high', 'response_format': {'type': 'json_object'},
                       'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}).encode()
    req = urllib.request.Request('https://api.openai.com/v1/chat/completions', data=body, method='POST',
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=600) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f'OpenAI error {e.code}: {e.read().decode(errors="replace")[:400]}')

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
    open(f[:-5] + '.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    return rec

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--max', type=int, default=6, help='most reviews in one run (cost guard)')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--extra-round', action='store_true', help=f'allow one review beyond {MAX_ROUNDS} rounds (only for a critical fix)')
    a = ap.parse_args()
    r = subprocess.run([sys.executable, os.path.join(T.ROOT, 'build.py')], cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode: sys.exit('build.py failed:\n' + r.stdout + r.stderr)
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    system = open(BRIEF, encoding='utf-8').read(); brief_sha = T.sha(system)
    todo = []
    for path in T.pages_with_translations():
        f = T.dist_file(os.path.join(T.ROOT, 'dist'), path)
        if not os.path.isfile(f): continue
        doc = open(f, encoding='utf-8').read()
        for lang in T.LANGS:
            st, _ = T.status(path, doc, lang)
            if st == 'unreviewed': todo.append((path, doc, lang))
            elif st in ('incomplete', 'failing'): print(f'Not sent for review (fix the mechanical check first): {T.tr_path(path, lang)}')
    if not todo: print('Nothing to review: every complete translation has a review of its current text.'); return
    for path, doc, lang in todo[:a.max]:
        user, t = bundle(path, doc, lang); size = len(user.encode()) + len(system.encode())
        done = rounds_done(path, lang, t)
        if done >= MAX_ROUNDS and not a.extra_round:
            print(f'Not reviewed: {T.tr_path(path, lang)} has had {done} rounds (limit {MAX_ROUNDS}). Restore the last reviewed '
                  'text and decline the remaining findings with reasons, or run with --extra-round for a critical fix.'); continue
        if size > MAX_BYTES: print(f'Skipped {T.tr_path(path, lang)}: {size:,} bytes is over the {MAX_BYTES:,} limit'); continue
        if a.dry_run or not key:
            print(f'{"Would review" if a.dry_run else "No key (secret OPENAI_TRANSLATION_KEY not set); not reviewed"}: '
                  f'{T.tr_path(path, lang)} ({size:,} bytes, about {size // 4:,} tokens)'); continue
        rec = write_review(path, lang, t, call(key, system, user), brief_sha, size)
        blocking = sum(1 for x in rec['findings'] if x['severity'] in T.BLOCK_SEVERITIES)
        print(f'Reviewed {T.tr_path(path, lang)}: {len(rec["findings"])} findings ({blocking} critical or major), about ${rec["cost_usd"]:.2f}')
    if len(todo) > a.max: print(f'{len(todo) - a.max} more waiting; they run on the next push or a manual run.')

if __name__ == '__main__':
    main()
