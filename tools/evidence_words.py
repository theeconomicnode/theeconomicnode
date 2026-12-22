#!/usr/bin/env python3
"""
evidence_words.py: wording that crosses the evidence boundary (founder, December 18, 2026; distribution/EVIDENCE-WORDS.md,
which extends distribution/VOICE.md section 5).

The blockchain records outputs, coins, blocks and fees. It does not record people, payments, prices or reasons.
A study page can be careful while a chart title, search title, summary, dataset description or reading path
written from it says more. This list catches the phrasings that did that on the site. Each entry: pattern, what
to say instead.

  python3 tools/evidence_words.py [dist]     lists hits in the built English pages (build.py --check runs it:
                                             warnings, or failures with TEN_STRICT_EVIDENCE=1)

Review records, protocols, old versions and translations are not scanned: they quote or translate earlier text.
"""
import html, os, re, sys

RULES = [
    (r"\bamounts? (?:of bitcoin )?sent\b", "amounts recorded on Bitcoin's network (an output is not necessarily a payment)"),
    (r"\bwhen people send\b|\bpeople send (?:small |large )?(?:amounts|bitcoin)\b", "amounts recorded on Bitcoin's network"),
    (r"\b(?:small |large )?bitcoin payments\b", "small on-chain amounts, or outputs"),
    (r"\bpayment evidence\b", "rounding evidence"),
    (r"\b(?:people|holders) (?:hold|held|keep|kept) (?:it|bitcoin|coins|them) longer\b", "the coin stock got older (coin age is not how long a person held)"),
    (r"\bactually (?:being )?used as money\b", "the question the study measures (for #1: are small on-chain amounts round in dollars or in bitcoin?)"),
    (r"\bpeople price (?:things )?in bitcoin\b|\bprice things in\b", "amounts are round in bitcoin (rounding is not pricing)"),
    (r"\bexpect to pay\b", "a historical association, not a forecast for the reader's next transaction"),
    (r"\bcan be measured directly\b", "what the record shows, and what it can't"),
    (r"\bhow people (?:actually )?(?:hold|spend|save)\b", "how coins move (coins are not people)"),
    (r"\blarge payment returns\b|\bpayment returns (?:large )?change\b", "a transaction sends a large amount and returns change"),
    (r"\bsize of payment\b|\bpayment sizes?\b", "output size, or transaction size"),
]
RX = [(re.compile(p, re.I), why) for p, why in RULES]
# Pages that quote old wording on purpose or discuss other people's research, and exact technical uses.
ALLOW_PAGES = ('corrections/', 'research-index/', 'methods/notes/when-a-transaction-is-not-a-payment/')
# 'recurring bitcoin payments same address': a literature-search query recorded verbatim in #13's materials (a record, not a claim).
ALLOW_TEXT = ('amounts sent to scripts', 'read "small amounts sent', 'and "large amounts sent', 'from the amount sent', 'and only then price things in',
              'recurring bitcoin payments same address')
SKIP = re.compile(r'(^|/)(reviews|protocol|v\d[^/]*|es|pt-br|zh|ja|ko|tr|vi|hi|id|de|s|og)(/|$)')


def text(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', t)
    t = re.sub(r'(?s)<!--tr-keep.*?-->', ' ', t)
    # The revision log quotes the old wording it corrected, on purpose (founder, December 19, 2026).
    t = re.sub(r'(?s)<h3 id="revisions">.*?</table></div>', ' ', t)
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))


def hits_in(s):
    out = []
    for rx, why in RX:
        for m in rx.finditer(s):
            near = s[max(0, m.start() - 20):m.end() + 20].lower()
            if not any(a in near for a in ALLOW_TEXT): out.append((m.group(0), why))
    return out


def scan(dist):
    out = []
    for root, dirs, files in os.walk(dist):
        rel = os.path.relpath(root, dist).replace(os.sep, '/')
        if rel != '.' and SKIP.search(rel):
            dirs[:] = []
            continue
        for f in files:
            if f.endswith(('.html', '.svg')) and not os.path.join(rel, f).lstrip('./').startswith(ALLOW_PAGES):
                for h, why in hits_in(text(os.path.join(root, f))):
                    out.append((os.path.join(rel, f).lstrip('./'), h, why))
    return out


# The rule behind the table (EVIDENCE-WORDS.md): a word for a person or a decision needs evidence about people or decisions.
# These only WARN, in a study's reused fields and chart captions (tools/standalone_check.py): the reviewer decides, since
# some studies do show it and "payment" can be the right word for a measured format.
NOUNS = re.compile(r"\b(?:people|users|holders|savers|buyers|sellers|spenders|payments?|payment-(?:like|shaped)|purchases?)\b", re.I)


def noun_hits(s):
    return [m.group(0) for m in NOUNS.finditer(s or '')]


REUSED = ('title', 'search_title', 'finding_sentence', 'search_description', 'reader_question', 'summary', 'short_answer')


def scan_studies(root='studies'):
    """Evidence-word hits in the reused fields of each study.json (headline, search title and description, finding
    sentence, reader question, summary), which `scan` cannot see because it reads built pages only."""
    import json
    out = []
    if not os.path.isdir(root): return out
    for d in sorted(os.listdir(root)):
        p = os.path.join(root, d, 'study.json')
        if not os.path.exists(p): continue
        sj = json.load(open(p, encoding='utf-8'))
        for f in REUSED:
            if f == 'short_answer' and str(sj.get('date') or '') < '2026-12-20':
                continue   # checked from the day the rule began (standalone_check.SHORT_FROM); older studies at their next version
            if isinstance(sj.get(f), str):
                for h, why in hits_in(sj[f]): out.append((f'studies/{d}/study.json [{f}]', h, why))
    return out


if __name__ == '__main__':
    found = scan(sys.argv[1] if len(sys.argv) > 1 else 'dist') + scan_studies()
    for p, h, why in found:
        print(f'{p}: "{h}": say {why}')
    print(f'{len(found)} evidence-wording hits')
