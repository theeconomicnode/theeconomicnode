#!/usr/bin/env python3
"""
check.py: checks every post in distribution/queue/ against the playbook's rules and shows how each will look.

  python3 tools/distribute/check.py              check all posts; exit 1 if any has an error
  python3 tools/distribute/check.py --preview    also print each post as each platform will receive it

Runs on every pull request that touches the queue (.github/workflows/distribution-check.yml). Standard library only.
Passing this check does not approve a post: the founder's merge does.
"""
import datetime as dt, json, os, re, sys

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
# One rule for posts and a study's reused texts: tools/standalone_check.py ANSWER_OPENER.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from standalone_check import ANSWER_OPENER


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


# Founder, Dec 18, 2026 (new posting standard, PLAYBOOK section 7f): every post AND every thread part stands alone, since
# feeds and search show replies on their own. A part that opens by pointing back ("That estimate...", "We'd need...",
# "Yet across...") fails. Threads keep to 3 parts and parts to 2 numbers by default; both are warnings, because the
# founder allows a longer thread that genuinely adds value and a three-way comparison set out as a short list.
STANDARD_FROM = dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)
# Clear back-references fail: a connector, or a pronoun standing for something said earlier. "This/that/these/those
# <noun>" only warns, since "This study counted..." can name its subject.
# "So far ...", "Then-record ..." and a part that opens with its own question ("Which currencies ...? Mostly ...") name
# their subject, so they pass.
BACK_OPENER = re.compile(r"^\s*(?:yet|but|so(?!\s+far\b)|and|also|even so|then(?!-)|still|we'd|which(?![^.!?\n]*\?)|it|it's|its|they|"
                         r"(?:this|that|these|those)(?:'s|\s+(?:is|are|was|were|means|shows|estimate|figure|number|share)))\b", re.I)
SOFT_OPENER = re.compile(r"^\s*(?:this|that|these|those)\b", re.I)
DEFAULT_MAX_PARTS = 3
DEFAULT_MAX_NUMBERS = 2
_YEARS = re.compile(r"\b(?:19|20)\d\d(?:\s*(?:–|-|to)\s*(?:(?:19|20)?\d\d))?\b")
_FIGURE = re.compile(r"\d[\d,.]*")


_SCOPE = re.compile(r"\$\d[\d,.]*|\d[\d,.]*\s*(?:sats?|BTC|blocks?)\b|\d+\s*(?:of|in)\s+\d+|\b(?:one|two|three)\b")


def _numbers(line):
    """Result figures in a line: years, dollar and sat/BTC amounts that set the population, and "8 of 12" style counts
    are left out, so the count is of the results a reader has to hold in mind."""
    line = _SCOPE.sub('', re.sub(r'https?://\S+', '', _YEARS.sub('', line)))
    return len(_FIGURE.findall(line))


def check_context_free(post):
    """Writing standard (founder, Dec 19, 2026; distribution/WRITING-STANDARD.md): a post part must not say "did it" for an
    action it never names, and its first line must not state a present-tense rise, fall or cause as a general rule.
    Same demonstrable checks as tools/standalone_check.py for a study's reused texts; posts scheduled from Dec 19."""
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < STANDARD_FROM:
        return []
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    import standalone_check as sc
    out = []
    for platform in post.platforms:
        for i, part in enumerate(post.parts(platform), 1):
            t = part.get('text', '')
            m = sc.dangling_action(t)
            if m:
                out.append(f'standalone: {platform} part {i} says "{m.group(0)}" without naming the action; it must stand alone')
            first = t.strip().splitlines()[0] if t.strip() else ''
            if i == 1 and sc.RULE.match(first):
                out.append(f'standalone: the {platform} opening states a present-tense rule ("{first[:50]}"); say what happened in the period studied')
    return out


def check_parts_standalone(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < STANDARD_FROM:
        return [], []
    E, W = [], []
    for platform in post.platforms:
        if platform == 'youtube':
            continue
        parts = post.parts(platform)
        for i, part in enumerate(parts, 1):
            text = part.get('text', '')
            if BACK_OPENER.match(text):
                E.append(f'standalone: {platform} part {i} opens by pointing back ("{text[:30]}..."); every part must make '
                         'sense on its own: name its subject (PLAYBOOK 7f, founder Dec 18, 2026)')
            elif SOFT_OPENER.match(text):
                W.append(f'standalone: {platform} part {i} opens with "{text.split()[0]}"; check that it names its own subject '
                         '(PLAYBOOK 7f)')
            prose = [ln for ln in text.splitlines() if not ln.lstrip().startswith(('•', '-'))]
            n = sum(_numbers(ln) for ln in prose)
            if n > DEFAULT_MAX_NUMBERS:
                W.append(f'{platform} part {i}: {n} numbers outside a list; two per part is the default (PLAYBOOK 7f)')
        if len(parts) > DEFAULT_MAX_PARTS and post.kind != 'video':
            W.append(f'{platform}: {len(parts)} parts; 3 is the default (PLAYBOOK 7f): keep a longer thread only when '
                     'every extra part adds something a reader would miss')
    return E, W


# Social voice audit (founder approved all 13 rules, Dec 20, 2026; PLAYBOOK 7f rules 2, 4, 5 and 7, section 8). Twelve
# simulated newcomers, 48 reads per form: a first line that was an everyday comparison stopped 37, a bare finding sentence
# 4, a number first 11, "If you..." 13; a thread was read to its end by 4 of 48. Warnings only, for posts scheduled from
# Dec 22, 2026. FIRST_POST_TRIPS are the phrases those readers left at, in a first part.
VOICE_FROM = dt.datetime(2026, 12, 22, tzinfo=dt.timezone.utc)
FIRST_POST_TRIPS = pw.POST_FIRST_TRIPS   # one list, beside the page-top terms (tools/plain_words.py)
_RANGE = re.compile(r'\b[\d,.]+\s*(?:sats?|BTC)\s*(?:to|–|-)\s*(?:under\s*)?[\d,.]+\s*(?:sats?|BTC)', re.I)
_SENT = re.compile(r'(?<=[.!?])\s+')
_WEAK_OPENER = re.compile(r'^\s*(?:if you\b|we (?:checked|tested)\b)', re.I)
_LINK_ONLY_WORDS = 12


def _first_sentence(text):
    return _SENT.split(text.strip(), 1)[0] if text.strip() else ''


def _substantive(parts):
    """Parts that say something: a last part that is only the link line does not make a post a thread."""
    return [p for p in parts if len(re.sub(r'https?://\S+', '', p.get('text', '')).split()) > _LINK_ONLY_WORDS
            or 'http' not in p.get('text', '')]


_SATS = re.compile(r'\b\d[\d,.]*[\s-]*sats\b|\b\d[\d,.]*-sat\b', re.I)   # not "under $100 sat on a round figure"
VOICE_BLOCK_FROM = dt.datetime(2026, 12, 21, 16, tzinfo=dt.timezone.utc)


def voice_trips(post, always=False):
    """The costly phrases in the first part of a post slotted after VOICE_BLOCK_FROM, per platform (founder, December 21,
    2026: nothing goes out in the old voice, and the check blocks instead of warning). check.py makes them an ERROR for
    a post listed in distribution/voice-released.txt, so an id cannot be released while its first part still uses one;
    publish.py refuses to send such a post whatever the list says. An amount in sats counts as one."""
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if post.kind not in ('study', 'video') or (not always and (when is None or when < VOICE_BLOCK_FROM)):
        return []
    out = []
    for platform in post.platforms:
        parts = post.parts(platform)
        text = parts[0].get('text', '') if parts else ''
        if platform == 'youtube':            # a description: only its opening lines show under the video
            text = '\n'.join(text.split('\n\n')[:2])
        low = text.lower()
        hits = [t for t in FIRST_POST_TRIPS if t in low]
        hits += ['an amount in sats'] if _SATS.search(text) else []
        hits += ['a range of amounts'] if _RANGE.search(text) and 'an amount in sats' not in hits else []
        for h in hits:
            if h not in out:
                out.append(h)
    return out


def media_mismatch(post):
    """Why a video post must not be sent, or '' (founder, December 21, 2026: no video, Short or reel goes public unless it
    matches the live page): its study's clip data (distribution/media/<slug>.toml) no longer matches the published page
    word for word, so the video was made from text the page has since dropped."""
    if post.kind != 'video' and not post.data.get('video'):
        return ''
    m = re.match(re.escape(q.SITE) + r'/research/([^/]+)/?', post.source or '')
    if not m:   # a video with no source at all is not a study video (the publisher's own tests); any other source holds
        return 'its source is not a study page, so the video cannot be matched to one' if post.source else ''
    E, N = check_media()
    hit = [x for x in E + N if x.startswith(f'distribution/media/{m.group(1)}.toml')]
    return hit[0] if hit else ''


def released_ids():
    path = os.path.join(os.path.dirname(q.QUEUE), 'voice-released.txt')
    if not os.path.exists(path):
        return set()
    return {l.strip() for l in open(path) if l.strip() and not l.startswith('#')}


def warn_social_voice(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < VOICE_FROM or post.kind == 'video':
        return []
    W = []
    for platform in post.platforms:
        if platform == 'youtube':
            continue
        parts = post.parts(platform)
        if not parts:
            continue
        text = parts[0].get('text', '')
        first = _first_sentence(text)
        if _numbers(first):
            W.append(f'{platform}: the first sentence carries a number ("{first[:50]}"); open with an everyday comparison or '
                     'an expectation and its turn, and bring the one number in sentence two or three (PLAYBOOK 7f rules 2 and 4)')
        if _WEAK_OPENER.match(first):
            W.append(f'{platform}: opens with "{" ".join(first.split()[:2])}"; "If you" and "We checked" first lines lost '
                     'readers: keep "we looked" for sentence two or three (PLAYBOOK 7f rule 2)')
        low = text.lower()
        hits = [t for t in FIRST_POST_TRIPS if t in low] + (['a range of amounts'] if _RANGE.search(text) else [])
        if hits:
            W.append(f'{platform}: first part uses {", ".join(repr(h) for h in hits)}, where simulated readers left; say it in '
                     'everyday words or keep it for the study page (PLAYBOOK 7f rule 2)')
        if len(_substantive(parts)) > 1 and post.labels.get('slot') != 'launch':
            W.append(f'{platform}: a thread outside a launch; one post is the default, with the finding and its limit in it '
                     '(PLAYBOOK 7f rule 5)')
    seen = set()
    return [w for w in W if not (w.split(': ', 1)[1] in seen or seen.add(w.split(': ', 1)[1]))]


# Founder, Dec 16, 2026: Grade 8 is a GUIDE for posts, not a rule, so this only warns. Flesch-Kincaid grade on the
# longest platform text, links removed. Long sentences are the usual cause: split them. No examples needed in short posts.
GRADE_GUIDE = 6.0   # founder, Dec 17, 2026: social posts simpler than pages (guide, warning only)
# A guide that warns on nearly every post is not read (Dec 19 audit: 20 of 23 posts). Warn only when a post is well above
# the guide, and count each list line as its own sentence (a three-line list is not one 30-word sentence).
GRADE_WARN_MARGIN = 2.0


def _syllables(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if len(w) <= 3:
        return 1 if w else 0
    w = re.sub(r'^y', '', re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', w))
    return max(1, len(re.findall(r'[aeiouy]{1,2}', w)))


def reading_grade(text):
    text = re.sub(r'https?://\S+|#\w+', '', text)
    sents = [s for s in re.split(r'(?<=[.!?])\s+|\n{2,}|\n(?=\s*[•-])|(?<=:)\n', text) if re.search(r'[A-Za-z]', s)]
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
    return [f'reading grade {g:.1f} ({pl}) is well above the Grade {GRADE_GUIDE:.0f} guide for social posts; shorter sentences and plainer '
            'words help'] if g > GRADE_GUIDE + GRADE_WARN_MARGIN else []


def check_plain(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < PLAIN_FROM:
        return []
    out, seen = [], set()
    for platform in post.platforms:
        for part in post.parts(platform):
            text = re.sub(r'https?://\S+', '', part.get('text', ''))   # a study's link may hold a term (confirmation-bunching) the reader never sees as text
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


def check_media(media_dir=None):
    """(errors, notes) for distribution/media/<slug>.toml clip data (founder, Dec 19, 2026, audit item 6): valid TOML
    and a study that exists (errors), and every video caption and Shorts line word for word on the study's page, every
    chart a published chart of it: an error while the study is upcoming, a note once launched (pages rewritten since
    their launch no longer match older clip data; fix it before the clip is used again)."""
    import bank as _bank
    media_dir = media_dir or q.MEDIA_DIR
    E, N = [], []
    for name in sorted(os.listdir(media_dir)) if os.path.isdir(media_dir) else []:
        if not name.endswith('.toml'): continue
        slug = name[:-5]; sd = os.path.join(q.ROOT, 'studies', slug)
        if not os.path.isfile(os.path.join(sd, 'study.json')):
            E.append(f'distribution/media/{name}: no study {slug}'); continue
        try:
            import tomllib
            with open(os.path.join(media_dir, name), 'rb') as fh: tomllib.load(fh)
        except tomllib.TOMLDecodeError as e:
            E.append(f'distribution/media/{name}: not valid TOML: {e}'); continue
        try:
            import package as P, json as _j
            with open(os.path.join(sd, 'study.json'), encoding='utf-8') as fh:
                st = q.with_media(_j.load(fh))
            if not os.path.isfile(os.path.join(sd, 'index.html')): continue
            text = P.page_text(sd)
            if st.get('video'): P.video_slides(st, sd, text)
            if st.get('shorts'):
                sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
                import shorts as SH
                sj, page = SH.load(sd); SH.scripts(sj, page, SH.angles_of(slug))
        except SystemExit as e:
            (E if _bank.upcoming(slug) else N).append(f'distribution/media/{name}: {e}')
    return E, N


def check_manifests(queue=None):
    """(errors, notes) for each launch's package manifest (package.py MANIFEST; founder, Dec 19, 2026, release-process
    audit item 7). A malformed manifest, or a skipped asset without its reason, is an error. A missing asset is listed
    on every run until a follow-up completes it or the owner records it as skipped with the reason."""
    import tomllib
    queue = queue or q.QUEUE
    E, N = [], []
    for name in sorted(os.listdir(queue)) if os.path.isdir(queue) else []:
        path = os.path.join(queue, name, 'package.toml')
        if not os.path.isfile(path):
            continue
        try:
            with open(path, 'rb') as f:
                m = tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            E.append(f'{name}/package.toml: not valid TOML: {e}')
            continue
        for a in m.get('asset', []):
            st, note, an = a.get('status'), str(a.get('note', '')).strip(), a.get('name', '?')
            if st not in ('completed', 'skipped', 'missing'):
                E.append(f'{name}/package.toml: {an}: status must be completed, skipped or missing')
            elif st == 'skipped' and not note:
                E.append(f'{name}/package.toml: {an} is skipped without a reason; say why in note')
            elif st == 'missing':
                N.append(f'{m.get("slug", name)}: {an} is MISSING ({note or "no note"}); complete it in a follow-up pull '
                         'request, or record it as skipped with the reason')
    return E, N


def _unread(post):
    """Texts of the post (every platform part, and its video captions) with no passing newcomer reading for their current wording."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reader_sim')); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import short_items as si, comprehension_gate as cg
    recs, out, seen = cg.load_records(), [], set()
    texts = [('post', pt.get('text')) for pl in post.platforms for pt in post.parts(pl)]
    vj = os.path.join(q.QUEUE, post.id, 'video.json')
    if os.path.isfile(vj):
        d = json.load(open(vj, encoding='utf-8')); texts += [('media_text', t) for t in [d.get('title')] + [s.get('caption') for s in d.get('slides') or []]]
    for kind, t in texts:
        c = si.post_text(t)
        if len(c) < 3 or (kind, si.sha(c)) in seen: continue
        seen.add((kind, si.sha(c)))
        if not cg.record_ok(recs.get(si.sha(c)), kind): out.append(c[:70])
    return out


def comprehension_block(post):
    """Founder, Dec 21, 2026: a post or video cannot be released for sending until six simulated newcomers have read its words."""
    u = _unread(post)
    return [f'released for sending, but {len(u)} text(s) have no passing newcomer reading (tools/comprehension_gate.py; reader_sim/NEWCOMER-WRITING.md): ' + '; '.join(u[:3])] if u else []


def bank_floor_block(post):
    """A supporting (content bank) post is optional, so it needs more than "nobody misread it": at least bank.READER_FLOOR of
    its 6 newcomers must have said each text back. One below that is dropped (moved to distribution/held/), not rewritten
    (founder, Dec 30, 2026). Launches, discovery posts, videos and page texts keep their own standards."""
    import bank
    if not bank.is_bank_post(post):
        return []
    low = [(t, n) for t, n in ((pt.get('text'), bank.readers_ok(pt.get('text'))) for pl in post.platforms for pt in post.parts(pl))
           if n is not None and n < bank.READER_FLOOR]
    return ([f'supporting post misread, or said back by fewer than {bank.READER_FLOOR} of 6 newcomers: drop it (git mv to distribution/held/ '
             'with a HELD.md), do not rewrite it; an empty slot is better (PLAYBOOK 7d)'] if low else [])


def limits_short_block(post):
    """A queued limits Short whose study did not ask for one (founder, Dec 30, 2026: opt-in)."""
    m = re.match(r'\d{4}-\d{2}-\d{2}-(.+)-short-limits(?:-v\d+)?$', post.id)
    if not m or q.limits_short(m.group(1)):
        return []
    return [f'a limits Short is opt-in: set limits_short = true in distribution/media/{m.group(1)}.toml, or git mv this post to distribution/held/']


def comprehension_warn(post):
    u = _unread(post)
    return [f'cannot be released: {len(u)} text(s) have no passing newcomer reading yet'] if u else []


# Founder, December 26, 2026 (decision card: "Add a short format label"): two videos of one study with the same title
# looked like one video uploaded twice. From this date a video's title must differ from every other video's title on
# each platform they share (package.py VIDEO_LABELS). Videos scheduled before the rule are left as they went out.
VIDEO_TITLE_RULE_FROM = dt.datetime(2026, 12, 27, tzinfo=dt.timezone.utc)


def same_video_title(post, posts):
    v = post.data.get('video') or {}
    if not v.get('title') or not isinstance(post.scheduled, dt.datetime) or post.scheduled.tzinfo is None or post.scheduled < VIDEO_TITLE_RULE_FROM:
        return []
    twins = sorted(o.id for o in posts if o.id != post.id and (o.data.get('video') or {}).get('title') == v['title']
                   and set(o.platforms) & set(post.platforms))
    return ([f'video title "{v["title"][:60]}" is also the title of {twins[0]} on the same platform: give each video of a '
             f'study its own format label (package.py VIDEO_LABELS; PLAYBOOK 12b)'] if twins else [])


# Founder, December 28, 2026 ("no text only", after text-only posts sat between graphic posts on the X profile): every post
# carries a graphic on every platform it goes to. The first part of each platform's text holds the picture (a link-only
# second part is fine); a video post's video is its graphic. Posts already sent are left as they are.
NO_TEXT_ONLY_FROM = dt.datetime(2026, 12, 29, tzinfo=dt.timezone.utc)


def text_only(post):
    if post.kind == 'test' or not isinstance(post.scheduled, dt.datetime) or post.scheduled.tzinfo is None or post.scheduled < NO_TEXT_ONLY_FROM:
        return []
    if (post.data.get('video') or {}).get('file'):
        return []
    bare = sorted(pl for pl in post.platforms if not ((post.parts(pl) or [{}])[0].get('images')))
    return ([f'no graphic on {", ".join(bare)}: every post carries a picture in its first part on every platform (the finding as '
             f'a picture, or the study\'s chart; founder, December 28, 2026: "no text only"; PLAYBOOK "Graphics")'] if bare else [])


# Founder, Dec 31, 2026: a card's bold line is the study's most interesting finding in plain words (never a vague
# hedge such as "A few extra ... sat on round numbers", never the study name), and new text says "blockchain" where it
# said "record". Errors for posts from Jan 1, 2027 (founder Dec 31: fix, not warn; the unsent posts were fixed the same day).
HEADLINE_FROM = dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc)
VAGUE_HEADLINE = re.compile(r'^\s*(a few|a handful|some|several|a little|slightly|a bit)\b', re.I)
_LARGE_TYPE = re.compile(r'(?:In large type:|Picture card from The Economic Node\.)\s*([^.]*(?:\.\d[^.]*)*)')
RECORD_WORDS = re.compile(r"\b(bitcoin's record|the public record|public record|the record (?:shows|can't|cannot|says|keeps)|bitcoin record)\b", re.I)


def headline_and_words(post):
    when = post.scheduled if isinstance(post.scheduled, dt.datetime) else None
    if when is None or when < HEADLINE_FROM or post.kind == 'video':
        return []
    W = []
    for platform in post.platforms:
        for part in post.parts(platform):
            for im in part.get('images') or []:
                m = _LARGE_TYPE.search(im.get('alt') or '')
                head = (m.group(1) if m else '').strip()
                if head and VAGUE_HEADLINE.match(head) and not re.search(r'\d', head):
                    W.append(f'{platform}: the card headline "{head[:60]}" is a vague hedge with no figure; the bold line is the '
                             "study's most interesting finding in plain words (NEWCOMER-WRITING.md, headlines)")
            text = part.get('text', '')
            if RECORD_WORDS.search(text):
                W.append(f'{platform}: says "record" where new text says "blockchain" (founder, Dec 31, 2026; NEWCOMER-WRITING.md)')
    seen = set()
    return [w for w in W if not (w.split(': ', 1)[1] in seen or seen.add(w.split(': ', 1)[1]))]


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
    released = released_ids()
    for post in posts:
        E, W = q.check_post(post, published)
        E2, W2 = check_parts_standalone(post)
        E += check_plain(post) + check_standalone(post) + check_context_free(post) + E2
        W += warn_grade(post) + warn_repeat_chart(post, posts) + W2 + warn_social_voice(post)
        E += headline_and_words(post)
        trips = voice_trips(post)
        if trips and post.id in released:
            E.append('released for sending, but its first part uses ' + ', '.join(repr(t) for t in trips) + ': rewrite it in '
                     'everyday words (PLAYBOOK 7f rule 2) or take its id out of distribution/voice-released.txt')
        unsent = isinstance(post.scheduled, dt.datetime) and post.scheduled > dt.datetime.now(dt.timezone.utc)   # a sent post cannot be unsent
        E += comprehension_block(post) if unsent and post.id in released else []
        W += comprehension_warn(post) if unsent and post.id not in released else []
        E += bank_floor_block(post) + limits_short_block(post) if unsent else []
        mm = media_mismatch(post) if isinstance(post.scheduled, dt.datetime) and post.scheduled >= VOICE_BLOCK_FROM else ''
        _alt = (post.data.get('video') or {}).get('alt', '')
        if unsent and _alt and not _alt.rstrip().endswith(('.', '!', '?', '"', '\u201d', ')')):
            E.append('video alt text is cut off mid-sentence (ends "' + _alt[-25:] + '"); shorten it, do not slice it')
        if mm and post.id in released:
            E.append('released for sending, but its video no longer matches the live page: ' + mm)
        elif mm:
            W.append('cannot be released: its video no longer matches the live page; rebuild it first')
        if trips and post.id in released:
            pass
        elif trips:
            W.append('old voice, cannot be released: its first part uses ' + ', '.join(repr(t) for t in trips))
        E += same_video_title(post, posts)
        E += text_only(post)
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
    mE, mN = check_manifests()
    dE, dN = check_media(); mE += dE
    for n in dN:
        print(f'MEDIA {n}')
    for n in mN:
        print(f'PACKAGE {n}')
    for e in mE + q.check_slots(posts) + q.check_releases() + check_narrated(posts, published) + retract.check():
        print(f'ERROR {e}')
        bad = True
    print(f'\n{len(posts)} post(s) checked: {"FAILED" if bad else "passed"}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
