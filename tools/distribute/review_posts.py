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
import argparse, datetime as dt, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q  # noqa: E402

BRIEF = os.path.join(HERE, 'brief-posts.md')
VOICE = os.path.join(q.ROOT, 'distribution', 'VOICE.md')
REVIEWED_KINDS = ('study', 'note', 'correction', 'video')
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
    """One synchronous chat completion with the translation review's model and key (that tool now uses the Batch API,
    which takes hours; a post review runs while the pull request waits)."""
    body = {'model': TR.MODEL, 'reasoning_effort': 'high', 'response_format': {'type': 'json_object'},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}
    return TR.api(key, 'POST', '/chat/completions', json.dumps(body, ensure_ascii=False).encode(),
                  {'Content-Type': 'application/json'})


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
    return s


def brief_sha():
    return hashlib.sha256(system_prompt().encode()).hexdigest()


def todo(posts):
    out = []
    for p in posts:
        if p.kind not in REVIEWED_KINDS or not (p.source or '').startswith(q.SITE):
            continue
        f = os.path.join(p.dir, 'review.json')
        if os.path.isfile(f):
            rec = json.load(open(f))
            if rec.get('post_sha256') == post_sha(p) and rec.get('brief_sha256') in (None, brief_sha()):
                continue
        out.append(p)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--max', type=int, default=12)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--changed-since', help='git ref: review only posts whose folder changed since it (the PR base)')
    a = ap.parse_args(argv)
    sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'translate'))
    import review as TR   # the translation review's OpenAI call and model
    key = os.environ.get('OPENAI_API_KEY', '').strip()
    system = system_prompt()
    brief_sha = hashlib.sha256(system.encode()).hexdigest()
    posts, _ = q.load_all()
    work = todo(posts)
    if a.changed_since:
        import subprocess
        out = subprocess.run(['git', 'diff', '--name-only', f'{a.changed_since}...HEAD', '--', 'distribution/queue'],
                             cwd=q.ROOT, capture_output=True, text=True, check=True).stdout.split()
        changed = {f.split('/')[2] for f in out if f.count('/') >= 3}
        work = [p for p in work if p.id in changed]
    if not work:
        print('Nothing to review: every post has a review of its current text.')
        return 0
    for p in work[:a.max]:
        src = source_text(p)
        user = post_text(p) + '\n\n' + (src or '(no published source text found for this post)')
        size = len(user.encode()) + len(system.encode())
        if size > MAX_BYTES or a.dry_run or not key:
            why = 'too large' if size > MAX_BYTES else 'dry run' if a.dry_run else 'no key (secret OPENAI_TRANSLATION_KEY not set)'
            print(f'Not reviewed ({why}): {p.id}, {size:,} bytes')
            continue
        res = call(TR, key, system, user)
        msg = res['choices'][0]['message']['content']
        u = res.get('usage', {})
        try:
            out = json.loads(msg)
        except ValueError:
            out = {'verdict': 'Reviewer did not return JSON; treated as blocking.',
                   'findings': [{'severity': 'critical', 'rule': 0, 'where': '', 'problem': 'unparseable review', 'fix': 'rerun'}]}
        findings = [{'id': f'F{i}', 'severity': str(f.get('severity', 'major')).lower(), 'rule': f.get('rule'),
                     'where': f.get('where', ''), 'problem': f.get('problem', ''), 'fix': f.get('fix', '')}
                    for i, f in enumerate(out.get('findings') or [], 1)]
        cost = 2 * (u.get('prompt_tokens', 0) / 1e6 * TR.PRICE[0] + u.get('completion_tokens', 0) / 1e6 * TR.PRICE[1])   # PRICE is the batch rate; synchronous is about twice
        rec = {'post': p.id, 'post_sha256': post_sha(p), 'reviewer': 'openai', 'model': TR.MODEL, 'date': dt.date.today().isoformat(),
               'brief_sha256': brief_sha, 'source_sent': bool(src), 'cost_usd': round(cost, 4), 'verdict': out.get('verdict', ''),
               'findings': findings, 'could_not_verify': out.get('could_not_verify') or [], 'responses': {}}
        json.dump(rec, open(os.path.join(p.dir, 'review.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        md = [f'# Outside review of {p.id}', '', f'Outside AI review against the published source and the ten editorial rules; '
              f'not peer review. {TR.MODEL}, {rec["date"]}, about ${cost:.2f}.', '', rec['verdict'], '', '## Findings', '']
        md += [f'- **{x["id"]}** ({x["severity"]}, rule {x["rule"]}, {x["where"]}): {x["problem"]}  \n  Fix: {x["fix"]}' for x in findings] or ['None.']
        open(os.path.join(p.dir, 'review.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        blocking = sum(x['severity'] == 'critical' for x in findings)
        print(f'Reviewed {p.id}: {len(findings)} finding(s), {blocking} critical (blocking), about ${cost:.2f}')
    if len(work) > a.max:
        print(f'{len(work) - a.max} more waiting for the next run.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
