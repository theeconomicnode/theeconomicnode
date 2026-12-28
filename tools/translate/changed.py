"""
changed.py: which strings of an already reviewed translation must be reviewed again after its English changed (founder,
Dec 28, 2026: re-reviewing a whole page in ten languages because a few sentences changed is excessive).

review.py calls scope() for every translation that is waiting for a review of new English. The answer is either the numbers
of the changed strings (plus the strings tied to them), which go out alone while the rest of the page keeps its review, or
None with a reason, and then the whole page goes as before. Nothing is recorded until the review has come back (apply()), so
a page never counts as reviewed on the strength of a review that was not sent.

  sent for review    a string whose English the reviewer never read; a string whose translation was edited since the last
                     recorded text; a string that repeats a changed one word for word inside a longer or shorter string
                     (a title quoted in a caption, say), because the two must say the same thing
  sent as context    the strings just before and after, and strings that use the same glossary terms, so the reviewer can see a
                     term translated two ways on one page; these are not reviewed again
  whole page         no earlier review; its text cannot be found; strings were split, merged or put in another order; or more
                     than MAX_SHARE of the page changed
"""
import difflib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T

MAX_SHARE = 0.6      # above this share of the page a partial review saves little and loses the page's context
LONG = 5             # words: a string shorter than this is a label; moving it does not change what it says, so it is no sign of a rewrite
REPEAT = 4           # words: the shortest text that counts as "the same words" inside another string
CONTEXT_MAX = 12     # context strings per review
CONTEXT_CHARS = 5000

def key(s): return T.english_key(s)
def _tr(s): return re.sub(r'\s+', ' ', T._ADDR.sub(r'\1=""', s.get('tr') or '')).strip()
def words(en): return re.findall(r'[^\W_]+', T.plain(en).lower())
def _phrase(en): return ' ' + ' '.join(words(en)) + ' '

def hunks(old_keys, new_keys):
    """[(old start, old end, new start, new end)] of the runs that differ, and {old index: new index} of the rest."""
    same, out = {}, []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old_keys, new_keys, autojunk=False).get_opcodes():
        if op == 'equal': same.update(zip(range(i1, i2), range(j1, j2)))
        else: out.append((i1, i2, j1, j2))
    return out, same

def _inside(part, whole):
    """Share of part's words that appear in whole, in order."""
    a, b = words(part), words(whole)
    return sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / len(a) if a else 0

def unclean(old, new, old_keys, new_keys):
    """Why the English edit is not a clean set of changed, added and removed strings (then the whole page is reviewed), or None."""
    hs, _ = hunks(old_keys, new_keys)
    gone = {old_keys[i] for i1, i2, _, _ in hs for i in range(i1, i2)}
    for i1, i2, j1, j2 in hs:
        for j in range(j1, j2):
            if new_keys[j] in gone and len(words(new[j]['en'])) >= LONG: return f'string {j + 1} was moved'
        if i2 - i1 == j2 - j1 or i1 == i2 or j1 == j2: continue
        few, many = (old[i1:i2], new[j1:j2]) if i2 - i1 < j2 - j1 else (new[j1:j2], old[i1:i2])
        many = [m['en'] for m in many if len(words(m['en'])) >= LONG]
        if any(sum(_inside(m, f['en']) >= 0.7 for m in many) > 1 for f in few):
            return f'strings were split or merged at {j1 + 1}'
    return None

def scope(new, read, before):
    """(sorted 1-based numbers to review, None) or (None, reason). new: the current segments (kind, en, tr). read: the
    English keys the reviewer has read. before: the segments of the last recorded text. Translation edits made before that
    text on unchanged English are not sent: one review round per English version (founder, Dec 23, 2026)."""
    if not read or not before: return None, 'the reviewed text is not in git'
    nk, ok = [key(s) for s in new], [key(s) for s in before]
    why = unclean(before, new, ok, nk)
    if why: return None, why
    seen = set(read); pairs = {(k, _tr(s)) for k, s in zip(ok, before)}
    nums = {i for i, (k, s) in enumerate(zip(nk, new), 1) if k not in seen or (k, _tr(s)) not in pairs}
    if not nums: return None, 'no changed string found'
    # strings that repeat a changed string word for word must move together with it
    changed = [_phrase(new[i - 1]['en']) for i in nums]
    changed = [c for c in changed if len(c.split()) >= REPEAT]
    for i, s in enumerate(new, 1):
        p = _phrase(s['en'])
        if i not in nums and len(p.split()) >= REPEAT and any(p in c or c in p for c in changed): nums.add(i)
    if len(nums) > MAX_SHARE * len(new): return None, f'{len(nums)} of {len(new)} strings changed'
    return sorted(nums), None

def glossary_terms(text):
    """English terms in the first column of the glossary's tables."""
    out = set()
    for row in re.findall(r'^\|([^|\n]+)\|', text, re.M):
        for t in re.split(r' / |, ', re.sub(r'\([^)]*\)', '', row)):
            t = re.sub(r'[*`"“”]', '', t).strip().lower()
            if re.fullmatch(r"[a-z][a-z' -]{2,40}", t) and t != 'english': out.add(t)
    return out

def _terms(en, pattern): return {m.lower().rstrip('s') for m in pattern.findall(T.plain(en))} if pattern else set()

def context(new, nums, glossary):
    """1-based numbers of reviewed strings shown with the changed ones: their neighbours, then the strings that share the most
    glossary terms with them (shorter first)."""
    terms = sorted(glossary_terms(glossary), key=len, reverse=True)
    pat = re.compile(r'\b(?:' + '|'.join(map(re.escape, terms)) + r')s?\b', re.I) if terms else None
    want = set().union(*[_terms(new[i - 1]['en'], pat) for i in nums]) if nums else set()
    near = [j for i in nums for j in (i - 1, i + 1)]
    rest = [(-len(want & _terms(s['en'], pat)), len(s['en']), j) for j, s in enumerate(new, 1) if want & _terms(s['en'], pat)]
    near = near[:CONTEXT_MAX // 2]   # half the room is kept for shared terms
    out, size = [], 0
    for j in near + [j for *_, j in sorted(rest)]:
        if not 0 < j <= len(new) or j in nums or j in out: continue
        n = len(new[j - 1]['en']) + len(new[j - 1].get('tr') or '')
        if size + n > CONTEXT_CHARS: continue
        out.append(j); size += n
        if len(out) == CONTEXT_MAX: break
    return sorted(out)

def apply(r, new, nums, before, today):
    """Move a review record to the new text once its changed strings have been reviewed. Findings on kept strings get their
    new numbers; a finding on a string whose English was replaced, or whose translation was edited, is answered, because the
    new text has just been reviewed or is the answer to that finding; an older minimal-diff entry is closed when all its strings were. Returns True when the
    finding numbers are right for the new text."""
    nk = [key(s) for s in new]
    ok = [key(s) for s in before]
    # finding numbers are trusted only when every earlier move of this record kept them right (`numbers_kept`); a record moved
    # the old way may be off by a few, so its findings stay exactly as they are
    exact = all(e.get('numbers_kept') for e in r.get('carried_over') or [])
    _, same = hunks(ok, nk)
    free = {}   # a label that moved keeps its text: follow it to its new place
    for j in sorted(set(range(len(nk))) - set(same.values())): free.setdefault(nk[j], []).append(j)
    for i, k in enumerate(ok):
        if i not in same and free.get(k): same[i] = free[k].pop(0)
    to = {i + 1: j + 1 for i, j in same.items()}
    resp = r.setdefault('responses', {})
    if exact:
        for f in r.get('findings') or []:
            try: n = int(f.get('segment'))
            except (TypeError, ValueError): continue
            if not 0 < n <= len(ok): continue
            answer = (f'fixed: the English of this string was replaced; its new translation was reviewed {today}' if n not in to else
                      '' if _tr(before[n - 1]) == _tr(new[to[n] - 1]) else
                      f'fixed: the translation was edited; the new text was reviewed {today}' if to[n] in nums else
                      'fixed: the translation was edited after this finding (one review round per English version)')
            if n in to: f['segment'] = to[n]
            if answer and not re.match(r'(rejected|limitation|fixed):\s*\S', resp.get(f.get('id'), '')): resp[f['id']] = answer
    for e in r.get('carried_over') or []:
        if e.get('delta') and not e.get('delta_reviewed'):
            left = sorted({to[n] for n in e['delta'] if n in to} - set(nums))
            if left: e['delta'] = left
            else: e['delta_reviewed'] = today
    return exact
