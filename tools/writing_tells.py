#!/usr/bin/env python3
"""
writing_tells.py: the writing habits readers hear as filler or as machine-made, found by pattern (founder, December 27, 2026,
"do it" on adopting the four ideas from the six "writing tells" cards he shared; reader_sim/NEWCOMER-WRITING.md
"Writing tells (checked)").

The check is free (no AI call) and covers only what earlier checks did not (the comparison is in NEWCOMER-WRITING.md):

  1. Filler and buzzwords          just, really, truly, very, genuinely; delve, unlock, elevate, leverage, seamless;
                                   setup phrases ("here's the thing", "the truth is"); the bare word "thing"
  2. The flip                      "It's not X, it's Y" and a full sentence followed by a verbless scrap that amends it
  3. Vague claims and closers      "a lot of", "numerous", "game-changing"; summary closers ("that's the whole playbook",
                                   "the bottom line"); generic morals
  4. Say it out loud               a stack of verbless fragments; a trailing modifier after a comma (", with examples",
                                   ", and why")

  python3 tools/writing_tells.py                  scan the built English pages in dist/, study.json reused fields, queued posts,
                                                  content banks and narration transcripts; print every FAIL-level hit and a
                                                  count of the rest
  python3 tools/writing_tells.py --all            print every hit
  python3 tools/writing_tells.py --counts         one line per text with its hit counts
  python3 tools/writing_tells.py --text "..."     check one text (a writer's pre-check)
  python3 tools/writing_tells.py --strict         exit 1 on a FAIL-level hit (build.py does not call this flag: it reads TEN_STRICT_WRITING_TELLS=1 itself)

WARN by default for everything. FAIL is reserved for patterns that are demonstrably the habit and almost never needed: the flip
and a short banned list. Even FAIL only blocks when TEN_STRICT_WRITING_TELLS=1 (the default is warn-only, founder, December 27,
2026). Review records, protocols, old versions, translations and quoted material are not scanned, as in tools/evidence_words.py;
published pages are never edited for a hit without a cost estimate to the founder (every English edit restarts translation reviews).
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (rule id, level, regex, why). Regexes run on one sentence at a time, with curly quotes made straight.
BANNED = (r"(?:delv(?:e|es|ed|ing)\b|seamless(?:ly)?\b|here's the (?:thing|kicker|catch|deal)\b|the truth is\b|"
          r"to leverage\b|leverage the\b)")
def _never_rules():
    # founder, December 31, 2026 18:26Z: phrasings readers misread are never generated (tools/reader_sim/never-phrases.json)
    try: d = json.load(open(os.path.join(ROOT, 'tools', 'reader_sim', 'never-phrases.json'), encoding='utf-8'))
    except OSError: return []
    return [('never-phrase', 'WARN', re.compile(x['pattern'], re.I), x['why'] + '; use: ' + x['use']) for x in d.get('phrases', [])]


SENTENCE_RULES = [
    ('banned-word', 'FAIL', re.compile(r"\b" + BANNED, re.I),
     'buzzword or setup phrase from the short banned list: say the plain thing, or cut it'),
    ('flip', 'FAIL', re.compile(r"\b(?:it|this|that|these|those|they)(?:'s not|'re not|\s+(?:isn't|aren't|wasn't|is not|are not|was not))\s+"
                                r"(?:just |only |merely |simply |about |a |an |the )?[^.!?;:]{2,80}?\s*[,;:\u2014\u2013-]+\s*"
                                r"(?:it|this|that|these|those|they)(?:'s|'re| is| are| was)\b", re.I),
     'the "it\'s not X, it\'s Y" flip: say what it is and stop'),
    ('filler', 'WARN', re.compile(r"\b(?:really|truly|genuinely|very|just)\b(?![-]|\s+(?:large|largest|calm|under|over|above|below|before|after|about|enough|as|north|south))", re.I),
     'filler word: cut it, or put the number it stands for'),
    ('buzzword', 'WARN', re.compile(r"\b(?:unlock(?:s|ed|ing)?\b(?!\s+(?:script|code|condition|time|height))|elevat(?:e|es|ing)\b|leverag(?:e|es|ed|ing)\b(?!\s+ratio))", re.I),
     'buzzword: say what happened in plain words'),
    ('setup-phrase', 'WARN', re.compile(r"\b(?:here's (?:why|what|the (?:twist|problem|real))|let's be (?:honest|clear|real)|the reality is|the fact is|"
                                        r"make no mistake|let me be clear|the real (?:question|story|issue) is|but here's)\b", re.I),
     'setup phrase before the point: start with the point'),
    ('bare-thing', 'WARN', re.compile(r"\bthings?\b", re.I), 'the bare word "thing": name it'),
    ('not-just', 'WARN', re.compile(r"\bnot (?:just|only|merely|simply)\b|\brather than merely\b", re.I),
     '"not just X, but Y": say what it is, then stop'),
    ('vague', 'WARN', re.compile(r"\b(?:a lot of|lots of|numerous|countless|a (?:wide range|variety|number) of|various|"
                                 r"dramatic(?:ally)?|game-?chang\w+|revolutionar\w+|in recent years|studies show|experts say|(?<!how )many (?:people|experts|studies|users))\b", re.I),
     'vague claim: replace it with a number, a date or a name'),
    ('adjective-for-number', 'WARN', re.compile(r"\b(?:huge|enormous|gigantic|massive|bad|terrible|awful|amazing|incredible)\b", re.I),
     'a size or quality adjective where a number is available: give the number'),
    ('closer', 'WARN', re.compile(r"\b(?:that's the (?:whole|entire|full) (?:playbook|story|point|game|picture|thing)|and that's (?:it|the whole|all)\b|"
                                  r"at the end of the day|\bin conclusion|the bottom line|the (?:key )?takeaway|the lesson (?:is|here)|food for thought|"
                                  r"time will tell|changes everything|stay tuned|stay curious)", re.I),
     'summary closer or generic moral: end on the strongest number or the finding'),
    ('trailing-modifier', 'WARN', re.compile(r",\s+(?:with (?:examples|details|context|caveats|more)|and (?:why|how)(?! (?:we|they|it|the|a)\b)|plus (?:examples|context)|and what (?:it means|comes next))\s*[.!?:]*\s*$", re.I),
     'a modifier trailing after a comma (", with examples", ", and why"): make it its own sentence or cut it'),
]
SENTENCE_RULES += _never_rules()
# A short sentence that starts "Not ..." right after a full sentence is the scrap of the flip.
SCRAP = re.compile(r"^Not\b(?! (?:financial|investment|legal|tax) advice|all\b|every\b|only\b|just\b|yet\b)[^.!?]{0,40}[.!?]?$")
AUX = re.compile(r"\b(?:is|are|was|were|be|been|has|have|had|do|does|did|can|could|will|would|may|might|must|should|rose|fell|grew|ran|saw|got|went|came|left|held|paid|sent|spent|took|gave|made|kept|won|lost)\b", re.I)
FRAGMENT_MAX_WORDS = 4
FRAGMENT_RUN = 3
VERBISH = re.compile(r"\b(?:is|are|was|were|be|been|has|have|had|do|does|did|can|could|will|would|may|might|must|should|"
                     r"rose|fell|grew|ran|saw|got|went|came|left|held|paid|sent|spent|took|gave|made|kept|won|lost)\b|\w{3,}ed\b", re.I)

SKIP = re.compile(r'(^|/)(reviews|protocol|v\d[^/]*|es|pt|pt-br|zh|ja|ko|tr|vi|hi|id|de|s|og|corrections|research-index)(/|$)')
REUSED = ('title', 'search_title', 'finding_sentence', 'search_description', 'reader_question', 'summary', 'short_answer')


def norm(s):
    return (s or '').replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')


def sentences(line):
    line = re.sub(r'\s+', ' ', norm(line)).strip()
    line = re.sub(r'\b(U\.S|U\.K|Fig|No|vs|e\.g|i\.e|etc|St|Mr|Dr|approx)\.(?=\s)', lambda m: m.group(1) + '\u2024', line)
    return [s.strip().replace('\u2024', '.') for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"\'(\d])', line) if s.strip()]


STOP = set("the a an of to in on and or is are was were it its this that these those as for with by at from be been not no we our they their there than then so but if".split())


def restates(prev, last):
    """True when the last sentence of a paragraph mostly repeats the words of the one before it (content-word overlap of 60% or more)."""
    a = {w for w in re.findall(r"[a-z']+", prev.lower()) if w not in STOP}
    b = {w for w in re.findall(r"[a-z']+", last.lower()) if w not in STOP}
    return len(b) >= 4 and len(last.split()) >= 6 and len(a & b) / len(b) >= 0.6


def check_text(text):
    """-> [(level, rule, matched text, why)] for one text (lines are checked one by one; a line is a paragraph, a bullet or a heading)."""
    out = []
    for line in re.split(r'\n+', text or ''):
        sents = sentences(line)
        for i, s in enumerate(sents):
            for rule, level, rx, why in SENTENCE_RULES:
                if rule == 'adjective-for-number' and re.search(r'\d', s): continue   # a number is already given
                for m in rx.finditer(s):
                    out.append((level, rule, s[max(0, m.start() - 25):m.end() + 25].strip(), why))
            # flip, second half: a full sentence, then a short "Not ..." scrap
            if i and len(s.split()) <= 6 and SCRAP.match(s) and not AUX.search(s) and not any(re.search(r'(?:ed|ing)$', w.strip('.,;!?')) for w in s.split()[2:]) and len(sents[i - 1].split()) >= 5 and not sents[i - 1].endswith('?'):
                out.append(('FAIL', 'flip', (sents[i - 1][-40:] + ' ' + s).strip(),
                            'a full sentence then a verbless scrap that amends it: say what it is and stop'))
            # "It's not X." then "It's Y." as two sentences
            if i and re.match(r"(?:It|This|That)(?:'s|\s+is)\b(?!\s+not\b)", s) and re.match(r"(?:It|This|That)(?:\s+(?:isn't|is not|is no)|'s not|\s+is\s+not)\b", sents[i - 1]):
                out.append(('FAIL', 'flip', (sents[i - 1][-50:] + ' ' + s[:40]).strip(), 'the "It\'s not X. It\'s Y." flip: say what it is and stop'))
        # a closing sentence that restates the one above it: cut it (the "explains what the sentence above already showed" test)
        if len(sents) >= 3 and restates(sents[-2], sents[-1]):
            out.append(('WARN', 'restating-closer', sents[-1][:70], 'the last sentence repeats the one above it: cut it and end on the finding'))
        run = 0
        for s in sents + ['']:
            w = s.split()
            if s and len(w) <= FRAGMENT_MAX_WORDS and not VERBISH.search(s):
                run += 1
            else:
                if run >= FRAGMENT_RUN:
                    out.append(('WARN', 'fragment-stack', f'{run} verbless fragments in a row', 'say it out loud: give each a verb'))
                run = 0
    return out


# ---- sources ----
def page_lines(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'(?s)<(script|style|svg|nav|footer|header|blockquote|q|code|pre|dfn)\b.*?</\1>', ' ', t)
    t = re.sub(r'(?s)<!--.*?-->', ' ', t)
    t = re.sub(r'(?s)<h3 id="revisions">.*?</table></div>', ' ', t)
    m = re.search(r'(?s)<main\b.*?</main>', t)
    t = m.group(0) if m else t
    t = re.sub(r'(?i)</?(?:p|div|li|h[1-6]|tr|td|th|section|article|figcaption|br|ul|ol|table|details|summary)\b[^>]*>', '\n', t)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'[ \t]+([.,;:!?])', r'\1', html.unescape(t))


def scan_pages(dist):
    out = {}
    for root, dirs, files in os.walk(dist):
        rel = os.path.relpath(root, dist).replace(os.sep, '/')
        if rel != '.' and SKIP.search(rel):
            dirs[:] = []
            continue
        for f in files:
            if f.endswith('.html') and f != '404.html':
                key = ('page: /' + rel + '/').replace('/./', '/').replace('//', '/')
                hits = check_text(page_lines(os.path.join(root, f)))
                if hits: out[key] = hits
    return out


def scan_study_fields(root=None):
    out = {}
    root = root or os.path.join(ROOT, 'studies')
    for d in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        p = os.path.join(root, d, 'study.json')
        if not os.path.exists(p): continue
        sj = json.load(open(p, encoding='utf-8'))
        hits = []
        for f in REUSED:
            if isinstance(sj.get(f), str): hits += check_text(sj[f])
        if hits: out[f'study fields: {d}'] = hits
    return out


def _toml_texts(path):
    try:
        import tomllib
        d = tomllib.load(open(path, 'rb'))
    except Exception as e:
        print(f'WARNING: writing_tells could not read {path}: {e}', file=sys.stderr)
        return []
    texts = []
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == 'text' and isinstance(v, str): texts.append(v)
                else: walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d)
    return texts


def scan_posts():
    out = {}
    q = os.path.join(ROOT, 'distribution', 'queue')
    for d in sorted(os.listdir(q)) if os.path.isdir(q) else []:
        p = os.path.join(q, d, 'post.toml')
        if os.path.exists(p):
            hits = sum((check_text(t) for t in _toml_texts(p)), [])
            if hits: out[f'post: {d}'] = hits
    b = os.path.join(ROOT, 'distribution', 'bank')
    for f in sorted(os.listdir(b)) if os.path.isdir(b) else []:
        if f.endswith('.toml'):
            hits = sum((check_text(t) for t in _toml_texts(os.path.join(b, f))), [])
            if hits: out[f'bank: {f}'] = hits
    return out


def scan_narration():
    out = {}
    m = os.path.join(ROOT, 'media')
    for d in sorted(os.listdir(m)) if os.path.isdir(m) else []:
        p = os.path.join(m, d, 'transcript.txt')
        if os.path.exists(p):
            hits = check_text(open(p, encoding='utf-8').read())
            if hits: out[f'narration: {d}'] = hits
    return out


def scan_all(dist=None):
    dist = dist or os.path.join(ROOT, 'dist')
    out = {}
    if os.path.isdir(dist): out.update(scan_pages(dist))
    out.update(scan_study_fields()); out.update(scan_posts()); out.update(scan_narration())
    return out


def main(argv):
    if '--text' in argv:
        hits = check_text(argv[argv.index('--text') + 1])
        for lvl, rule, ctx, why in hits: print(f'{lvl} [{rule}] "{ctx}": {why}')
        print(f'{len(hits)} writing-tell hit(s)')
        return 1 if '--strict' in argv and any(h[0] == 'FAIL' for h in hits) else 0
    args = [a for a in argv if not a.startswith('--')]
    found = scan_all(args[0] if args else None)
    fails = warns = 0
    by_rule = {}
    for key, hits in found.items():
        for lvl, rule, ctx, why in hits:
            by_rule[rule] = by_rule.get(rule, 0) + 1
            if lvl == 'FAIL': fails += 1
            else: warns += 1
            if lvl == 'FAIL' or '--all' in argv:
                print(f'{lvl}: {key}: [{rule}] "{ctx}": {why}')
    if '--counts' in argv:
        for key, hits in sorted(found.items(), key=lambda kv: -len(kv[1])):
            c = {}
            for _, rule, _, _ in hits: c[rule] = c.get(rule, 0) + 1
            print(f'{len(hits):4d}  {key}  ' + ', '.join(f'{r} {n}' for r, n in sorted(c.items(), key=lambda x: -x[1])))
    print(f'{fails} FAIL-level and {warns} WARN-level writing-tell hits in {len(found)} texts; by rule: ' +
          ', '.join(f'{r} {n}' for r, n in sorted(by_rule.items(), key=lambda x: -x[1])))
    return 1 if '--strict' in argv and fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
