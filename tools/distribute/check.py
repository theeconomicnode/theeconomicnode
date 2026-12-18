#!/usr/bin/env python3
"""
check.py: checks every post in distribution/queue/ against the playbook's rules and shows how each will look.

  python3 tools/distribute/check.py              check all posts; exit 1 if any has an error
  python3 tools/distribute/check.py --preview    also print each post as each platform will receive it

Runs on every pull request that touches the queue (.github/workflows/distribution-check.yml). Standard library only.
Passing this check does not approve a post: the founder's merge does.
"""
import datetime as dt, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import plain_words as pw

# Founder, December 16, 2026: every social post meets the reading standard (a reader who knows only what bitcoin is can
# repeat it; any jargon is explained where it appears). Same term list as the page top (tools/plain_words.py). A term is
# allowed when an explanation in brackets follows it straight away, e.g. "fee rate (the fee per unit of block space)".
# Posts scheduled before the rule were already sent and are not checked.
PLAIN_FROM = dt.datetime(2026, 12, 17, tzinfo=dt.timezone.utc)
PLAIN_RE = getattr(pw, 'PAGE_TOP_RE', pw.PLAIN_TOP_RE)


# Founder, Dec 16, 2026: every post stands on its own. A post (or a thread's first part) never opens by answering a
# question the reader can't see ("Yes, strongly: ...", "Small coins, yes: ...", "Partly: ..."), the page's short answer.
ANSWER_OPENER = re.compile(r"^\s*(?:(?:yes|no|partly|mostly|not really|not clearly|somewhat|largely|only partly)\b[^.?!\n]{0,25}?[,:;.]"
                           r"|[^.?!\n]{0,40}?,\s*(?:yes|no)\s*[:;,])", re.I)


def check_standalone(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < PLAIN_FROM:
        return []
    out = []
    for platform in post.platforms:
        parts = post.parts(platform)
        if parts and ANSWER_OPENER.match(parts[0].get('text', '')):
            out.append(f'standalone: the {platform} text opens by answering a question the reader never sees '
                       f'("{parts[0]["text"][:40]}..."); open with the plain finding, or ask the question first')
    return out


# Founder, Dec 16, 2026: Grade 8 is a GUIDE for posts, not a rule, so this only warns. Flesch-Kincaid grade on the
# longest platform text, links removed. Long sentences are the usual cause: split them. No examples needed in short posts.
GRADE_GUIDE = 6.0   # founder, Dec 17, 2026: social posts simpler than pages (guide, warning only)


def _syllables(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if len(w) <= 3:
        return 1 if w else 0
    w = re.sub(r'^y', '', re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', w))
    return max(1, len(re.findall(r'[aeiouy]{1,2}', w)))


def reading_grade(text):
    text = re.sub(r'https?://\S+|#\w+', '', text)
    sents = [s for s in re.split(r'(?<=[.!?])\s+|\n{2,}', text) if re.search(r'[A-Za-z]', s)]
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*|\d[\d,.%]*", text)
    if not words:
        return 0.0
    syl = sum(_syllables(w) if w[0].isalpha() else 2 for w in words)
    return 0.39 * len(words) / max(1, len(sents)) + 11.8 * syl / len(words) - 15.59


def warn_grade(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < PLAIN_FROM:
        return []
    texts = {pl: ' '.join(p.get('text', '') for p in post.parts(pl)) for pl in post.platforms}
    if not texts:
        return []
    pl, text = max(texts.items(), key=lambda kv: len(kv[1]))
    g = reading_grade(text)
    return [f'reading grade {g:.1f} ({pl}) is above the Grade {GRADE_GUIDE:.0f} guide for social posts; shorter sentences and plainer '
            'words help'] if g > GRADE_GUIDE else []


def check_plain(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < PLAIN_FROM:
        return []
    out, seen = [], set()
    for platform in post.platforms:
        for part in post.parts(platform):
            text = part.get('text', '')
            for m in PLAIN_RE.finditer(text):
                term = m.group(0).lower()
                if text[m.end():m.end() + 2] == ' (' or term in seen:
                    continue
                seen.add(term)
                out.append(f'plain language: "{m.group(0)}" ({platform}) is jargon a newcomer can\'t read; say it plainly '
                           'or explain it in brackets right after it (PLAYBOOK 7c, founder rule Dec 16, 2026)')
    return out


def check_narrated(posts, published):
    """Every published study whose narration has a video needs its narrated YouTube post (package.py step 4). #16, #9 and
    #20 were packaged without it (Dec 2026) and their videos never reached YouTube."""
    media = os.path.join(q.ROOT, 'media')
    have = {p.id for p in posts if p.id.endswith('-narrated')}
    held = os.path.join(q.ROOT, 'distribution', 'held')  # held on purpose (e.g. waiting for the page's new voice) still counts
    have |= {d for d in (os.listdir(held) if os.path.isdir(held) else []) if d.endswith('-narrated')}
    out = []
    for slug in sorted(published):
        eps = [d for d in os.listdir(media) if d.startswith(slug + '-v')] if os.path.isdir(media) else []
        if eps and not any(i.endswith(f'-{slug}-narrated') for i in have):
            out.append(f'{slug}: its narrated video (media/{eps[-1]}/) has no YouTube post; run tools/distribute/package.py '
                       'without --no-media, or queue <date>-<slug>-narrated')
    return out


def warn_repeat_chart(posts, all_posts):
    """Founder Dec 18 2026: the same chart must not appear in a video and in a text post of the same study within 48 hours
    (it looks repetitive in the feed). Warns on the video; fix by picking other charts for the video."""
    import json
    W = []
    post_ids = {}
    if posts.kind != 'video' or not isinstance(posts.scheduled, dt.datetime) or posts.scheduled.date().isoformat() < '2026-12-18':
        return W
    vj = os.path.join(posts.dir, 'video.json')
    if not os.path.isfile(vj):
        return W
    spec = json.load(open(vj))
    mine = {os.path.splitext(os.path.basename(x))[0] for x in [spec.get('cover')] + [sl.get('image') for sl in spec.get('slides', [])] if x}
    for o in all_posts:
        if o is posts or o.source != posts.source or o.kind == 'video' or not isinstance(o.scheduled, dt.datetime):
            continue
        if abs((o.scheduled - posts.scheduled).total_seconds()) > 48 * 3600:
            continue
        theirs = {os.path.splitext(i.get('file', ''))[0] for pt in o.parts('bluesky') for i in pt.get('images', [])}
        if mine & theirs:
            W.append(f'chart repeat: {sorted(mine & theirs)} is in this video and in {o.id} within 48 h; use other charts for the video')
    return W


def main(argv):
    preview = '--preview' in argv
    posts, errors = q.load_all()
    published = q.published_slugs()
    ids, bad = set(), bool(errors)
    for e in errors:
        print(f'ERROR {e}')
    if os.path.isfile(os.path.join(q.QUEUE, '_review_batch.json')):
        # a paid nightly batch of post reviews: merging before it is collected would lose it (the collector reads open
        # pull requests only)
        print('ERROR a post review batch is pending (distribution/queue/_review_batch.json); the review workflow collects it '
              'within the hour. Merge after that.')
        bad = True
    for post in posts:
        E, W = q.check_post(post, published)
        E += check_plain(post) + check_standalone(post)
        W += warn_grade(post) + warn_repeat_chart(post, posts)
        if post.id in ids:
            E.append('duplicate id')
        ids.add(post.id)
        when = post.scheduled.isoformat() if isinstance(post.scheduled, dt.datetime) else '?'
        print(f'\n== {post.id}  ({post.kind}, {when}, {", ".join(post.platforms)})')
        for e in E:
            print(f'  ERROR {e}')
        for w in W:
            print(f'  warn  {w}')
        if not E and not W:
            print('  ok')
        bad |= bool(E)
        if preview and not E:
            for platform in post.platforms:
                print(f'\n  --- {platform} ---')
                for i, part in enumerate(post.parts(platform), 1):
                    n = q.text_length(platform, part.get('text', ''))
                    print(f'  [{i}/{len(post.parts(platform))}] {n}/{q.LIMITS[platform]}')
                    for line in part.get('text', '').splitlines():
                        print(f'    {line}')
                    for img in part.get('images', []):
                        if platform != 'x':
                            print(f'    [image {img["file"]}] alt: {img.get("alt", "")}')
    import retract
    for e in q.check_slots(posts) + q.check_releases() + check_narrated(posts, published) + retract.check():
        print(f'ERROR {e}')
        bad = True
    print(f'\n{len(posts)} post(s) checked: {"FAILED" if bad else "passed"}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
