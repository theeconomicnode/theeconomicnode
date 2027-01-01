#!/usr/bin/env python3
"""
bank.py: each study's content bank of supporting posts (founder standard "Study-to-Social Content Agent", December 10,
2026; PLAYBOOK.md section 7d).

  python3 tools/distribute/bank.py check [distribution/bank/<slug>.toml ...]   validate banks (all when none given)
  python3 tools/distribute/bank.py queue distribution/bank/<slug>.toml         queue the bank's "initial" posts
  python3 tools/distribute/bank.py release [--count 1] [--after YYYY-MM-DD]    queue the next reserve posts (rolling queue)
  python3 tools/distribute/bank.py fill [--days 14]                           one reserve post on every free day ahead
  python3 tools/distribute/bank.py plan                                        show every bank: queued, sent, reserve

A study's announcement is its launch thread (package.py). The bank holds up to seven distinct supporting posts, each
one finding, comparison, change, method point, limit or implication that stands on its own, written for curious
general readers in natural language (not copied sentences), with a graphic where it helps. Three or four are marked
"initial" and go out on free publication days after the launch; the rest are "reserve" and are released later, a few at
a time, between launches (`release`, run by package.py for each new study and by any agent filling a quiet week).

Integrity is enforced here and in check.py, not left to style:
  - every figure in a post's text or graphic must appear on the published page (numbers check);
  - every post carries a claim table pointing at the page;
  - no post may repeat the announcement or another post of the bank (word-overlap check);
  - graphics are published charts (rendered to PNG) or cards built only from figures on the page;
  - the outside AI review (review_posts.py) runs on each queued post, and the merge of the pull request that adds the
    bank (or releases from it) is the approval, as for any post.

Bank file (TOML): slug, and one [[post]] per candidate:
  id (short, unique), type (one of TYPES), priority (essential|high|optional), status (initial|reserve),
  text (Bluesky/Nostr, ends with the link; or link_part = true and no link in the text: the link goes in a second part),
  x_text (optional; X without the link, X is text only),
  reshare_of (optional): the bank post id, "announcement" or "discovery" this post gives a second life to (reshare.py
  picks the post; the new text is written afresh, says something the first did not, and carries a chart; status reserve)
  graphic: chart = "<file in outputs/>" or card = {card.py chart spec}; or use = "announcement" / "discovery" when the
  launch thread or the data-discovery post already carries the candidate (recorded, never queued twice)

Optional [announcement] (the standard for new studies): the launch thread, at most three posts, each [[announcement.part]]
with text (Bluesky/Nostr; the last ends with the link), x_text (without the link) and chart or card; [[announcement.claims]]., alt (for a card), [[post.claims]] claim/support.
"""
import argparse, datetime as dt, json, os, re, shutil, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q  # noqa: E402
import hooks as H  # noqa: E402

BANK = os.path.join(q.ROOT, 'distribution', 'bank')
TYPES = {   # founder's content types -> post angle label
    'main-finding': 'finding', 'secondary-finding': 'secondary', 'historical-change': 'change',
    'unexpected': 'surprise', 'method': 'method', 'limitation': 'limits', 'implication': 'implication',
    'cross-study': 'cross-study', 'open-question': 'next-question',
    'myth-vs-data': 'myth'}   # a common claim, stated as a claim, answered by one published chart (PLAYBOOK 7d)
# Founder, Dec 18, 2026 (PLAYBOOK 7f): a caveat or counting rule supports a finding post; it is no longer a post of its
# own. Bank posts of these types stay in the file as notes for writers, but are never queued.
NOT_STANDALONE = ('method', 'limitation')
RESHARE_FROM = ('announcement', 'discovery')   # besides bank post ids, what reshare_of may name
PRIORITIES = ('essential', 'high', 'optional')
MAX_POSTS, MAX_INITIAL = 7, 4   # ceilings only (founder, Dec 30, 2026): an empty slot is better than a weak post
READER_FLOOR = 3      # a supporting post goes out only when at least 3 of its 6 newcomers said it back (Dec 30, 2026)
GAP_DAYS = 2          # suggested spacing between a study's supporting posts
SIMILAR = 0.5         # word-overlap (Jaccard) above which two posts count as the same post rewritten
POST_TIME = q.DAILY_POST_TIME        # New York time (4 PM daily post, founder Dec 18, 2026)
FILL_TODAY_BEFORE = dt.time(13, 40)  # New York time: a post filled for today needs its review and merge before POST_TIME
CARRIED = ('announcement', 'discovery')   # candidates another post of the package already carries
NUM = re.compile(r'(?<![\w.])\$?\d[\d,]*(?:\.\d+)?%?')
STOP = set('a an the of in and or to is are was were be been that this it its as at by for on with from than not no but '
           'we our they them their there what which who how why do does did can could would will about into more most '
           'much less very so if when then also only just one two all any each other some such'.split())


def load(path):
    with open(path, 'rb') as f:
        b = tomllib.load(f)
    b['_path'] = path
    return b


def all_banks():
    return [load(os.path.join(BANK, f)) for f in sorted(os.listdir(BANK)) if f.endswith('.toml')] if os.path.isdir(BANK) else []


def study_dir(slug):
    return os.path.join(q.ROOT, 'studies', slug)


def page_text(slug):
    import package as P
    return P.page_text(study_dir(slug))


def norm_num(s):
    return s.replace('$', '').replace(',', '').rstrip('%').rstrip('.')


def numbers(text):
    """Figures in a text: amounts, percentages, years. Small counting words written as digits (1-9) are left out."""
    out = []
    for m in NUM.findall(text):
        n = norm_num(m)
        if n and not (n.isdigit() and int(n) < 10 and '%' not in m):
            out.append(m)
    return out


def missing_numbers(text, page):
    have = {norm_num(m) for m in NUM.findall(page)}
    return sorted({m for m in numbers(text) if norm_num(m) not in have})


def words(text):
    text = re.sub(r'https?://\S+', ' ', text.lower())
    return {w for w in re.findall(r"[a-z][a-z'-]+", text) if w not in STOP and len(w) > 2}


def overlap(a, b):
    A, B = words(a), words(b)
    return len(A & B) / len(A | B) if A and B else 0.0


def announcement(slug):
    posts, _ = q.load_all()
    th = sorted((p for p in posts if p.id.endswith(f'-{slug}-thread')), key=lambda p: p.id)
    return '\n'.join(part.get('text', '') for part in th[-1].data.get('parts', [])) if th else ''


# Founder, Dec 19, 2026 (release-process audit, items 1 and 5): a bank is written before its study's release, and the
# writing rules can change after that. Two checks keep it current. (1) Every post a bank can queue, and every part of its
# announcement, gets the same text rules as a queued post (tools/distribute/check.py: plain words, standalone openers,
# context-free parts, present-tense rules, banned and evidence-boundary wording), so a stale bank fails on the release
# pull request, not on release morning. (2) A bank for a study not yet released carries `standard = "<hash>"`, the hash of
# the writing rules it was last read against (STANDARD_FILES). When any of them changes, the stamp no longer matches and
# the bank must be re-read against the new rules and restamped: `python3 tools/distribute/bank.py stamp <bank>`.
STANDARD_FILES = ('distribution/WRITING-STANDARD.md', 'distribution/VOICE.md', 'distribution/EVIDENCE-WORDS.md',
                  'distribution/PLAYBOOK.md#3-7')   # PLAYBOOK: sections 3 to 7f only (what a post may say, voice, formats)


def standard_hash(root=None):
    """Short hash of the writing rules a bank is checked against (STANDARD_FILES)."""
    import hashlib
    root = root or q.ROOT
    h = hashlib.sha256()
    for spec in STANDARD_FILES:
        path, _, sect = spec.partition('#')
        try:
            with open(os.path.join(root, path), encoding='utf-8') as f:
                text = f.read()
        except OSError:
            text = ''
        if sect:
            m = re.search(r'^## 3\. .*?(?=^## 8\. )', text, re.S | re.M)
            text = m.group(0) if m else text
        h.update(path.encode() + b'\0' + text.encode() + b'\0')
    return h.hexdigest()[:12]


def upcoming(slug, today=None):
    """True until the study's launch is packaged: its release day is still ahead, or it is today and package.py has not
    queued the launch thread yet."""
    today = today or dt.date.today()
    try:
        with open(os.path.join(study_dir(slug), 'study.json'), encoding='utf-8') as f:
            d = dt.date.fromisoformat(json.load(f).get('date'))
    except OSError:
        return False
    except (ValueError, TypeError):
        return True   # no valid date yet (not booked): the launch is ahead
    if d != today:
        return d > today
    return not os.path.isdir(os.path.join(q.QUEUE, f'{d}-{slug}-thread'))


class _Draft:
    """A bank post or announcement shaped like a queued post, so check.py's text rules apply to it unchanged."""
    def __init__(self, pid, bluesky_parts, x_parts, kind='study'):
        self.id, self.kind = pid, kind
        self.scheduled = dt.datetime.now(dt.timezone.utc)
        self._p = {'bluesky': [{'text': t} for t in bluesky_parts], 'x': [{'text': t} for t in x_parts]}
        self.platforms = [k for k, v in self._p.items() if v]

    def parts(self, platform):
        return self._p.get(platform, [])


def text_rules(pid, bluesky_parts, x_parts, alts=()):
    """(errors, warnings) of check.py's post text rules for one bank post or the announcement, plus postqueue's content
    rules (banned, caution and evidence-boundary wording; addresses, keys, IPs) on the texts and the graphics' alt text."""
    import check as C
    d = _Draft(pid, [t for t in bluesky_parts if t.strip()], [t for t in x_parts if t.strip()])
    E2, W2 = C.check_parts_standalone(d)
    E = C.check_plain(d) + C.check_standalone(d) + C.check_context_free(d) + E2
    W = C.warn_grade(d) + W2
    seen = set()
    for t in list(bluesky_parts) + list(x_parts) + [a for a in alts if a]:
        t = re.sub(r'https?://\S+', ' ', t)
        for rx, why in ((q.ADDRESS_RE, 'looks like a Bitcoin address; aggregates only, never addresses'),
                        (q.XPUB_RE, 'looks like an extended public key'), (q.IPV4_RE, 'looks like an IP address'),
                        (q.HEX64_RE, 'looks like a transaction id or hash')):
            for m in rx.finditer(t):
                E.append(f'"{m.group(0)[:20]}": {why}')
        for pat, why in q.FORBIDDEN:
            for m in re.finditer(pat, t, re.I):
                if ('E', m.group(0).lower()) not in seen:
                    seen.add(('E', m.group(0).lower())); E.append(f'"{m.group(0)}": {why}')
        for pat, why in q.CAUTION:
            for m in re.finditer(pat, t, re.I):
                if ('W', m.group(0).lower()) not in seen:
                    seen.add(('W', m.group(0).lower())); W.append(f'"{m.group(0)}": {why}')
    return [f'{pid}: {e}' for e in E], [f'{pid}: {w}' for w in W]


def _alts(x):
    return [x.get('alt', ''), (x.get('card') or {}).get('alt', '')]


def check_rules(b, today=None, force_ahead=False):
    """(errors, warnings): the post text rules on everything the bank can queue, and the standards stamp. They block only
    while the study's launch is still to be packaged (upcoming); for a launched study the announcement is history and its
    remaining posts are checked again, as errors, by check.py when bank.py queues them, so here they only warn.
    package.py passes force_ahead=True: it is packaging the launch, so the rules block whatever the queue holds."""
    E, W, slug = [], [], b.get('slug', '')
    ahead = force_ahead or upcoming(slug, today)
    for p in b.get('post', []):
        if p.get('use') in CARRIED or (p.get('type') in NOT_STANDALONE and not p.get('reshare_of')):
            continue
        e, w = text_rules(f'{slug}/{p.get("id")}', [p.get('text', '')], [p.get('x_text', '')], _alts(p))
        E += e; W += w
    an = b.get('announcement') or {}
    if an.get('part') and ahead:
        e, w = text_rules(f'{slug}/announcement', [x.get('text', '') for x in an['part']],
                          [x.get('x_text') or x.get('text', '') for x in an['part']],
                          [a for x in an['part'] for a in _alts(x)])
        E += e; W += w
    if not ahead:
        return [], W + [e + ' (not blocking: the study has launched; check.py blocks it if it is queued)' for e in E]
    want = standard_hash()
    if not b.get('standard'):
        E.append(f'{slug}: no standards stamp; read the bank against the current writing rules '
                 f'({", ".join(f.split("#")[0] for f in STANDARD_FILES)}), then run: python3 tools/distribute/bank.py stamp {os.path.relpath(b["_path"], q.ROOT)}')
    elif b['standard'] != want:
        E.append(f'{slug}: the writing rules changed since this bank was last read (stamp {b["standard"]}, now {want}); '
                 f're-read every post against them, fix the bank, then run: python3 tools/distribute/bank.py stamp {os.path.relpath(b["_path"], q.ROOT)}')
    return E, W


def stamp(path):
    """Writes standard = "<current hash>" at the top of a bank file (after its slug line)."""
    s = open(path, encoding='utf-8').read()
    line = f'standard = "{standard_hash()}"   # writing rules this bank was last read against (bank.py stamp)'
    s, n = re.subn(r'^standard\s*=.*$', line, s, count=1, flags=re.M)
    if not n:
        s, n = re.subn(r'^(\s*"?slug"?\s*=.*)$', lambda m: m.group(1) + '\n' + line, s, count=1, flags=re.M)
    if not n:
        s = line + '\n' + s   # top-level keys come before the first table, so the top of the file is always valid
    open(path, 'w', encoding='utf-8').write(s)
    if load(path).get('standard') != standard_hash():
        raise SystemExit(f'{path}: the stamp was not written; add standard = "{standard_hash()}" by hand at the top')
    return line


def card_values(spec):
    vals = [str(v) for s in spec.get('series', []) for v in s.get('values', [])]
    return ' '.join(vals + [str(x) for x in spec.get('x', [])] + [spec.get('title', ''), spec.get('subtitle', ''), spec.get('note', '')])


def opening_variety_warnings(b):
    """Warning: a bank whose queueable posts all open in the same form teaches the weekly report nothing and settles on one formula
    (distribution/LEARNINGS.md, "keep exploring"). Four or more posts need at least two forms (hooks.py). Presentation only."""
    kinds = [H.opening_kind(p.get('text', '')) for p in b.get('post', []) if p.get('type') not in NOT_STANDALONE]
    if len(kinds) >= 4 and len(set(kinds)) == 1:
        return [f'{b.get("slug", "")}: all {len(kinds)} supporting posts open as a "{kinds[0]}"; vary at least one opening form '
                '(an accurate comparison, an expectation and its turn, a plain finding) so the weekly report can compare them (LEARNINGS.md)']
    return []


def chart_warnings(b):
    """Warnings: a bank post attaches only a chart that passes the picture line (tools/STUDY-PACKAGE.md, chart audit and
    social voice audit, December 20, 2026). A chart in a post is seen with no article beside it, so it must be a simple
    picture (tools/standalone_check.py picture_form) and must not be one the study marks "page_only". Warnings only: they
    are not part of the bank text rules or the standards stamp. Fix by attaching the key chart, another simple chart, or a
    plain-sentence card (PLAYBOOK 7f)."""
    import json
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import standalone_check as sc
    slug = b.get('slug', '')
    sd = study_dir(slug)
    try:
        sj = json.load(open(os.path.join(sd, 'study.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return []
    meta = {c.get('file'): c for c in sj.get('charts', []) or []}
    key = (sj.get('key_chart') or {}).get('file')
    items = [(f'{slug}/{p.get("id")}', p.get('chart')) for p in b.get('post', [])]
    items += [(f'{slug}/announcement part {i}', x.get('chart')) for i, x in enumerate((b.get('announcement') or {}).get('part', []), 1)]
    W = []
    # Founder, December 28, 2026 ("no text only"): a post with no graphic is refused in the queue (check.py text_only),
    # so a bank post still waiting to be queued needs a chart, a card or a post card (distribution/postcards.toml) first.
    try:
        placed = set(queued_ids(slug)) | set(sent_ids(slug, None) or ()) | set(held_ids(slug))
    except Exception:
        placed = set()
    for p in b.get('post', []):
        if not (p.get('chart') or p.get('card') or p.get('use')) and not any(str(i).endswith('-bank-' + str(p.get('id'))) or i == p.get('id') for i in placed):
            W.append(f'{slug}/{p.get("id")}: no graphic (chart or card); it cannot be queued text-only (founder, December 28, 2026)')
    for w, chart in items:
        if not isinstance(chart, str) or '.' not in chart:   # "bar" and the like name a card spec, not a file
            continue
        if meta.get(chart, {}).get('page_only'):
            W.append(f'{w}: chart {chart} is marked page_only in study.json: it stays beside the article; attach the key chart, '
                     'a simple chart or a plain-sentence card (tools/STUDY-PACKAGE.md)')
            continue
        f = os.path.join(sd, 'outputs', chart)
        if not chart.lower().endswith('.svg') or not os.path.isfile(f):
            continue   # only a drawing can be judged; check() reports a missing file
        why = sc.picture_form(open(f, encoding='utf-8').read(), None if chart == key else sc.OTHER_LINES_MAX)
        if why:
            W.append(f'{w}: chart {chart} is not a simple picture ({"; ".join(why)}); a post shows it with no article beside '
                     'it: attach the key chart, a simple chart or a plain-sentence card (tools/STUDY-PACKAGE.md)')
    return W


def check(b, page=None, ann=None):
    """Errors for one bank (a list of strings)."""
    E, slug = [], b.get('slug', '')
    sd = study_dir(slug)
    if not slug or not os.path.isfile(os.path.join(sd, 'study.json')):
        return [f'{b["_path"]}: slug {slug!r} is not a study in studies/']
    page = page if page is not None else page_text(slug)
    ann = ann if ann is not None else announcement(slug)
    allposts = b.get('post', [])
    posts = [p for p in allposts if not p.get('reshare_of')]   # reshares (reshare.py) sit outside the limit
    if len(posts) > MAX_POSTS:
        E.append(f'{slug}: {len(posts)} candidates; at most {MAX_POSTS}')
    initial = [p for p in posts if p.get('status') == 'initial' and p.get('use') != 'announcement']
    if len(initial) > MAX_INITIAL:
        E.append(f'{slug}: {len(initial)} marked initial; at most {MAX_INITIAL}')
    ids = [p.get('id') for p in allposts]
    seen_of = set()
    for p in allposts:
        if not (of := p.get('reshare_of')):
            continue
        w = f'{slug}/{p.get("id")}'
        if of not in RESHARE_FROM and of not in [x.get('id') for x in posts]:
            E.append(f'{w}: reshare_of must name a bank post or one of {", ".join(RESHARE_FROM)}')
        if of in seen_of:
            E.append(f'{w}: {of} already has a reshare; one per post')
        seen_of.add(of)
        if p.get('status') != 'reserve':
            E.append(f'{w}: a reshare has status reserve (bank.py release queues it)')
        if not (p.get('chart') or p.get('card')):
            E.append(f'{w}: a reshare carries a chart or card')
    for p in allposts:
        if p.get('type') == 'myth-vs-data' and p.get('use') not in CARRIED and not (p.get('chart') or p.get('card')):
            E.append(f'{slug}/{p.get("id")}: a myth-vs-data post answers the claim with a published chart or card')
    if len(set(ids)) != len(ids):
        E.append(f'{slug}: candidate ids must be unique')
    url = f'{q.SITE}/research/{slug}/'
    for p in allposts:
        w = f'{slug}/{p.get("id")}'
        if not re.fullmatch(r'[a-z0-9-]{2,30}', str(p.get('id', ''))):
            E.append(f'{w}: id must be 2-30 lowercase letters, digits or hyphens')
        if p.get('type') not in TYPES:
            E.append(f'{w}: type must be one of {", ".join(TYPES)}')
        if p.get('priority') not in PRIORITIES:
            E.append(f'{w}: priority must be one of {", ".join(PRIORITIES)}')
        if p.get('status') not in ('initial', 'reserve'):
            E.append(f'{w}: status must be initial or reserve')
        if p.get('use') in CARRIED:
            continue
        text, xt = p.get('text', ''), p.get('x_text', '')
        if p.get('link_url'):
            err = tool_link_error(p['link_url'])
            if err: E.append(f'{w}: link_url {err}')
        if p.get('link_part'):
            # link_part = true (Dec 23, 2026): the standard two-part layout. The text carries no link, so it has the whole
            # length for the finding; the queued post gets a second part with LINK_LINE and the study link.
            if 'http' in text:
                E.append(f'{w}: with link_part = true the text carries no link; the link goes in the second part')
        elif not text.rstrip().endswith(p.get('link_url') or url):
            E.append(f'{w}: text must end with the {"tool" if p.get("link_url") else "study"} link {p.get("link_url") or url}')
        if q.text_length('bluesky', text) > q.LIMITS['bluesky']:
            E.append(f'{w}: text is {q.text_length("bluesky", text)} characters on Bluesky (limit {q.LIMITS["bluesky"]})')
        if xt and q.text_length('x', xt) > q.LIMITS['x']:
            E.append(f'{w}: x_text is {q.text_length("x", xt)} characters (limit {q.LIMITS["x"]})')
        if xt and 'http' in xt:
            E.append(f'{w}: x_text goes without the link, as on every X post')
        for t, label in ((text, 'text'), (xt, 'x_text')):
            if (miss := missing_numbers(t, page)):
                E.append(f'{w}: {label} has figures not on the published page: {", ".join(miss)}')
        if not p.get('claims'):
            E.append(f'{w}: needs a [[post.claims]] table (claim and where the page supports it)')
        if p.get('chart'):
            f = os.path.join(sd, 'outputs', p['chart'])
            if not os.path.isfile(f):
                E.append(f'{w}: chart {p["chart"]} is not in studies/{slug}/outputs/')
        if p.get('card'):
            if (miss := missing_numbers(card_values(p['card']), page)):
                E.append(f'{w}: card has figures not on the published page: {", ".join(miss)}')
            if not p['card'].get('alt'):
                E.append(f'{w}: card needs alt text')
        if ann and overlap(text, ann) > SIMILAR:
            E.append(f'{w}: repeats the announcement ({overlap(text, ann):.0%} word overlap); say something new')
    an = b.get('announcement')
    if an:
        parts = an.get('part', [])
        if not 1 <= len(parts) <= q.MAX_ANNOUNCEMENT_PARTS:
            E.append(f'{slug}: the announcement has {len(parts)} posts; at most {q.MAX_ANNOUNCEMENT_PARTS}')
        if parts and not parts[-1].get('text', '').rstrip().endswith(url):
            E.append(f'{slug}: the announcement\'s last post must end with the study link {url}')
        if not an.get('claims'):
            E.append(f'{slug}: the announcement needs [[announcement.claims]]')
        for n, ap in enumerate(parts, 1):
            for t, label in ((ap.get('text', ''), 'text'), (ap.get('x_text', ''), 'x_text')):
                if (miss := missing_numbers(t, page)):
                    E.append(f'{slug}/announcement {n}: {label} has figures not on the published page: {", ".join(miss)}')
            if ap.get('card') and (miss := missing_numbers(card_values(ap['card']), page)):
                E.append(f'{slug}/announcement {n}: card has figures not on the published page: {", ".join(miss)}')
    texts = [(p['id'], p.get('text', '')) for p in allposts if p.get('use') not in CARRIED and p.get('id')]
    for i, (a, ta) in enumerate(texts):
        for c, tc in texts[i + 1:]:
            if overlap(ta, tc) > SIMILAR:
                E.append(f'{slug}: {a} and {c} overlap {overlap(ta, tc):.0%}; each post must add something different')
    return E


def queued_ids(slug):
    posts, _ = q.load_all()
    return {p.id.rsplit('-bank-', 1)[1]: p for p in posts if f'-{slug}-bank-' in p.id}


def sent_ids(slug, state):
    root = os.path.join(state, 'posts') if state else ''
    sent = {d.rsplit('-bank-', 1)[1] for d in (os.listdir(root) if root and os.path.isdir(root) else []) if f'-{slug}-bank-' in d}
    return sent | held_ids(slug)


def held_ids(slug):
    """Bank posts moved to distribution/held/ (with a HELD.md reason) are never released again."""
    held = os.path.join(q.ROOT, 'distribution', 'held')
    return {d.rsplit('-bank-', 1)[1] for d in (os.listdir(held) if os.path.isdir(held) else []) if f'-{slug}-bank-' in d}


def render_graphic(b, p, url, folder):
    """Returns the [[parts.images]] lines and copies the PNG into the post folder; None when the post is text only."""
    import package as P
    sd = study_dir(b['slug'])
    if p.get('chart'):
        st = json.load(open(os.path.join(sd, 'study.json'), encoding='utf-8'))
        c = next((x for x in st.get('charts', []) if x.get('file') == p['chart']), {'file': p['chart'], 'alt': p.get('alt', '')})
        c = P.postable(sd, {**c, 'alt': p.get('alt') or c.get('alt', '')}, url)
        shutil.copy(c['src'], os.path.join(folder, c['file']))
        return ['[[parts.images]]', f'file = "{c["file"]}"', f'alt = {P.toml_str(c["alt"])}', f'url = "{c["url"]}"']
    if p.get('card'):
        sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cards'))
        import card as C
        doc, size, alt = C.chart_card(p['card'])
        name = f'bank-{p["id"]}.png'
        out = os.path.join(sd, 'cards', name)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        C.render(doc, size, out)
        shutil.copy(out, os.path.join(folder, name))
        return ['[[parts.images]]', f'file = "{name}"', f'alt = {P.toml_str(alt)}', f'url = "{url}cards/{name}"']
    return None


LINK_LINE = ("This post comes from a study by The Economic Node. You can read all of it for free, with its data and what it "
             "can't show, here:")
TOOL_LINK_LINE = "Try it yourself, with the study's data and limits:"   # a tool post (PLAYBOOK 12e)


_READS = None


def readers_ok(text):
    """How many of the 6 simulated newcomers said this text back (content/comprehension.json), 0 when anyone misread it,
    or None when it is unread."""
    global _READS
    sys.path.insert(0, os.path.join(HERE, '..', 'reader_sim'))
    import short_items as si
    if _READS is None:
        try:
            with open(os.path.join(q.ROOT, 'content', 'comprehension.json'), encoding='utf-8') as f:
                _READS = json.load(f)
        except (OSError, ValueError):
            _READS = {}
    t = si.post_text(text)
    r = _READS.get(si.sha(t)) if t else None
    r = ((r or {}).get('also') or {}).get('post') or r   # the reading made for posts, when the same words were also read as another kind
    return None if not r else 0 if r.get('would_misread') else r.get('readers_ok')


def reads(p):
    """The weakest newcomer read of a bank post's wordings, or None when none is read yet."""
    n = [x for x in (readers_ok(p.get('text')), readers_ok(p.get('x_text'))) if x is not None]
    return min(n) if n else None


def is_bank_post(post):
    """True for a queued post made from a content bank (write_post), whatever the study's slug holds."""
    slug = str(post.data.get('source') or '').rstrip('/').rsplit('/', 1)[-1]
    return bool(slug) and post.id[10:].startswith(f'-{slug}-bank-')


def sendable(p):
    """Can be queued: a standalone type with a graphic, not read below READER_FLOOR (such a post is dropped, not rewritten)."""
    n = reads(p)
    return p.get('type') not in NOT_STANDALONE and has_graphic(p) and (n is None or n >= READER_FLOOR)


def strength(p):
    """Sort key: founder's priority first, then the better-understood post; an unread one sorts with the floor."""
    n = reads(p)
    return PRIORITIES.index(p['priority']), -(READER_FLOOR if n is None else n)


def has_graphic(p):
    """No text-only posts (founder, December 28, 2026): a bank post is queued only when it names a chart or a card.
    One without waits in the bank (bank.py check warns) until it gets one."""
    return bool(p.get('chart') or p.get('card'))


def tool_link_error(link):
    """A tool post (PLAYBOOK 12e) links the tool page instead of the study page. The page must be a tool page that the
    founder approved (product-approvals.json) and that exists in the repository. Returns '' when it does, else why not."""
    m = re.fullmatch(re.escape(q.SITE) + r'/tools/([a-z0-9-]+)/', link or '')
    if not m: return f'must be {q.SITE}/tools/<name>/'
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    page = f'content/tools/{m.group(1)}.html'
    if not os.path.isfile(os.path.join(root, page)): return f'points at a tool page that does not exist ({page})'
    appr = json.load(open(os.path.join(root, 'product-approvals.json'), encoding='utf-8')).get('approved', [])
    if not any(page in a.get('paths', []) for a in appr): return f'points at {page}, which has no founder approval in product-approvals.json'
    return ''


def write_post(b, p, when, slot, launch, at=None):
    import package as P
    slug = b['slug']
    url = f'{q.SITE}/research/{slug}/'
    pid = f'{launch}-{slug}-bank-{p["id"]}'
    folder = os.path.join(q.QUEUE, pid)
    os.makedirs(folder, exist_ok=True)
    platforms = ['bluesky', 'nostr'] + (['x'] if p.get('x_text') else [])
    img = render_graphic(b, p, url, folder)
    L = [f'# From the content bank distribution/bank/{slug}.toml ({p["type"]}, {p["priority"]}, {p["status"]}). PLAYBOOK.md section 7d.',
         f'id = "{pid}"', 'kind = "study"', f'scheduled = {q.ny_stamp(when, at or POST_TIME)}',
         f'platforms = {json.dumps(platforms)}', f'source = "{url}"', '', '[labels]', 'format = "single"',
         f'hook = "{H.opening_kind(p["text"])}"',   # the FIRST sentence's form (hooks.py), not "a number anywhere"
         f'angle = "{TYPES[p["type"]]}"', f'slot = "{slot}"', f'visual = "{"chart" if img else "none"}"', 'link_position = "last"']
    if p.get('reshare_of'):
        L.append(f'reshare_of = "{p["reshare_of"]}"')
    if p.get('experiment') and p.get('arm'):     # a named presentation test (PLAYBOOK 13): the arms share claims, only form differs
        L += [f'experiment = "{p["experiment"]}"', f'arm = "{p["arm"]}"']
    L += P.claim_lines([(None, c['claim'], c['support']) for c in p['claims']])
    L += ['', '[[parts]]', f'text = {P.toml_str(p["text"].strip())}']
    if img:
        L += img
    if p.get('link_part'):
        L += ['', '[[parts]]', f'text = {P.toml_str((TOOL_LINK_LINE if p.get("link_url") else LINK_LINE) + chr(10) + chr(10) + (p.get("link_url") or url))}']
    if p.get('x_text'):
        L += ['', '[[variants.x.parts]]', f'text = {P.toml_str(p["x_text"].strip())}'] + [
            x.replace('[[parts.images]]', '[[variants.x.parts.images]]') for x in (img or [])]
    P.write(q.QUEUE, pid, L)
    return pid


def launch_day(slug):
    posts, _ = q.load_all()
    th = sorted(p.id for p in posts if p.id.endswith(f'-{slug}-thread'))
    if th:
        return th[-1][:10]
    st = json.load(open(os.path.join(study_dir(slug), 'study.json'), encoding='utf-8'))
    return st['date']


def queue_initial(b, after=None, extra_taken=()):
    """Queues the bank's initial posts (essential first, then high) on free days, GAP_DAYS apart, from launch + 3 (the
    discovery post takes launch + 2). Returns [(post id, date)]."""
    slug = b['slug']
    launch = launch_day(slug)
    done = set(queued_ids(slug)) | held_ids(slug)
    todo = [p for p in b.get('post', []) if p.get('status') == 'initial' and p.get('use') not in CARRIED and p['id'] not in done
            and sendable(p)]
    todo.sort(key=strength)
    posts, _ = q.load_all()
    promised = list(extra_taken)
    nxt = after or dt.date.fromisoformat(launch) + dt.timedelta(days=3)
    out = []
    for p in todo:
        when = q.free_day(posts, nxt, occupied_extra=promised)
        at = q.slot_time(posts, when, promised)
        promised.append(when)
        out.append((write_post(b, p, when, 'follow-up', launch, at), when))
        nxt = when + dt.timedelta(days=GAP_DAYS)
    return out


def release(count=1, after=None, state=None, exclude=()):
    """The rolling queue: queues the next `count` reserve posts across all banks (oldest study first, then priority),
    one per free day from `after`, GAP_DAYS apart. Returns [(post id, date)]."""
    cands = []
    for b in all_banks():
        if b['slug'] in exclude:
            continue
        done = set(queued_ids(b['slug'])) | sent_ids(b['slug'], state)
        for p in b.get('post', []):
            if (p.get('status') == 'reserve' and p.get('use') not in CARRIED and p['id'] not in done
                    and sendable(p)):
                cands.append((not p.get('reshare_of'), launch_day(b['slug']), strength(p), b, p))
    cands.sort(key=lambda c: c[:3])   # reshares first: an agent wrote them on purpose (reshare.py)
    posts, _ = q.load_all()
    nxt = after or (dt.date.today() + dt.timedelta(days=1))
    promised, out = [], []
    for _, launch, _, b, p in cands[:count]:
        when = q.free_day(posts, nxt, occupied_extra=promised)
        at = q.slot_time(posts, when, promised)
        promised.append(when)
        out.append((write_post(b, p, when, 'update', launch, at), when))
        nxt = when + dt.timedelta(days=GAP_DAYS)
    return out


def first_fill_day(now):
    """Today (in New York) while there is still time before the posting window, otherwise tomorrow (`now` aware)."""
    local = now.astimezone(q.NY)
    return local.date() if local.time() < FILL_TODAY_BEFORE else local.date() + dt.timedelta(days=1)


def fill(days=14, state=None, now=None):
    """Keeps something on the calendar between releases (founder decision, December 11, 2026): releases reserve posts,
    one per free day (no slot post, no reserved release day) over the next `days` days, until the banks run out.
    Today counts too while there is still time to review and merge before the posting window (FILL_TODAY_BEFORE, New
    York): the morning session runs at about 09:50 UTC, so a free today (e.g. a release day whose release is on hold) is not
    left empty."""
    now = now or dt.datetime.now(dt.timezone.utc)
    today, first = now.date(), first_fill_day(now)
    horizon, out, recent = today + dt.timedelta(days=days), [], []
    while True:
        posts, _ = q.load_all()
        d = q.free_day(posts, first)
        if d > horizon:
            return out
        # three posts a day: do not put one study's posts back to back; try the other studies first (variety)
        got = release(1, after=d, state=state, exclude=set(recent[-2:])) or release(1, after=d, state=state)
        if not got or got[0][1] != d:
            return out
        out += got
        recent.append(study_of(got[0][0]))


def study_of(pid):
    """The study slug in a bank post id: <launch day>-<slug>-bank-<id>."""
    return pid[11:].split('-bank-')[0]


def plan(state=None):
    for b in all_banks():
        slug = b['slug']
        qd, sent = queued_ids(slug), sent_ids(slug, state)
        print(f'{slug}:')
        for p in b.get('post', []):
            where = (f'carried by the {p["use"]} post' if p.get('use') in CARRIED else 'sent' if p['id'] in sent
                     else f'queued for {qd[p["id"]].scheduled:%Y-%m-%d}' if p['id'] in qd else p['status'])
            print(f'  {p["id"]:<22} {p["type"]:<18} {p["priority"]:<9} {where}')


def main(argv):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check'); c.add_argument('banks', nargs='*')
    stp = sub.add_parser('stamp'); stp.add_argument('banks', nargs='+')
    qq = sub.add_parser('queue'); qq.add_argument('bank'); qq.add_argument('--after', help='first day to consider (YYYY-MM-DD); default launch + 3 (a tool post, PLAYBOOK 12e, goes on the first free day after its tool page is live)')
    fl = sub.add_parser('fill'); fl.add_argument('--days', type=int, default=14); fl.add_argument('--state')
    r = sub.add_parser('release'); r.add_argument('--count', type=int, default=1); r.add_argument('--after'); r.add_argument('--state')
    pl = sub.add_parser('plan'); pl.add_argument('--state')
    a = ap.parse_args(argv)
    if a.cmd == 'check':
        banks = [load(x) for x in a.banks] if a.banks else all_banks()
        errs, warns = [e for b in banks for e in check(b)], []
        for b in banks:
            e, w = check_rules(b)
            errs += e; warns += w + chart_warnings(b) + opening_variety_warnings(b)
        for e in errs:
            print('ERROR', e)
        for w in warns:
            print('warn ', w)
        print(f'{len(banks)} bank(s) checked: {"FAILED" if errs else "passed"}')
        return 1 if errs else 0
    if a.cmd == 'stamp':
        for x in a.banks:
            print(f'{x}: {stamp(x)}')
        return 0
    if a.cmd == 'queue':
        b = load(a.bank)
        if (errs := check(b)):
            sys.exit('Bank refused:\n  ' + '\n  '.join(errs))
        for pid, when in queue_initial(b, dt.date.fromisoformat(a.after) if a.after else None):
            print(f'queued {pid} for {when}')
        return 0
    if a.cmd == 'fill':
        for pid, when in fill(a.days, a.state):
            print(f'released {pid} for {when}')
        return 0
    if a.cmd == 'release':
        for pid, when in release(a.count, dt.date.fromisoformat(a.after) if a.after else None, a.state):
            print(f'released {pid} for {when}')
        return 0
    plan(a.state)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
