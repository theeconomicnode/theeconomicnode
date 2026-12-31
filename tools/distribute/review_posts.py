#!/usr/bin/env python3
"""
review_posts.py: the outside AI review of queued posts against the published source and the ten editorial rules
(PLAYBOOK.md section 7b). Same reviewer model as the translation review (tools/translate/review.py).

  OPENAI_API_KEY=... python3 tools/distribute/review_posts.py [--max 12]
  python3 tools/distribute/review_posts.py --dry-run

Runs in CI (.github/workflows/distribution-review.yml) on pull requests that change the queue. For each post that
draws on a published page (study, note, correction, video) and has no review of its exact current post.toml, it sends
the brief (brief-posts.md) with the voice guide (distribution/VOICE.md), the post's text on every platform, its claim table, and the source page's text with its
study.json, and writes review.json and review.md into the post's folder. Nothing else is sent.

A critical finding blocks the post (postqueue.check_post; major and minor findings are warnings in the pull request) until the post is fixed (the next run reviews the
new text) or the finding is answered in review.json: "responses": {"F2": "rejected: <reason>"}. The founder sees the
review in the pull request before merging; the merge remains the only approval.

The key: secret OPENAI_TRANSLATION_KEY, the separate OpenAI project key with a hard monthly budget that the translation
review already uses (no new account or setup). Without a key it does nothing and says so.
"""
import argparse, datetime as dt, hashlib, http.client, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q  # noqa: E402
import review_stamp as STAMP  # noqa: E402

BRIEF = os.path.join(HERE, 'brief-posts.md')
VOICE = os.path.join(q.ROOT, 'distribution', 'VOICE.md')
STANDARD = os.path.join(q.ROOT, 'distribution', 'WRITING-STANDARD.md')
REVIEWED_KINDS = q.REVIEWED_KINDS
OUT = [None]   # --out: write reviews to <dir>/<post id>/ (posts already on main), else into the post's folder


def rdir(p):
    if not OUT[0]:
        return p.dir
    d = os.path.join(OUT[0], p.id)
    os.makedirs(d, exist_ok=True)
    return d
MAX_BYTES = 200_000


def full_text(doc):
    """Every layer of a study page as plain text (the narration's extract leaves out the methods and materials layers,
    so the reviewer flagged claims those layers support)."""
    import html as H
    body = doc.split('<main', 1)[-1].split('</main>', 1)[0]
    body = re.sub(r'(?is)<(script|style|svg)\b.*?</\1>', ' ', body)
    body = re.sub(r'(?i)<br\s*/?>|</(p|li|h[1-6]|tr|div|section|details|summary|figcaption)>', '\n', body)
    text = H.unescape(re.sub(r'<[^>]+>', ' ', body))
    return '\n'.join(l for l in (re.sub(r'[ \t]+', ' ', x).strip() for x in text.splitlines()) if l)


def call(TR, key, system, user):
    """One synchronous chat completion with this job's model (tools/review_models.json) and the translation review's key (that tool now uses the Batch API,
    which takes hours; a post review runs while the pull request waits)."""
    # The fixed brief and voice guide come first with one explicit cache breakpoint (TR.cached_messages), so only that
    # prefix is written to OpenAI's prompt cache and later calls in the run read it cheaply. If OpenAI ever rejects the
    # cache fields, the call is repeated without them.
    for cache in (True, False):
        body = {'model': ROUTE['model'], 'reasoning_effort': ROUTE.get('effort') or 'high', 'response_format': {'type': 'json_object'},
                **TR.cached_messages(system, user, cache=cache)}
        try:
            return TR.api(key, 'POST', '/chat/completions', json.dumps(body, ensure_ascii=False).encode(),
                          {'Content-Type': 'application/json'})
        except SystemExit as e:
            if not (cache and TR.cache_rejected(str(e))): raise
            print('OpenAI rejected the prompt-cache fields; retrying without them.')


def post_sha(post):
    return hashlib.sha256(open(post.path, 'rb').read()).hexdigest()


def source_text(post):
    """The published page's text and, for a study, its study.json; '' when the source is not a page we hold."""
    sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
    import narration as N
    src = post.source or ''
    m = re.match(re.escape(q.SITE) + r'/research/([^/]+)/', src)
    if m:
        d = os.path.join(q.ROOT, 'studies', m.group(1))
        page = os.path.join(d, 'index.html')
        txt = full_text(open(page, encoding='utf-8').read()) if os.path.isfile(page) else ''
        sj = open(os.path.join(d, 'study.json'), encoding='utf-8').read() if os.path.isfile(os.path.join(d, 'study.json')) else ''
        return f'===== PAGE TEXT ({src}) =====\n{txt}\n\n===== study.json =====\n{sj}'
    for s in N.sources():
        if q.SITE + s['path'] == src:
            doc = open(os.path.join(q.ROOT, s['file']), encoding='utf-8').read()
            doc = doc.split('-->', 1)[1] if s['kind'] == 'methods-note' else doc
            return f'===== PAGE TEXT ({src}) =====\n' + '\n\n'.join(t for _, t in N.extract(doc))
    return ''


def post_text(post):
    L = [f'Post {post.id} ({post.kind}), scheduled {post.scheduled}, platforms {", ".join(post.platforms)}', '']
    for p in post.platforms:
        for i, part in enumerate(post.parts(p), 1):
            L.append(f'[{p} part {i}] {part.get("text", "")}')
            L += [f'[{p} part {i} image alt] {img.get("alt", "")}' for img in part.get('images', [])]
    v = post.data.get('video') or {}
    if v:
        L += [f'[video title] {v.get("title", "")}', f'[video alt] {v.get("alt", "")}']
    L += ['', 'Claim table:'] + [f'- claim: {c.get("claim")} | support: {c.get("support")}' for c in post.data.get('claims', [])]
    return '\n'.join(L)


def system_prompt():
    """The brief, then the house voice guide (founder decision, December 10, 2026: the reviewer checks posts against
    it; voice problems are minor unless already critical or major under the brief's severity rules)."""
    s = open(BRIEF, encoding='utf-8').read()
    if os.path.isfile(VOICE):
        s += '\n\n===== HOUSE VOICE GUIDE (distribution/VOICE.md) =====\n' + open(VOICE, encoding='utf-8').read()
    # Founder, Dec 19, 2026 (release-process audit item 2): the reviewer judges against the same standard the writers use.
    if os.path.isfile(STANDARD):
        s += '\n\n===== HOUSE WRITING STANDARD (distribution/WRITING-STANDARD.md) =====\n' + open(STANDARD, encoding='utf-8').read()
    return s


# Re-review trigger (founder, Dec 16, 2026: optimise API cost and productivity). The reviewer always receives the
# current brief and voice guide in full; this number only decides whether posts that ALREADY have a review of their
# current text are reviewed again. Bump it when a brief or voice-guide change could change a verdict on existing posts
# (a new or changed rule, severity rule or standard). Leave it for wording, typos, layout, or rules for a format that no
# queued post uses. Each bump re-reviews every changed post on open pull requests (about $4-5 in Dec 2026).
RULES_VERSION = 1
RULES_SHAS = {1: 'e02dec5785d49d3e528586ec49ecbae7445c593ad49cff5260f5e7678603fbbc'}   # full-brief hash in use when versions began


def brief_sha():
    return RULES_SHAS.get(RULES_VERSION) or hashlib.sha256(f'post-review-rules-v{RULES_VERSION}'.encode()).hexdigest()


def todo(posts):
    out = []
    for p in posts:
        if p.kind not in REVIEWED_KINDS or not (p.source or '').startswith(q.SITE):
            continue
        _, rec = q.current_review(p)   # in the post's folder or in distribution/reviews
        if rec is not None and STAMP.key() and not STAMP.genuine(rec):
            print(f'{p.id}: its review was not written by this job (no valid stamp), so it is reviewed again.')
            out.append(p)
            continue
        if rec is not None and rec.get('brief_sha256') in (None, brief_sha()):
            continue
        if rec is None and q.review_round(p) > q.MAX_REVIEW_ROUNDS:
            print(f'Not reviewed: {p.id} has had {q.MAX_REVIEW_ROUNDS} rounds that ended with a finding still open; hold it or ask the coordinator.')
            continue
        out.append(p)
    return out


MULTI = ('This request holds several posts that draw on the same published source. Review each post on its own, exactly '
         'as the brief says, as if it were the only post. Answer with JSON only: {"posts": [{"post": "<post id>", "verdict": ..., '
         '"findings": [...], "could_not_verify": [...]}, ...]}, one entry per post, each with the fields the brief asks for.')


_SOURCE_SHA = {}


def source_sha(post):
    """Hash of the published source text sent with the post (cached per source page)."""
    key = post.source or ''
    if key not in _SOURCE_SHA:
        _SOURCE_SHA[key] = hashlib.sha256(source_text(post).encode()).hexdigest()
    return _SOURCE_SHA[key]


def claims_sha(post):
    """Hash of the source without its DOIs, which are written into a study after publication and change no claim."""
    page, sep, sj = source_text(post).partition('===== study.json =====\n')
    if sj:
        try:
            sj = json.dumps({k: v for k, v in json.loads(sj).items() if 'doi' not in k.lower()}, sort_keys=True)
        except ValueError:
            pass
    return hashlib.sha256(re.sub(r'10\.\d{4,}/[^\s"<]+', '', page + sep + sj).encode()).hexdigest()


def reuse_review(p, brief_sha):
    """Copy a review of the same post text, brief and source text from another branch instead of paying for it again.
    Daily API audit, Dec 16, 2026: a post that sits on two pull request branches was reviewed once on each (about
    $0.20-0.60 a day). The review is unchanged: the reviewer saw exactly this input. Records written before
    Dec 16, 2026 carry no source_sha256, so they are never reused."""
    rel = os.path.relpath(os.path.join(p.dir, 'review.json'), q.ROOT)
    try:
        commits = subprocess.run(['git', 'log', '--all', '--format=%H', '--', rel], cwd=q.ROOT, capture_output=True,
                                 text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return False
    want = (post_sha(p), brief_sha, source_sha(p))
    for c in commits[:50]:
        try:
            rec = json.loads(subprocess.run(['git', 'show', f'{c}:{rel}'], cwd=q.ROOT, capture_output=True, text=True,
                                            check=True).stdout)
        except (OSError, subprocess.CalledProcessError, ValueError):
            continue
        if not isinstance(rec, dict) or (rec.get('post_sha256'), rec.get('brief_sha256'), rec.get('source_sha256')) != want:
            continue
        if STAMP.key() and not STAMP.genuine(rec):
            continue
        rec['round'] = q.review_round(p)      # this post's own count, not the other branch's
        rec['reviewed_at'] = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        rec['reused_from'] = c[:12]   # same record otherwise, so the monthly cost check counts its cost once
        STAMP.stamp(rec)
        json.dump(rec, open(os.path.join(rdir(p), 'review.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        write_md(p, rec, rec.get('cost_usd') or 0, rec.get('reviewed_with') or 1)
        print(f'Reused the review of {p.id} from commit {c[:12]}: same text, brief and source, no call.')
        return True
    return False


def write(p, out, brief_sha, source_sent, cost, shared, usage=None):
    findings = [{'id': f'F{i}', 'severity': str(f.get('severity', 'major')).lower(), 'rule': f.get('rule'),
                 'where': f.get('where', ''), 'problem': f.get('problem', ''), 'fix': f.get('fix', '')}
                for i, f in enumerate(out.get('findings') or [], 1)]
    rec = {'post': p.id, 'post_sha256': post_sha(p), 'round': q.review_round(p),   # read before this record replaces the last one
           'reviewed_at': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'reviewer': 'openai', 'model': TR_MODEL[0], 'date': dt.date.today().isoformat(),
           'brief_sha256': brief_sha, 'source_sha256': source_sha(p), 'source_sent': source_sent, 'reviewed_with': shared,
           'cost_usd': round(cost, 4),
           'usage': usage or {},   # raw usage of the shared call, for the monthly API cost check
           'verdict': out.get('verdict', ''), 'findings': findings, 'could_not_verify': out.get('could_not_verify') or [], 'responses': {}}
    STAMP.stamp(rec)
    json.dump(rec, open(os.path.join(rdir(p), 'review.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    write_md(p, rec, cost, shared)
    blocking = sum(x['severity'] == 'critical' for x in findings)
    print(f'Reviewed {p.id}: {len(findings)} finding(s), {blocking} critical (blocking), about ${cost:.2f}')


def write_md(p, rec, cost, shared):
    findings = rec['findings']
    md = [f'# Outside review of {p.id}', '', f'Outside AI review against the published source and the ten editorial rules; '
          f'not peer review. {rec["model"]}, {rec["date"]}, about ${cost:.2f}'
          + (f' (one call shared by {shared} posts on the same source)' if shared > 1 else '') + '.', '', rec['verdict'], '', '## Findings', '']
    md += [f'- **{x["id"]}** ({x["severity"]}, rule {x["rule"]}, {x["where"]}): {x["problem"]}  \n  Fix: {x["fix"]}' for x in findings] or ['None.']
    open(os.path.join(rdir(p), 'review.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')


TR_MODEL = ['']
sys.path.insert(0, os.path.dirname(HERE))
import review_models as RM   # noqa: E402  model per review job, changed only after the eval (founder, Dec 17, 2026)
ROUTE = RM.route('posts')
PRICE = RM.price(ROUTE['model'])   # batch USD per 1M tokens (input, output)

def record(batch, msg, u, cost, bsha, source_sent):
    """Writes the reviews that one call returned (several posts on the same source share a call)."""
    try:
        out = json.loads(msg)
        per = {str(x.get('post')): x for x in out.get('posts') or [] if isinstance(x, dict)}
    except ValueError:
        per = {}
    if len(batch) == 1 and not per:
        try:
            one = json.loads(msg)
            if 'posts' not in one:   # the reviewer answered in the single-post shape of the brief
                per = {batch[0].id: one}
        except ValueError:
            pass
    for p in batch:
        if p.id not in per:
            print(f'No review returned for {p.id}; the next run reviews it again.')
            continue
        write(p, per[p.id], bsha, source_sent, cost / len(batch), len(batch), u)


# Nightly reviews through OpenAI's Batch API (founder, Dec 17, 2026, to cut cost): the same model, reasoning effort,
# brief and input at half the synchronous price. Reviews are nightly anyway, so nothing waits longer than a few
# minutes to an hour more; the workflow collects the results in the same run or the next hourly run. A manual run of
# the workflow (an urgent pull request) still reviews synchronously.
STATE = os.path.join(q.QUEUE, '_review_batch.json')   # on a pull request branch; with --out, <out>/_batch.json on main


def pending_posts():
    """{post id: post_sha256} of posts in this branch's pending batch."""
    if not os.path.isfile(STATE):
        return {}
    st = json.load(open(STATE, encoding='utf-8'))
    return {x['post']: x['post_sha256'] for it in st.get('items', []) for x in it['posts']}


def submit_batch(TR, key, system, requests, bsha):
    import uuid
    lines, items = [], []
    for n, (batch, user, src_sent) in enumerate(requests):
        cid = f'p{n}'
        lines.append(TR.request_line(cid, system, user, effort=ROUTE.get('effort'), model=ROUTE['model']))
        items.append({'id': cid, 'source_sent': src_sent, 'posts': [{'post': p.id, 'post_sha256': post_sha(p), 'claims_sha256': claims_sha(p)} for p, _ in batch]})
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nbatch\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="posts.jsonl"\r\nContent-Type: application/jsonl\r\n\r\n'
            ).encode() + '\n'.join(lines).encode() + f'\r\n--{b}--\r\n'.encode()
    up = TR.api(key, 'POST', '/files', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    res = TR.api(key, 'POST', '/batches', json.dumps({'input_file_id': up['id'], 'endpoint': '/v1/chat/completions',
                                                      'completion_window': '24h'}).encode(), {'Content-Type': 'application/json'})
    state = {'batch': res['id'], 'submitted': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
             'brief_sha256': bsha, 'items': items}
    STAMP.seal(state)
    with open(STATE, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(state, ensure_ascii=False, indent=1) + '\n')
    print(f'Submitted {sum(len(i["posts"]) for i in items)} post review(s) in {len(items)} request(s) as batch {res["id"]}.')


def collect(TR, key):
    """Writes the reviews of this branch's finished batch; returns True when nothing is pending any more."""
    if not os.path.isfile(STATE):
        print('No post review batch pending.')
        return True
    if not key:
        print('No key; cannot collect.')
        return False
    st = json.load(open(STATE, encoding='utf-8'))
    if not STAMP.sealed(st):     # edited on the branch, or from before December 30, 2026
        os.remove(STATE)
        print(f'Batch {st.get("batch")}: its note was not written by this job, so its results are not used; its posts are sent again.')
        return True
    b = TR.api(key, 'GET', f'/batches/{st["batch"]}')
    if b['status'] in ('validating', 'in_progress', 'finalizing'):
        print(f'Batch {st["batch"]}: {b["status"]} (submitted {st["submitted"]}).')
        return False
    if b['status'] != 'completed' or not b.get('output_file_id'):
        os.remove(STATE)
        print(f'Batch {st["batch"]} ended as {b["status"]} without results; its posts are sent again.')
        return True
    results = {}
    for line in TR.api(key, 'GET', f'/files/{b["output_file_id"]}/content', raw=True).decode().splitlines():
        if line.strip():
            x = json.loads(line)
            results[x['custom_id']] = x
    print(f'Collected batch {st["batch"]}: {len(results)} result(s) for {len(st["items"])} request(s).')   # read by the monthly API cost check
    posts = {p.id: p for p in q.load_all()[0]}
    for it in st['items']:
        res = results.get(it['id'])
        if not res or (res.get('response') or {}).get('status_code') != 200:
            print(f'No result for {", ".join(x["post"] for x in it["posts"])}; sent again next time.')
            continue
        body = res['response']['body']
        u = body.get('usage', {})
        cost = u.get('prompt_tokens', 0) / 1e6 * PRICE[0] + u.get('completion_tokens', 0) / 1e6 * PRICE[1]   # batch rate
        print(f'Review call for {len(it["posts"])} post(s): about ${cost:.3f} billed; usage {json.dumps(u, sort_keys=True)}')
        batch = []
        for x in it['posts']:
            p = posts.get(x['post'])
            if p is None or post_sha(p) != x['post_sha256']:
                print(f'Post changed or removed since it was sent: {x["post"]}; its new text is reviewed next.')
                continue
            if x.get('claims_sha256') not in (None, claims_sha(p)):   # a review of the old page says nothing about the new one
                print(f'The study page changed since it was sent: {x["post"]}; it is reviewed again against the new page.')
                continue
            batch.append(p)
        if batch:
            record(batch, body['choices'][0]['message']['content'], u, cost * len(batch) / len(it['posts']),
                   st['brief_sha256'], it['source_sent'])
    os.remove(STATE)
    return True


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--max', type=int, default=12)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--changed-since', help='git ref: review only posts whose folder changed since it (the PR base)')
    ap.add_argument('--batch', action='store_true', help='send through the Batch API (nightly; half price) instead of waiting')
    ap.add_argument('--collect', action='store_true', help='only collect this branch\'s finished batch, if any')
    ap.add_argument('--window', type=float, help='only posts scheduled within this many days (just-in-time review)')
    ap.add_argument('--out', help='write reviews to <dir>/<post id>/ instead of the post folder (posts already on main)')
    a = ap.parse_args(argv)
    global STATE
    if a.out:
        OUT[0] = os.path.abspath(a.out)
        os.makedirs(OUT[0], exist_ok=True)
        STATE = os.path.join(OUT[0], '_batch.json')
    sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'translate'))
    import review as TR   # the translation review's OpenAI call and model
    TR_MODEL[0] = ROUTE['model']
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    system = system_prompt()
    bsha = brief_sha()
    if a.collect or os.path.isfile(STATE):
        done = collect(TR, key) if not a.dry_run else False
        if a.collect:
            return 0
        if not done and a.batch:
            print('A post review batch is still pending on this branch; new posts go in the next batch.')
            return 0
    posts, _ = q.load_all()
    work = todo(posts)
    if a.window is not None:
        now = dt.datetime.now(dt.timezone.utc)
        later = [p for p in work if isinstance(p.scheduled, dt.datetime) and p.scheduled - now > dt.timedelta(days=a.window)]
        if later:
            print(f'{len(later)} post(s) scheduled more than {a.window:g} days ahead: reviewed once they are within the window.')
        # a slot more than two days past is sent or expired (publish.py); reviewing it now would buy nothing
        past = [p for p in work if isinstance(p.scheduled, dt.datetime) and now - p.scheduled > dt.timedelta(days=2)]
        work = [p for p in work if p not in later and p not in past]
    waiting = pending_posts()
    if waiting:   # a synchronous run never pays again for text already in a pending batch
        for p in [p for p in work if waiting.get(p.id) == post_sha(p)]:
            print(f'Not reviewed now: {p.id} is in the pending batch (collected within the hour).')
        work = [p for p in work if waiting.get(p.id) != post_sha(p)]
    if a.changed_since:
        import subprocess
        out = subprocess.run(['git', 'diff', '--name-only', f'{a.changed_since}...HEAD', '--', 'distribution/queue'],
                             cwd=q.ROOT, capture_output=True, text=True, check=True).stdout.split()
        changed = {f.split('/')[2] for f in out if f.count('/') >= 3}
        work = [p for p in work if p.id in changed]
    if not a.dry_run:
        work = [p for p in work if not reuse_review(p, bsha)]
    if not work:
        print('Nothing to review: every post has a review of its current text.')
        return 0
    # One call per source page (founder, Dec 11, 2026, to cut cost): the page text is sent once with every post that
    # draws on it, instead of once per post. The brief and the severity rules are unchanged.
    groups = {}
    for p in work[:a.max]:
        groups.setdefault(p.source or '', []).append(p)
    requests = []
    for src_url, group in groups.items():
        src = source_text(group[0])
        while group:
            batch, size = [], len(system.encode()) + len(src.encode()) + len(MULTI.encode())
            for p in list(group):
                t = post_text(p)
                if batch and size + len(t.encode()) > MAX_BYTES:
                    break
                batch.append((p, t)); size += len(t.encode()); group.remove(p)
            ids = ', '.join(p.id for p, _ in batch)
            if size > MAX_BYTES or a.dry_run or not key:
                why = 'too large' if size > MAX_BYTES else 'dry run' if a.dry_run else 'no key (secret OPENAI_TRANSLATION_KEY not set)'
                print(f'Not reviewed ({why}): {ids}, {size:,} bytes')
                continue
            user = (MULTI + '\n\n' + '\n\n'.join(f'===== POST {p.id} =====\n{t}' for p, t in batch) + '\n\n'
                    + (src or '(no published source text found for these posts)'))
            if a.batch:
                requests.append((batch, user, bool(src)))
                continue
            try:
                res = call(TR, key, system, user)
            except (OSError, http.client.HTTPException) as e:   # e.g. IncompleteRead: the call may be billed, but the run goes on
                print(f'Review call for {ids} failed ({type(e).__name__}); the next run reviews them again.')
                continue
            u = res.get('usage', {})
            cost = 2 * (u.get('prompt_tokens', 0) / 1e6 * PRICE[0] + u.get('completion_tokens', 0) / 1e6 * PRICE[1])   # PRICE is the batch rate; synchronous is about twice
            print(f'Review call for {len(batch)} post(s): about ${cost:.3f} billed; usage {json.dumps(u, sort_keys=True)}')   # read by the monthly API cost check
            record([p for p, _ in batch], res['choices'][0]['message']['content'], u, cost, bsha, bool(src))
    if a.batch and requests:
        submit_batch(TR, key, system, requests, bsha)
    if len(work) > a.max:
        print(f'{len(work) - a.max} more waiting for the next run.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
