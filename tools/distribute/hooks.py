"""
hooks.py: how a post OPENS, read from its first sentence, so the weekly report groups posts by what readers actually met first.

Why this exists (audit of the social creative learning loop, January 1, 2027): bank.py used to call a post a "number" hook
when a figure appeared ANYWHERE in its text, and anything else without a question mark a "finding". Posts that open on an
everyday comparison or an expectation and its turn (the voice rule, PLAYBOOK 7f rule 2) were therefore counted as "number" or
"finding", so the analytics could not say whether the rule itself works. The label is now the opening sentence's form:

  question     the first sentence is a question
  expectation  the opening sets an expectation and turns it ("You would expect X. It was Y.", "Most people assume ...")
  comparison   the first sentence is an everyday comparison ("With cash, ...", "Think of ...", "Like a ...")
  number       the first sentence carries a figure (the voice rule says not to; this is how the report sees when one did)
  finding      anything else: a plain finding sentence

It is a coarse, rule-based reading, on purpose: no model call, no cost, repeatable. A post that truly mixes forms takes the first
that matches in the order above. It describes presentation only; it never touches a claim.
"""
import re

VERSION = 1    # bump when opening_kind or length_kind changes; records carry it so labels from different versions are never mixed

_SENT = re.compile(r'(?<=[.!?])\s+')
_FIG = re.compile(r'\$\s?\d|\d[\d,.]*\s?%|\b\d{2,}\b|\b[1-9]\s+(?:in|of|out of)\s+\d')
_EXPECT = re.compile(r"\b(?:you(?:'d| would| might) (?:expect|think|guess|assume)|(?:one|most people|many people|people) "
                     r"(?:would |might )?(?:expect|assume|think|guess)|expected|the usual (?:story|pattern|rule)|"
                     r"conventional wisdom|the common (?:belief|assumption))\b", re.I)
_COMPARE = re.compile(r"^\s*(?:with (?:cash|gold|a |an |the )|think of\b|imagine\b|like (?:a|an|the)\b|it(?:'s| is) like\b|"
                      r"a bit like\b|just like\b|picture\b|in (?:a|an|the) (?:shop|store|bank|city|town|post office|kitchen|car)\b|"
                      r"at (?:a|an|the) (?:shop|store|bank|cash|till)\b)", re.I)
OPENINGS = ('question', 'expectation', 'comparison', 'number', 'finding')


def first_sentence(text):
    t = re.sub(r'https?://\S+', '', text or '').strip()
    return _SENT.split(t, 1)[0] if t else ''


def opening_kind(text):
    """One of OPENINGS, from the first sentence (the second is also read for the expectation-and-turn form)."""
    t = re.sub(r'https?://\S+', '', text or '').strip()
    if not t:
        return 'finding'
    sents = _SENT.split(t, 2)
    first = sents[0]
    if first.rstrip().endswith('?'):
        return 'question'
    if _EXPECT.search(first) or (len(sents) > 1 and _EXPECT.search(sents[0] + ' ' + sents[1]) and not _FIG.search(first)):
        return 'expectation'
    if _COMPARE.match(first):
        return 'comparison'
    if _FIG.search(first):
        return 'number'
    return 'finding'


def length_kind(text):
    """Words in the first part, in three buckets, so the report can ask how much explanation works on each platform."""
    n = len(re.sub(r'https?://\S+', '', text or '').split())
    return 'short (up to 30 words)' if n <= 30 else 'medium (31-60)' if n <= 60 else 'long (61+)'
