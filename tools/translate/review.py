#!/usr/bin/env python3
"""
review.py: the outside AI review of each translation, through OpenAI's Batch API (half price; results usually within
hours, at most 24). Same reviewer model as tools/review/review.py.

Runs in CI (.github/workflows/translation-review.yml) on translation pull requests:

  python3 tools/translate/review.py submit     send every translation that passes the mechanical check and has no review
                                               of its exact current text (one round each) as one batch; the
                                               batch id is kept in translations/_batch.json on the branch
  python3 tools/translate/review.py collect    if that batch is finished, write translations/<page>/review-<lang>.json
                                               (machine-readable, tied to the translation's sha256) and review-<lang>.md,
                                               and remove _batch.json
  python3 tools/translate/review.py submit --direct --max-usd 60
                                               send the same requests one by one at full price (no batch: results in
                                               minutes, about double the cost), write the reviews at once, stop before
                                               the spend passes --max-usd (founder, Dec 23, 2026: "go direct")
  python3 tools/translate/review.py submit --dry-run    show what would be sent
  On a page whose English changed since its review, only the changed strings are sent (changed.py); --full-round sends it whole
  python3 tools/translate/review.py submit --changed-since origin/main
                                               only the translations this branch changes (CI), so parallel translation
                                               pull requests never pay for the same review twice

Nothing is sent but the published English text and its translation. The key comes from the environment (GitHub secret
OPENAI_TRANSLATION_KEY: a separate OpenAI project key with a hard monthly budget, never the founder's main key).
Answering a finding: fix the translation (the next batch reviews the new text), or decline it by adding
"responses": {"F2": "rejected: <reason>"} to review-<lang>.json. Critical and major findings block publication until
one or the other is done.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, time, urllib.error, urllib.request, uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T, changed as C
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import review_models as RM   # tools/review_models.json: model per review job, changed only after the eval (founder, Dec 17, 2026)

_ROUTE = RM.route('translations')
MODEL = _ROUTE['model']
PRICE = RM.price(MODEL)  # batch USD per 1M tokens (input, output); check openai.com/api/pricing
API = 'https://api.openai.com/v1'
STATE = os.path.join(T.TDIR, '_batch.json')
HERE = os.path.dirname(os.path.abspath(__file__))
BRIEF = os.path.join(HERE, 'brief-translation.md')
GLOSSARY = os.path.join(T.TDIR, 'GLOSSARY.md')
STANDARD = os.path.join(T.ROOT, 'distribution', 'WRITING-STANDARD.md')
MAX_BYTES = 400_000
SPEND_LIMIT = re.compile(r'insufficient_quota|exceeded your current quota|billing_hard_limit|hard limit|budget', re.I)   # a rate limit (tokens per minute) is not a spend limit
DIRECT_FACTOR = 2     # a direct (non-batch) request costs about twice the batch price
EFFORT = _ROUTE.get('effort') or 'high'   # reasoning effort; see tools/review-calibration/2026-12-11-effort/
MAX_ROUNDS = 1        # founder rule, Dec 23, 2026: one review round per translation of one English version (was 3 from Dec 10; rounds 2-4 never converged)
FLAG_MAX_SHARE = 0.6  # a round 2-3 review sends only the flagged and edited segments, unless they are more than this share of the page

NO_CACHE = os.path.join(T.TDIR, '_no_cache_options')   # written by collect if OpenAI ever rejects the cache fields

def system_prompt():
    """The fixed part of every request: the brief, the writing standard (founder, Dec 19, 2026: the translation reviewer
    gets it), then the glossary. It is identical across requests and comes first, so OpenAI can cache it (prompt caching
    works on an identical prefix); the page-specific text follows in the user message."""
    return (open(BRIEF, encoding='utf-8').read() + '\n\n===== HOUSE WRITING STANDARD (distribution/WRITING-STANDARD.md) =====\n' + open(STANDARD, encoding='utf-8').read()
            + '\n\n===== GLOSSARY =====\n' + open(GLOSSARY, encoding='utf-8').read())

def bundle(path, doc, lang):
    t = T.load(T.tfile(path, lang)); segs = T.extract(doc); trs, _ = T.match(segs, t)
    rows = [f'[{i}] ({s["kind"]})\nEN: {s["en"]}\nTR: {tr}' for i, (s, tr) in enumerate(zip(segs, trs), 1)]
    return (f'Target language: {lang} ({T.LANGS[lang]["name"]})\nPage: {path}\n\n===== SEGMENTS =====\n\n' + '\n\n'.join(rows)), t

def bundle_delta(path, doc, lang, nums, followup=False, context=()):
    """Minimal-diff review: only the numbered segments that changed since the page's last review (same numbering as the
    whole page). The rest of the page was reviewed before and is not sent, except the context segments, which are shown so
    a term or a repeated sentence translated two ways can be seen."""
    t = T.load(T.tfile(path, lang)); segs = T.extract(doc); trs, _ = T.match(segs, t)
    rows = [f'[{i}] ({segs[i - 1]["kind"]})\nEN: {segs[i - 1]["en"]}\nTR: {trs[i - 1]}' for i in nums if 0 < i <= len(segs)]
    intro = ('FOLLOW-UP REVIEW: the rest of this page was reviewed before and had no finding in the segments left out. Review ONLY the '
             'segments below, which were flagged last round or edited since. ' if followup else
             'MINIMAL-DIFF REVIEW: the rest of this page was already reviewed. Review ONLY the segments below, which changed since then. ')
    ctx = [f'[{i}] ({segs[i - 1]["kind"]})\nEN: {segs[i - 1]["en"]}\nTR: {trs[i - 1]}' for i in context if 0 < i <= len(segs)]
    tail = ('\n\n===== CONTEXT: REVIEWED EARLIER, DO NOT REVIEW =====\n\nUse these only to check that the segments above use the same words for the '
            'same terms and phrases. If they do not, report it on the segment above, never on a context segment.\n\n' + '\n\n'.join(ctx)) if ctx else ''
    return (f'Target language: {lang} ({T.LANGS[lang]["name"]})\nPage: {path}\n\n{intro}'
            f'Keep their numbers in your findings.\n\n===== SEGMENTS =====\n\n' + '\n\n'.join(rows) + tail), t, rows

def cached_messages(system, user, cache=True):
    """Chat messages with one explicit cache breakpoint after the fixed system text, and the request-level options that
    turn off OpenAI's default (implicit) breakpoint at the end of the user message. Without this, every request was
    written to the cache in full at 1.25 times the input price and never read back (RUN.json usage, Dec 2026: cached_tokens 0,
    cache_write_tokens = all input). Now only the fixed prefix is written; later requests read it at a small fraction."""
    if not cache:
        return {'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    return {'prompt_cache_options': {'mode': 'explicit'},
            'messages': [{'role': 'system', 'content': [{'type': 'text', 'text': system, 'prompt_cache_breakpoint': {'mode': 'explicit'}}]},
                         {'role': 'user', 'content': user}]}

def cache_rejected(err):
    return 'prompt_cache' in json.dumps(err or '')

def api(key, method, path, body=None, headers=None, raw=False):
    req = urllib.request.Request(API + path, data=body, method=method, headers={'Authorization': 'Bearer ' + key, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=300) as r: data = r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f'OpenAI error {e.code}: {e.read().decode(errors="replace")[:400]}')
    return data if raw else json.loads(data)

def request_line(cid, system, user, effort=None, model=None):
    return json.dumps({'custom_id': cid, 'method': 'POST', 'url': '/v1/chat/completions',
                       'body': {'model': model or MODEL, 'reasoning_effort': effort or EFFORT, 'response_format': {'type': 'json_object'},
                                **cached_messages(system, user, cache=not os.path.isfile(NO_CACHE))}},
                      ensure_ascii=False)

source_sha = T.source_sha

def rounds_done(path, lang, t):
    r = T.load(T.rfile(path, lang)) or {}
    return r.get('round', 1) if r.get('source_sha256') == source_sha(t) else 0

def old_translation(path, lang, want, by=T.tr_hash):
    """The translation file as it was when its review was written (the version whose hash the review records), from git
    history, or None. by=source_sha finds the newest version with that English instead."""
    f = os.path.relpath(T.tfile(path, lang), T.ROOT)
    log = subprocess.run(['git', 'log', '--format=%H', '-n', '60', '--', f], cwd=T.ROOT, capture_output=True, text=True)
    if not log.stdout.strip(): return None
    data = subprocess.run(['git', 'cat-file', '--batch'], cwd=T.ROOT, capture_output=True,      # one process for all versions
                          input=''.join(f'{c}:{f}\n' for c in log.stdout.split()).encode()).stdout
    i, seen = 0, set()
    while i < len(data):
        j = data.index(b'\n', i); head = data[i:j].split(); i = j + 1
        if head[-1] == b'missing' or len(head) != 3: continue
        body = data[i:i + int(head[2])]; i += int(head[2]) + 1
        if head[0] in seen: continue
        seen.add(head[0])
        try: old = json.loads(body)
        except ValueError: continue
        if by(old) == want: return old
    return None

def flagged_scope(path, doc, lang, t):
    """Round 2-3 reviews send only what the last review flagged or what has been edited since (founder, Dec 20, 2026,
    to cut cost: in the Dec 19 test a flagged-segments check cost $0.21 against $0.54 for the whole page). Returns the
    1-based segment numbers, or None when the whole page must go: no earlier review of this English, a minimal-diff
    page, the reviewed text is not in git, nothing changed, or the segments are most of the page anyway. Segments that
    were neither flagged nor edited had no finding and keep their review."""
    r = T.load(T.rfile(path, lang))
    if not r or r.get('source_sha256') != source_sha(t) or r.get('carried_over') or r.get('translation_sha256') == T.tr_hash(t): return None
    old = old_translation(path, lang, r['translation_sha256'])
    if not old: return None
    segs = T.extract(doc); trs, _ = T.match(segs, t); otrs, _ = T.match(segs, old)
    nums = {i for i, (a, b) in enumerate(zip(trs, otrs), 1) if a != b}
    resp = r.get('responses') or {}
    for f in r.get('findings') or []:
        if f.get('severity') not in T.BLOCK_SEVERITIES or re.match(r'(rejected|limitation):\s*\S', resp.get(f.get('id'), '')): continue
        try: n = int(f.get('segment'))
        except (TypeError, ValueError): return None   # a finding about the whole page: send the whole page
        if not 0 < n <= len(segs): return None        # a finding that points at no segment: send the whole page
        nums.add(n)
    if not nums or len(nums) > FLAG_MAX_SHARE * len(segs): return None
    return sorted(nums)

def _pending_english(r):
    """The hash of the last text the reviewer had read in full, for records without `read_segments`: the text before the first
    minimal-diff edit that is still unreviewed, or the recorded text when there is none."""
    first = next((e for e in r.get('carried_over') or [] if e.get('delta') and not e.get('delta_reviewed')), None)
    return first['from_translation_sha256'] if first else r.get('translation_sha256')

def text_at(path, lang, t, want):
    return t if T.tr_hash(t) == want else old_translation(path, lang, want)

def recorded_text(path, lang, t, r):
    """The text a review record is tied to. A squash merge can drop that file from git; the newest version with the same
    English then stands in for it."""
    return text_at(path, lang, t, r['translation_sha256']) or old_translation(path, lang, r['source_sha256'], source_sha)

def changed_scope(path, lang, t):
    """Founder, Dec 28, 2026: (segment numbers, None) when only the changed strings of this translation need the review, or
    (None, reason) when the whole page does (changed.py). Only for new English on a page that has been reviewed before."""
    r = T.load(T.rfile(path, lang))
    if not r or not r.get('source_sha256'): return None, 'never reviewed'
    if r['source_sha256'] == source_sha(t): return None, 'the English has not changed'
    before = recorded_text(path, lang, t, r)
    read = r.get('read_segments')
    if not read:
        late = [e for e in r.get('carried_over') or [] if e.get('delta') and not e.get('delta_reviewed')]
        full = (text_at(path, lang, t, _pending_english(r)) if late else before)
        if full: read = [C.key(s) for s in full['segments']]
        elif before and len(late) == 1:   # the strings of that one unreviewed edit are known by number
            read = [C.key(s) for i, s in enumerate(before['segments'], 1) if i not in late[0]['delta']]
        else: return None, 'the reviewed text is not in git'
    # answers to findings that were merged without `translate.py delta` are not a new round either: the last text with the
    # reviewed English, not the recorded one, shows which translations were edited after the English changed
    last = old_translation(path, lang, r['source_sha256'], source_sha) or before
    return C.scope(t['segments'], read, last and last['segments'])

def never_read(path, lang, t, r):
    """Numbers of the strings whose English no review has read, on a page whose record was moved by hand before its
    minimal-diff review was sent (`translate.py delta` before Dec 28, 2026). None when that cannot be told."""
    read = r.get('read_segments')
    if not read:
        full = text_at(path, lang, t, _pending_english(r))
        if not full: return None
        read = [C.key(s) for s in full['segments']]
    return [i for i, s in enumerate(t['segments'], 1) if C.key(s) not in set(read)]

def delta_numbers(path, lang, t, r):
    """What a minimal-diff review sends: every string that differs from the last text the reviewer read, in its English or its
    translation, found by content. Entries recorded the old way may carry wrong numbers, so those are used only when that text
    is not in git."""
    late = [e for e in r.get('carried_over') or [] if e.get('delta') and not e.get('delta_reviewed')]
    full = text_at(path, lang, t, _pending_english(r)) if late else None
    if not full: return sorted({n for e in late for n in e['delta']})
    seen = {(C.key(s), C._tr(s)) for s in full['segments']}
    return [i for i, s in enumerate(t['segments'], 1) if (C.key(s), C._tr(s)) not in seen]

def write_review(path, lang, t, res, brief_sha, size, scope=None, whole_older=False):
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
           'usage': u,   # raw usage incl. cached-token details, for the monthly API cost check
           'verdict': out.get('verdict', ''), 'findings': findings, 'could_not_verify': out.get('could_not_verify') or [],
           'responses': {}, 'read_segments': [C.key(s) for s in t['segments']]}
    if scope:
        rec['scope_segments'] = scope   # round 2-3: only these segments were sent; the rest had no finding and was not edited
        old = T.load(T.rfile(path, lang))   # the earlier review, still on disk until it is overwritten below
        for x in (old or {}).get('findings') or []:   # keep the audit trail of answered findings on the segments not sent
            ans = (old.get('responses') or {}).get(x.get('id'), '')
            if re.match(r'(rejected|limitation):\s*\S', ans) and x.get('segment') not in scope:
                nid = f'{x["id"]}@r{rnd - 1}'
                rec['findings'].append({**x, 'id': nid}); rec['responses'][nid] = ans
    old_md = ''
    if whole_older:   # a whole-page round over a record whose reviewed text is not in git: keep every answered finding and the earlier write-up
        old = T.load(T.rfile(path, lang)) or {}
        for x in old.get('findings') or []:
            ans = (old.get('responses') or {}).get(x.get('id'), '')
            if ans:
                nid = f'{x["id"]}@r{rnd - 1}'
                rec['findings'].append({**x, 'id': nid}); rec['responses'][nid] = ans
        if os.path.isfile(T.rfile(path, lang)[:-5] + '.md'): old_md = open(T.rfile(path, lang)[:-5] + '.md', encoding='utf-8').read()
    f = T.rfile(path, lang)
    with open(f, 'w', encoding='utf-8') as fh: fh.write(json.dumps(rec, ensure_ascii=False, indent=1) + '\n')
    md = [f'# Translation review: {T.tr_path(path, lang)}', '',
          f'Outside AI review, not peer review. Round {rnd} of at most {MAX_ROUNDS}. Reviewer {MODEL} (OpenAI), {rec["date"]}; brief sha256 `{brief_sha}`; '
          f'translation sha256 `{rec["translation_sha256"]}`; {rec["tokens_in"]} tokens in, {rec["tokens_out"]} out; about ${cost:.2f}.', '',
          *([f'Segments reviewed this round: {scope} (flagged last round or edited since; the others had no finding and were not changed).', ''] if scope else []),
          '## Verdict', '', rec['verdict'], '', '## Findings', '']
    md += [f'- **{x["id"]}** ({x["severity"]}, segment {x["segment"]}): {x["problem"]}  \n  Proposed fix: {x["fix"]}' for x in findings] or ['None.']
    md += ['', '## Could not verify', ''] + ([f'- {x}' for x in rec['could_not_verify']] or ['Nothing listed.'])
    if old_md: md += ['', '## Earlier review of this translation (kept)', '', old_md]
    with open(f[:-5] + '.md', 'w', encoding='utf-8') as fh: fh.write('\n'.join(md) + '\n')
    return rec

def changed_since(ref):
    """(page key, lang) of the translations this branch changes against ref. A translation pull request reviews only
    its own pages, so two open pull requests never send the same text (before Dec 11, 2026, each sent every unreviewed
    translation in the repository, and parallel pull requests paid for the same review twice)."""
    r = subprocess.run(['git', 'diff', '--name-only', f'{ref}...HEAD', '--', 'translations'], cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode: sys.exit(f'git diff against {ref} failed (fetch it first):\n{r.stderr}')
    out = set()
    for f in r.stdout.split():
        d, name = os.path.split(os.path.relpath(os.path.join(T.ROOT, f), T.TDIR))
        if name.endswith('.json') and name[:-5] in T.LANGS: out.add((d, name[:-5]))
    return out

SETTLE_MAX_HOLD_H = 72   # a page is never held longer than this, however often its English keeps changing

def english_change_times(path, lang, limit=40):
    """Author times (newest first) of the commits that changed the English of this page's translation file: the segment
    English text (source_sha), not fixes to the translation or review, rebases or amends. None if git cannot say."""
    f = T.tfile(path, lang)
    r = subprocess.run(['git', 'log', f'-{limit}', '--format=%H %at', '--', f], cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode: return None
    commits = [l.split() for l in r.stdout.splitlines() if l.strip()]
    rel = os.path.relpath(f, T.ROOT).replace(os.sep, '/')
    shas = []
    for h, _ in commits:
        b = subprocess.run(['git', 'show', f'{h}:{rel}'], cwd=T.ROOT, capture_output=True, text=True)
        try: shas.append(source_sha(json.loads(b.stdout)) if b.returncode == 0 else None)
        except (ValueError, KeyError, TypeError): shas.append(None)
    out = []
    for i, (h, at) in enumerate(commits):
        older = shas[i + 1] if i + 1 < len(shas) else None
        if shas[i] != older: out.append(int(at))
    return out

def settled(path, lang, hours, now=None):
    """True when the English of this page has been unchanged for `hours` hours, judged from the commit history of its
    translation file by the time its English text last changed (founder rule, Dec 27, 2026, cost: the nightly batch sends
    a page only once its English has settled, so a page edited three or four times in a day is reviewed once). Fixes to the
    translation or review, rebases and amends do not restart the wait. A page whose English keeps changing is never held
    longer than SETTLE_MAX_HOLD_H hours from the start of the chain of edits, so it cannot be skipped forever.
    hours = 0 disables the rule (manual urgent submit). If git cannot say, the page is sent and a warning is printed."""
    if hours <= 0: return True
    times = english_change_times(path, lang)
    if times is None:
        print(f'Warning: git history unreadable for {T.tr_path(path, lang)}; settle rule skipped for it.'); return True
    if not times: return True
    now = time.time() if now is None else now
    if now - times[0] >= hours * 3600: return True
    start = times[0]                       # start of the chain of edits, each less than `hours` after the one before
    for t in times[1:]:
        if start - t >= hours * 3600: break
        start = t
    return now - start >= SETTLE_MAX_HOLD_H * 3600

def pending(build_first=True):
    """Translations waiting for a review: [(path, doc, lang)]."""
    if build_first:
        r = subprocess.run([sys.executable, os.path.join(T.ROOT, 'build.py')], cwd=T.ROOT, capture_output=True, text=True)
        if r.returncode: sys.exit('build.py failed:\n' + r.stdout + r.stderr)
    todo = []
    for path in T.pages_with_translations():
        doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
        if doc is None: continue
        for lang in T.LANGS:
            st, _ = T.status(path, doc, lang)
            if st == 'unreviewed': todo.append((path, doc, lang))
            elif st in ('incomplete', 'failing'): print(f'Not sent for review (fix the mechanical check first): {T.tr_path(path, lang)}')
    return todo

def delta_pending_pages():
    """Pages with a recorded minimal-diff review waiting: [(path, doc, lang, segment numbers, delta reviews done)]."""
    out = []
    for path in T.pages_with_translations():
        doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
        if doc is None: continue
        for lang in T.LANGS:
            st, _ = T.status(path, doc, lang)
            if st not in ('ready', 'blocked'): continue
            nums, done = T.delta_pending(T.load(T.rfile(path, lang)))
            if nums: out.append((path, doc, lang, nums, done))
    return out

def write_delta_review(path, lang, t, res, size, nums, english=False):
    """Add the findings of a minimal-diff review to the page's review. It is not a new round; the page keeps its round,
    hashes and earlier findings. Open critical or major findings block the language as usual. english: the review of the
    changed strings of new English (changed_scope); the record moves to the new text only now that it has been read, and
    this is the one round of that English version."""
    f = T.rfile(path, lang); r = T.load(f)
    if english:
        try: json.loads(res['choices'][0]['message']['content'])
        except (ValueError, TypeError): return None     # nothing was reviewed: the record stays on the old text and the strings go again
        day = dt.date.today().isoformat(); kept = C.apply(r, t['segments'], nums, recorded_text(path, lang, t, r)['segments'], day)
        r.setdefault('carried_over', []).append({'from_translation_sha256': r['translation_sha256'], 'date': day, 'segments': len(nums),
                                                 'delta': nums, 'reason': 'English changed; only the changed strings were reviewed',
                                                 'delta_reviewed': day, 'english': True, **({'numbers_kept': True} if kept else {})})
        r.update(translation_sha256=T.tr_hash(t), source_sha256=source_sha(t), round=1, read_segments=[C.key(s) for s in t['segments']])
    msg = res['choices'][0]['message']['content']; u = res.get('usage', {})
    bad = False
    try: out = json.loads(msg)
    except ValueError: bad = True; out = {'verdict': 'Reviewer did not return JSON; treated as blocking.', 'findings': [
        {'severity': 'critical', 'segment': 0, 'problem': 'unparseable review output', 'fix': 'rerun the review'}]}
    full = None if english or bad else delta_numbers(path, lang, t, r)
    if full is not None and set(full) <= set(nums):   # all that was waiting has now been read
        for e in r.get('carried_over') or []:
            if e.get('delta') and not e.get('delta_reviewed'): e['delta_reviewed'] = dt.date.today().isoformat()
        r['read_segments'] = [C.key(s) for s in t['segments']]
    n0 = len(r.get('findings') or []); today = dt.date.today().isoformat()
    new = [{'id': f'F{n0 + i}', 'severity': str(x.get('severity', 'major')).lower(), 'segment': x.get('segment'), 'problem': x.get('problem', ''),
            'fix': x.get('fix', ''), 'delta_review': today} for i, x in enumerate(out.get('findings') or [], 1)]
    cost = u.get('prompt_tokens', 0) / 1e6 * PRICE[0] + u.get('completion_tokens', 0) / 1e6 * PRICE[1]
    r.setdefault('findings', []).extend(new)
    r.setdefault('delta_reviews', []).append({'date': today, 'segments': nums, 'model': MODEL, 'tokens_in': u.get('prompt_tokens'),
                                              'tokens_out': u.get('completion_tokens'), 'cost_usd': round(cost, 4), 'verdict': out.get('verdict', ''),
                                              'findings': [x['id'] for x in new]})
    for e in r.get('carried_over') or []:
        if not bad and e.get('delta') and not e.get('delta_reviewed') and set(e['delta']) <= set(nums): e['delta_reviewed'] = today
    with open(f, 'w', encoding='utf-8') as fh: fh.write(json.dumps(r, ensure_ascii=False, indent=1) + '\n')
    md = ['', f'## Minimal-diff review, {today}', '', f'Segments {nums} only; the rest of the page keeps the review above. {MODEL} (OpenAI), about ${cost:.2f}.', '',
          out.get('verdict', ''), '']
    md += [f'- **{x["id"]}** ({x["severity"]}, segment {x["segment"]}): {x["problem"]}  \n  Proposed fix: {x["fix"]}' for x in new] or ['None.']
    with open(f[:-5] + '.md', 'a', encoding='utf-8') as fh: fh.write('\n'.join(md) + '\n')
    return new

def submit(a, key):
    if os.path.isfile(STATE):
        print(f'A review batch is already pending ({T.load(STATE)["batch"]}); collect it first.'); return
    system = system_prompt(); brief = open(BRIEF, encoding='utf-8').read()
    glossary = open(GLOSSARY, encoding='utf-8').read()
    lines, items = [], []
    work = pending()
    if getattr(a, 'changed_since', None):
        mine = changed_since(a.changed_since)
        skip = [(p, l) for p, _, l in work if (os.path.relpath(os.path.dirname(T.tfile(p, l)), T.TDIR), l) not in mine]
        for p, l in skip: print(f'Left to its own pull request (unchanged here): {T.tr_path(p, l)}')
        work = [w for w in work if (w[0], w[2]) not in skip]
    settle = getattr(a, 'settle_hours', 0) or 0
    if not (0 <= settle < float('inf')): sys.exit('--settle-hours must be a finite number, 0 or more')
    held = [(p, l) for p, _, l in work if not settled(p, l, settle)]
    for p, l in held: print(f'Held for a later night (English changed in the last {settle:g} hours): {T.tr_path(p, l)}')
    work = [w for w in work if (w[0], w[2]) not in held]
    for path, doc, lang in work:
        user, t = bundle(path, doc, lang)
        done = rounds_done(path, lang, t)
        scope = None if getattr(a, 'full_round', False) or not done else flagged_scope(path, doc, lang, t)
        if scope: user = bundle_delta(path, doc, lang, scope, followup=True)[0]
        nums = why = None
        if not done and not getattr(a, 'full_round', False):
            # the numbers count the strings of the file, so the file must list the page as it is now
            same = [C.key(s) for s in t['segments']] == [C.key(s) for s in T.extract(doc)]
            nums, why = changed_scope(path, lang, t) if same else (None, 'the file does not list the current page; run translate.py prepare')
            if nums: user = bundle_delta(path, doc, lang, nums, context=C.context(t['segments'], nums, glossary))[0]
        size = len(user.encode()) + len(system.encode())
        if done >= MAX_ROUNDS and not a.extra_round:
            print(f'Not sent: {T.tr_path(path, lang)} has had {done} rounds (limit {MAX_ROUNDS}). Restore the last reviewed text and '
                  'decline the remaining findings with reasons, drop it from this pull request, or use --extra-round for a critical fix.'); continue
        if size > MAX_BYTES: print(f'Not sent: {T.tr_path(path, lang)} is {size:,} bytes (limit {MAX_BYTES:,})'); continue
        cid = f'r{len(items)}'
        lines.append(request_line(cid, system, user))
        items.append({'id': cid, 'page': path, 'lang': lang, 'translation_sha256': T.tr_hash(t), 'bytes': size, **({'scope': scope} if scope else {}),
                      **({'delta': nums, 'english': True} if nums else {})})
        print(f'{"Would send" if a.dry_run or not key else "Sending"}: {T.tr_path(path, lang)} (round {done + 1}, '
              + (f'{len(scope)} flagged or edited segments, ' if scope else f'{len(nums)} changed strings of {len(t["segments"])}, ' if nums
                 else f'whole page: {why}, ' if why else '') + f'about {size // 4:,} tokens)')
    dwork = delta_pending_pages()
    if getattr(a, 'changed_since', None):
        dwork = [w for w in dwork if (os.path.relpath(os.path.dirname(T.tfile(w[0], w[2])), T.TDIR), w[2]) in mine]
    for path, doc, lang, nums, done in dwork:
        if not settled(path, lang, settle):
            print(f'Held for a later night (English changed in the last {settle:g} hours): {T.tr_path(path, lang)} (minimal-diff review)'); continue
        if done >= MAX_ROUNDS and not a.extra_round:
            print(f'Not sent: {T.tr_path(path, lang)} has had {done} minimal-diff reviews (limit {MAX_ROUNDS}); decline the findings with reasons.'); continue
        t = T.load(T.tfile(path, lang)); nums = delta_numbers(path, lang, t, T.load(T.rfile(path, lang)))
        if [C.key(s) for s in t['segments']] != [C.key(s) for s in T.extract(doc)]:
            print(f'Not sent: {T.tr_path(path, lang)} does not list the current page; run translate.py prepare'); continue
        if getattr(a, 'whole_older', False) and a.extra_round and (not nums or never_read(path, lang, t, T.load(T.rfile(path, lang))) is None):
            user, t = bundle(path, doc, lang); size = len(user.encode()) + len(system.encode()); cid = f'r{len(items)}'
            if size > MAX_BYTES: print(f'Not sent: {T.tr_path(path, lang)} is {size:,} bytes (limit {MAX_BYTES:,})'); continue
            lines.append(request_line(cid, system, user))
            items.append({'id': cid, 'page': path, 'lang': lang, 'translation_sha256': T.tr_hash(t), 'bytes': size, 'whole_older': True})
            print(f'{"Would send" if a.dry_run or not key else "Sending"}: {T.tr_path(path, lang)} (whole-page review; the earlier record is kept, about {size // 4:,} tokens)'); continue
        if not nums: continue
        user, t, rows = bundle_delta(path, doc, lang, nums, context=C.context(t['segments'], nums, glossary))
        if not rows: continue
        size = len(user.encode()) + len(system.encode()); cid = f'r{len(items)}'
        lines.append(request_line(cid, system, user))
        items.append({'id': cid, 'page': path, 'lang': lang, 'translation_sha256': T.tr_hash(t), 'bytes': size, 'delta': nums})
        print(f'{"Would send" if a.dry_run or not key else "Sending"}: {T.tr_path(path, lang)} (minimal-diff review of segments {nums}, about {size // 4:,} tokens)')
    if not items: print('Nothing to review: every complete translation has a review of its current text.'); return
    budget = getattr(a, 'budget_usd', None)
    if budget is not None:
        # nightly budget guard (founder, Dec 30, 2026, tools/translate/spend_guard.py): pages over tonight's allowance wait for a later night
        import spend_guard as G
        send, wait, used = G.choose(items, budget)
        for it in wait: print(f'Held for a later night (monthly budget; tonight allows ${budget:.2f}): {T.tr_path(it["page"], it["lang"])}')
        keep = {it['id'] for it in send}
        lines = [l for l, it in zip(lines, items) if it['id'] in keep]; items = [it for it in items if it['id'] in keep]
        print(f'BUDGET_SPEND {used:.2f}')
        if not items: print('Nothing sent tonight: the monthly review budget is used for tonight.'); return
    if a.dry_run: return
    if not key: print('No key (secret OPENAI_TRANSLATION_KEY not set); nothing sent.'); return
    if getattr(a, 'direct', False): return direct(a, key, lines, items, brief)
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="translations.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    up = api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    batch = api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                     'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    state = {'batch': batch['id'], 'submitted': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), 'brief_sha256': T.sha(brief), 'items': items}
    with open(STATE, 'w', encoding='utf-8') as fh: fh.write(json.dumps(state, ensure_ascii=False, indent=1) + '\n')
    print(f'Submitted {len(items)} review(s) as batch {batch["id"]}.')

def chat(key, body):
    """One synchronous request at full price. Returns (status code, body); an error never stops the other reviews."""
    req = urllib.request.Request(API + '/chat/completions', data=json.dumps(body, ensure_ascii=False).encode(), method='POST',
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=900) as r: return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, {'error': e.read().decode(errors='replace')[:400]}
    except Exception as e:   # timeout, connection reset
        return 0, {'error': str(e)[:400]}

def direct(a, key, lines, items, brief):
    """No batch: send every request now (4 at a time), write each review as it arrives. Full price is about double the
    batch price, so the cost is counted at DIRECT_FACTOR times PRICE and sending stops once --max-usd is reached. A
    spend-limit error from OpenAI stops the run and is printed so it reaches the founder's to-do."""
    from concurrent.futures import ThreadPoolExecutor
    global PRICE
    PRICE = tuple(x * DIRECT_FACTOR for x in PRICE)
    budget = a.max_usd if getattr(a, 'max_usd', None) is not None else 60.0; spent = 0.0; stop = []
    by_id = {it['id']: it for it in items}
    def one(line):
        if stop: return None
        req = json.loads(line)
        for wait in (0, 20, 60, 180, 300):   # a rate-limit or server error is retried with a pause; a spend limit is not
            time.sleep(wait); st, body = chat(key, req['body'])
            if st == 200 or SPEND_LIMIT.search(str(body.get('error'))) or st in (400, 401, 403, 404): break
        return req['custom_id'], st, body
    with ThreadPoolExecutor(max_workers=4) as ex:
        for out in ex.map(one, lines):
            if out is None: continue
            cid, st, body = out
            if st != 200:
                print(f'No result for {T.tr_path(by_id[cid]["page"], by_id[cid]["lang"])}: HTTP {st} {str(body.get("error"))[:200]}')
                if SPEND_LIMIT.search(str(body.get('error'))):
                    stop.append(cid); print('DIRECT_STOPPED: OpenAI spend or rate limit reached; raise the limit on the translation project.')
                continue
            spent += apply_results([by_id[cid]], {cid: {'response': {'status_code': 200, 'body': body}}}, T.sha(brief))
            if spent >= budget and not stop:
                stop.append(cid); print(f'DIRECT_STOPPED: spend ${spent:.2f} reached the limit of ${budget:.2f}; the rest waits for the next run.')
    print(f'DIRECT_SPEND {spent:.2f}')

def apply_results(items, results, brief_sha):
    """Write the reviews for the finished requests (batch results or direct answers). Returns the cost of the reviews written."""
    spent = 0.0
    for it in items:
        t = T.load(T.tfile(it['page'], it['lang']))
        res = results.get(it['id'])
        if res and cache_rejected((res.get('response') or {}).get('body') or res.get('error')) and not os.path.isfile(NO_CACHE):
            open(NO_CACHE, 'w').write('OpenAI rejected the prompt-cache fields; requests on this branch are sent without them.\n')
            print('OpenAI rejected the prompt-cache fields; the next batch is sent without them.')
        if not res or (res.get('response') or {}).get('status_code') != 200:
            print(f'No result for {T.tr_path(it["page"], it["lang"])}; it will be resubmitted.'); continue
        if not t or T.tr_hash(t) != it['translation_sha256']:
            print(f'Translation changed since it was sent: {T.tr_path(it["page"], it["lang"])}; its new text will be reviewed next.'); continue
        if it.get('delta'):
            new = write_delta_review(it['page'], it['lang'], t, res['response']['body'], it['bytes'], it['delta'], it.get('english', False))
            if new is None:
                u = res['response']['body'].get('usage', {}); spent += u.get('prompt_tokens', 0) / 1e6 * PRICE[0] + u.get('completion_tokens', 0) / 1e6 * PRICE[1]
                print(f'The reviewer returned no JSON for {T.tr_path(it["page"], it["lang"])}; its changed strings go again in the next batch.'); continue
            spent += (T.load(T.rfile(it['page'], it['lang']))['delta_reviews'][-1].get('cost_usd') or 0)
            print(f'Minimal-diff review of {T.tr_path(it["page"], it["lang"])}: {len(new)} findings, '
                  f'{sum(1 for x in new if x["severity"] in T.BLOCK_SEVERITIES)} critical or major'); continue
        rec = write_review(it['page'], it['lang'], t, res['response']['body'], brief_sha, it['bytes'], it.get('scope'), bool(it.get('whole_older')))
        blocking = sum(1 for x in rec['findings'] if x['severity'] in T.BLOCK_SEVERITIES)
        spent += rec['cost_usd'] or 0
        print(f'Reviewed {T.tr_path(it["page"], it["lang"])} (round {rec["round"]}): {len(rec["findings"])} findings, '
              f'{blocking} critical or major, about ${rec["cost_usd"]:.3f}')
    return spent


def collect(a, key):
    st = T.load(STATE)
    if not st: print('No review batch pending.'); return
    if not key: print('No key; cannot collect.'); return
    b = api(key, 'GET', f'/batches/{st["batch"]}')
    if b['status'] in ('validating', 'in_progress', 'finalizing'):
        print(f'Batch {st["batch"]}: {b["status"]} (submitted {st["submitted"]}).'); return
    if b['status'] != 'completed' or not b.get('output_file_id'):
        errs = json.dumps(b.get('errors'), ensure_ascii=False)[:600] if b.get('errors') else 'none given'
        os.remove(STATE); print(f'Batch {st["batch"]} ended as {b["status"]} without results (errors: {errs}); it will be resubmitted.'); return
    results = {}
    for line in api(key, 'GET', f'/files/{b["output_file_id"]}/content', raw=True).decode().splitlines():
        if line.strip():
            x = json.loads(line); results[x['custom_id']] = x
    print(f'Collected batch {st["batch"]}: {len(results)} result(s) for {len(st["items"])} item(s).')   # read by the monthly API cost check
    apply_results(st['items'], results, st['brief_sha256'])
    os.remove(STATE)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['submit', 'collect'])
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--changed-since', metavar='REF', help='submit only translations this branch changes against REF (CI: origin/main)')
    ap.add_argument('--full-round', action='store_true', help='send the whole page in round 2-3 instead of only its flagged and edited segments')
    ap.add_argument('--extra-round', action='store_true', help=f'allow one review beyond {MAX_ROUNDS} rounds (only for a critical fix)')
    ap.add_argument('--whole-older', action='store_true', help='with --extra-round: send the whole page for a pending minimal-diff record whose reviewed text is not in git (the earlier record and its answers are kept)')
    ap.add_argument('--settle-hours', type=float, default=0, help='send a page only when its English (translation file) has been unchanged this long; the nightly run uses 20, a manual urgent submit 0')
    ap.add_argument('--budget-usd', type=float, help='nightly budget guard: send only about this many dollars of reviews tonight (study pages first, then the cheapest); the rest wait')
    ap.add_argument('--direct', action='store_true', help='send the requests now at full price instead of as a batch')
    ap.add_argument('--max-usd', type=float, help='with --direct: stop sending when the reviews written cost this much (default 60)')
    a = ap.parse_args()
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    submit(a, key) if a.cmd == 'submit' else collect(a, key)

if __name__ == '__main__':
    main()
