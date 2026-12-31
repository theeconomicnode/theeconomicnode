"""review_stamp.py: a stamp on each outside review of a post that only the review job can make (security audit SEC-03, December 30, 2026).

A review record is a plain file that any branch can edit, so matching the post's text does not show who wrote it.
review_posts.py stamps every record it writes with a keyed hash (HMAC) of the review itself; publish.py checks the stamp
just before a post is sent and holds a post whose review has none. The key is derived from the reviewer's own OpenAI
key, which only the workflows hold, so there is no new secret to set up. Answers to findings ("responses") are written
by people and agents afterwards and are not covered.

If that OpenAI key is ever replaced, old stamps stop matching: the review job then reviews the posts still in its window
again (review_posts.todo), or run it by hand for a post that is due sooner.

Reviews written before stamps existed are accepted by their exact hash, from distribution/reviews-before-stamps.txt.
That list is closed: never add to it.

  python3 tools/distribute/review_stamp.py list <review.json>...     the lines of that list (used once, December 30, 2026)
"""
import hashlib, hmac, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BEFORE = os.path.join(ROOT, 'distribution', 'reviews-before-stamps.txt')
COVERED = ('post', 'post_sha256', 'round', 'reviewed_at', 'date', 'reviewer', 'model', 'brief_sha256', 'source_sha256',
           'verdict', 'findings', 'could_not_verify')
_BEFORE = []


def key(env=os.environ):
    """The stamping key, or None where the reviewer's key is not available (a laptop, a pull request check)."""
    k = (env.get('REVIEW_STAMP_KEY') or env.get('OPENAI_API_KEY') or '').strip()
    return hashlib.sha256(b'ten post review stamp v1\0' + k.encode()).digest() if k else None


def core(rec):
    return json.dumps({k: rec.get(k) for k in COVERED}, sort_keys=True, ensure_ascii=False).encode()


def stamp(rec, env=os.environ):
    """Adds the stamp to a record that is about to be written; without a key the record stays unstamped."""
    k = key(env)
    rec.pop('stamp', None)
    if k:
        rec['stamp'] = hmac.new(k, core(rec), hashlib.sha256).hexdigest()
    return rec


def before():
    if not _BEFORE:
        lines = open(BEFORE, encoding='utf-8').read().split('\n') if os.path.isfile(BEFORE) else []
        _BEFORE.append({l.split()[0] for l in lines if l.strip() and not l.startswith('#')})
    return _BEFORE[0]


def genuine(rec, env=os.environ):
    """True when the review job wrote this record: its stamp matches, or it is on the closed list of older reviews."""
    if not isinstance(rec, dict):
        return False
    try:
        text = core(rec)
    except (UnicodeError, TypeError, ValueError):       # an unreadable record is not one of ours; it must not stop the run
        return False
    return hashlib.sha256(text).hexdigest() in before() or matches(rec.get('stamp'), text, env)


def matches(stamp_, text, env=os.environ):
    k = key(env)
    return bool(k) and isinstance(stamp_, str) and hmac.compare_digest(
        stamp_.encode('utf-8', 'replace'), hmac.new(k, text, hashlib.sha256).hexdigest().encode())


def _state(st):
    return b'batch\0' + json.dumps({k: v for k, v in st.items() if k != 'stamp'}, sort_keys=True).encode()


def seal(st, env=os.environ):
    """Stamps the note of a batch that is out (_review_batch.json): it says which text each answer belongs to."""
    k = key(env)
    if k:
        st['stamp'] = hmac.new(k, _state(st), hashlib.sha256).hexdigest()
    return st


def sealed(st, env=os.environ):
    return matches(st.get('stamp'), _state(st), env)


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] != 'list':
        sys.exit(__doc__)
    for f in sys.argv[2:]:
        r = json.load(open(f, encoding='utf-8'))
        print(hashlib.sha256(core(r)).hexdigest(), r.get('post'))
