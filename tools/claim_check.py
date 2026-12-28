#!/usr/bin/env python3
"""
claim_check.py: the headline texts of a study must agree with what the study measured (founder, December 28, 2026,
after study #1's finding sentence said "just as often" where its own tests table showed a gap).

Three mechanical checks on finding_sentence, short_answer and quote_line:
  1. Numbers: every figure (3.9%, 39 times, 1,000 sats) must appear somewhere in the study's own record: its findings, at-a-glance
     text, other study.json text, or its tests output (outputs/tests.*). Years and the numbers 0 to 10 are skipped.
  2. Ties: a phrase that claims equality ("just as often", "equally", "no more than", "on par") needs a recorded tie in
     study.json `recorded_ties`: [{"phrase": "just as often", "test": "T3", "note": "5.6% vs 5.6%, interval includes zero"}].
     The figures can't prove it for you; the entry makes someone name the test that shows the tie.
  3. Review stamp: the three texts are hashed (`finding_hash`). The methods review entry in study.json `reviews` carries
     `finding_sha256`; if the texts changed since the stamped review, the study needs that review again (a changed finding is
     not "wording"). Stamp it with: python3 tools/claim_check.py --stamp studies/<slug> <review file name>

New studies (date from December 28, 2026) fail; older ones fail only where the study already carries the stamp and
the text moved past it, and otherwise warn.  python3 tools/claim_check.py [studies/<slug> ...]
"""
import glob, hashlib, json, os, re, sys

FROM = '2026-12-28'
FIELDS = ('finding_sentence', 'short_answer', 'quote_line')
TIE = re.compile(r"\bjust as (?:often|much|many|likely)\b|\bequally\b|\bno (?:more|less) (?:often )?than\b|\bon par\b|\bno different\b|"
                 r"\bas (?:often|common|likely) as\b", re.I)
RATIO = re.compile(r"(?:\b(?:times|twice|thrice|half|double|percent|x)|\d|[×%])\s*$", re.I)
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")


def text_of(v):
    if isinstance(v, dict): return ' '.join(text_of(x) for x in v.values())
    return v.strip() if isinstance(v, str) else ''


def finding_hash(sj):
    return hashlib.sha256('\n'.join(text_of(sj.get(f)) for f in FIELDS).encode()).hexdigest()


def numbers(t):
    out = set()
    for m in NUM.finditer(t or ''):
        s = m.group(0).rstrip(',.').replace(',', '')
        try: v = float(s)
        except ValueError: continue
        pct = t[m.end():m.end() + 1] == '%'
        if (v <= 10 and '.' not in s and not pct) or ('.' not in s and ',' not in m.group(0) and not pct and 1900 <= v <= 2100): continue
        out.add(s)
    return out


def corpus(d, sj):
    parts = [json.dumps({k: v for k, v in sj.items() if k not in FIELDS}, ensure_ascii=False)]
    for p in glob.glob(os.path.join(d, 'outputs', 'tests.*')) + glob.glob(os.path.join(d, 'outputs', 'findings.*')):
        parts.append(open(p, encoding='utf-8', errors='ignore').read())
    text = ' '.join(parts)
    # Drop only thousands separators ("1,234,567"); a comma between two cells of a CSV or a list ("0.5,12", "T1,2") must not
    # glue them into one number. The original text stays beside the stripped copy.
    stripped = re.sub(r'(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,]|\.?\d)', lambda m: m.group(0).replace(',', ''), text)
    return text + ' ' + stripped


def check_study(d):
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return []
    new = str(sj.get('date') or '') >= FROM
    out = []
    corp = corpus(d, sj)
    for f in FIELDS:
        t = text_of(sj.get(f))
        for n in sorted(numbers(t)):
            if not re.search(r'(?<![\d.])' + re.escape(n) + r'(?![\d])', corp):
                out.append(('FAIL' if new else 'WARN', f'{f}: the figure {n} is not in the findings, at-a-glance text or tests output of this study'))
        for m in TIE.finditer(t):
            if RATIO.search(t[max(0, m.start() - 12):m.start()]): continue   # "39 times as often as" is a ratio, not a tie
            ties = sj.get('recorded_ties') or []
            if not any(m.group(0).lower() in (x.get('phrase') or '').lower() and x.get('test') for x in ties):
                out.append(('FAIL' if new else 'WARN', f'{f}: "{m.group(0)}" claims a tie; add a recorded_ties entry naming the test that shows it '
                            '(or say what the figures show: "5.6% against 3.9%")'))
    stamps = [r for r in sj.get('reviews') or [] if r.get('finding_sha256')]
    h = finding_hash(sj)
    if stamps:
        if stamps[-1]['finding_sha256'] != h:
            out.append(('FAIL', 'the finding sentence, short answer or quote line changed since the last stamped methods review '
                                f'({stamps[-1].get("file", "review")}); a changed finding goes back to the methods review, then re-stamp it'))
    elif new:
        out.append(('FAIL', 'no methods review entry carries finding_sha256 (python3 tools/claim_check.py --stamp studies/<slug> <review file>)'))
    return out


def stamp(d, review_file):
    p = os.path.join(d, 'study.json')
    sj = json.load(open(p, encoding='utf-8'))
    hit = [r for r in sj.get('reviews') or [] if os.path.basename(r.get('file') or '') == os.path.basename(review_file)]
    if not hit: sys.exit(f'no review entry for {review_file} in {p}')
    hit[0]['finding_sha256'] = finding_hash(sj)
    s = open(p, encoding='utf-8').read()
    ind = 2 if s.startswith('{\n  "') else 1
    json.dump(sj, open(p, 'w', encoding='utf-8'), indent=ind, ensure_ascii=False); open(p, 'a').write('\n')
    print('stamped', hit[0]['file'], finding_hash(sj)[:12])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--stamp']: stamp(a[1], a[2]); sys.exit(0)
    bad = 0
    for d in a or sorted(os.path.dirname(p) for p in glob.glob('studies/*/study.json')):
        for lvl, msg in check_study(d):
            print(f'{lvl} {os.path.basename(d)}: {msg}'); bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)
