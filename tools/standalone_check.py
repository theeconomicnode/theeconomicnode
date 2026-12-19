#!/usr/bin/env python3
"""
standalone_check.py: does each reused text make sense on its own? (founder, December 19, 2026;
distribution/WRITING-STANDARD.md, the standalone ("cold reader") requirement).

A study's headline, finding sentence, search title and description, reader question and summary are reused on the
homepage, the register, search results, posts and feeds, away from the page that gives them context. This checks the
demonstrable failures only; ambiguous cases are left to the editorial reviewer, which quotes each text on its own.

  python3 tools/standalone_check.py studies/<slug> [...]     checks study.json fields (also run by release_check.py
                                                             and build.py --check)

FAIL (blocks): a reused text that opens with a pronoun or demonstrative that points outside it ("It", "This", "They",
"These", "The gap ..."), or that uses "did it" / "do it" / "does so" for an action it never names; a headline or search
title that states a rise, fall or cause as a present-tense general rule ("When blocks come slower, fees rise"), unless
study.json says "causal_design": true.
WARN: a finding sentence with no number or period in it (missing scope).
"""
import json, os, re, sys

FIELDS = ('title', 'search_title', 'finding_sentence', 'search_description', 'reader_question', 'summary')
OPENER = re.compile(r"^\W*(it|this|that|these|those|they|them|such|the (?:gap|reset|result|effect|pattern|change|rule|same|former|latter))\b", re.I)
ELLIPSIS = re.compile(r"\b(?:did|do|does|doing|done) (?:it|so)\b(?! (?:again|too|differently))", re.I)
# "When X, Y rise(s)/fall(s)", "X cause(s)/drive(s)/make(s) Y": a general rule in the present tense.
RULE = re.compile(r"^(?:when|as|if|whenever|once)\b[^,?]{3,80},[^?]{2,80}\b(?:rise|rises|fall|falls|grow|grows|shrink|shrinks|jump|jumps|drop|drops|surge|surges)\W*$", re.I)
CAUSE = re.compile(r"\b(?:causes?|drives?|makes?|forces?|leads? to|results? in)\b", re.I)


def dangling_action(t):
    """"did it" and the like, when it sits in the FIRST sentence, where nothing earlier in the text can name the action.
    Later in a text the action is usually named by an earlier sentence ("...leaving block space unused. One pool doing it..."),
    which is fine, so that case is left to the reviewer."""
    m = ELLIPSIS.search(t)
    return m if m and not re.search(r'[.!?]\s', t[:m.start()]) else None


YEARISH = re.compile(r"\b(?:19|20)\d\d\b|\d")


def check_text(field, text, causal=False):
    """Returns [(level, message)] for one reused text."""
    out = []
    t = (text or '').strip()
    if not t:
        return out
    if field != 'reader_question' and OPENER.match(t):
        out.append(('FAIL', f'{field} opens with "{OPENER.match(t).group(1)}", which points outside the text; name the subject'))
    elif field == 'reader_question' and re.match(r"^\W*(it|this|that|these|those|they)\b", t, re.I):
        out.append(('FAIL', f'{field} opens with a pronoun that points outside the text; name the subject'))
    m = dangling_action(t)
    if m and field in ('finding_sentence', 'search_description', 'summary', 'title', 'search_title'):
        out.append(('FAIL', f'{field} says "{m.group(0)}" without naming the action; the sentence must stand without the headline'))
    if field in ('title', 'search_title') and not causal:
        if RULE.match(t):
            out.append(('FAIL', f'{field} states a present-tense rule ("{t}"); say what happened in the period studied, e.g. "came slower, ... were higher"'))
        elif CAUSE.search(t) and field == 'title' and not t.rstrip().endswith('?'):
            out.append(('FAIL', f'{field} states a cause ("{t}"); say what went with what, unless study.json sets "causal_design": true'))
    if field == 'finding_sentence' and not YEARISH.search(t):
        out.append(('WARN', f'{field} has no number or period in it, so its scope is unstated'))
    return out


def check_study(d):
    p = os.path.join(d, 'study.json')
    try:
        sj = json.load(open(p, encoding='utf-8'))
    except Exception as ex:
        return [('FAIL', f'cannot read {p}: {ex}')]
    out = []
    for f in FIELDS:
        v = sj.get(f)
        if isinstance(v, str):
            out += check_text(f, v, bool(sj.get('causal_design')))
    return out


if __name__ == '__main__':
    bad = 0
    for d in sys.argv[1:]:
        for lvl, msg in check_study(d):
            print(f'{lvl} {d}: {msg}')
            bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)
