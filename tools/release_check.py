#!/usr/bin/env python3
"""
release_check.py: the gate every study passes before publication (#83 + #90). Read-only.

  python3 tools/release_check.py studies/<slug>

Checks, in order. Any FAIL blocks publication; WARN needs a written reason in the study's responses.
  1. Layout: required files present (see tools/STUDY-PACKAGE.md).
  2. Findings index: study.json has every required field.
  3. Protocol: protocol.md hashes to the sha256 in study.json, and a .ots proof sits beside it.
  4. Reproducibility: code/rebuild.py, run in a fresh temporary folder with no network variables, recreates outputs/ byte for byte.
  5. Data documentation: every CSV in data/ is described in data/README.md.
  6. Privacy and leaks: no machine paths, usernames, RPC files, IPs, txids/addresses-looking strings or keys anywhere in the package.
  7. Reviews: at least two reviews and a responses file.
  8. Licence: LICENSE.md present and names CC BY 4.0, MIT and CC0 (template in LICENSING.md).
  9. Ledger: the protocol's sha256 (or protocol.manifest_sha256 for a batch) is on protocol-ledger/ledger.csv (WARN if not).
 10. Deposit metadata: zenodo.json and CITATION.cff exist and match study.json (tools/zenodo_meta.py; the Zenodo standard).
     Rerun files, for packages revised on or after December 30, 2026: README.md and codecheck.yml exist and match the
     package (tools/rerun_meta.py), so a stranger can rerun the tables and charts without asking us anything.
 11. Key chart: study.json key_chart names a published chart in outputs/ (not a latest-data chart) with a caption and alt text;
     it is the research register's thumbnail.
 12. Freshness: with a "freshness" block, data/latest/status.json (tools/freshness/check.py --apply) is within tolerance
     and its data end no more than 13 days ago (pipeline-plan: data current within a week). No block: FAIL, unless
     "freshness_pending" gives a reason and what would unblock it (WARN); studies published or booked by Dec 18,
     2026 WARN until their next version (FRESHNESS_BEFORE_RULE).
 13. Prior work: study.json prior_work lists every source the novelty and comparison claims rely on, each with status
     "read" (the full text read and assessed; an abstract or a replication package alone does not count, founder Dec 13, 2026) and how it was read. Any source not read,
     or a page that still says something is unread or still to read, blocks publication. Literature standard (founder,
     Dec 13, 2026): work whose full text we could not obtain goes in literature_search.not_included, is never cited or
     linked, and never also in prior_work; no page claims a complete review. WARN without per-source comparison fields
     or a literature_search record.
 14. Reading structure: layers 2 and 3 sit in disclosures closed by default, and the page has the <!-- where-next -->
     marker after layer 1; the page leads with the title, at most one short lede (no label, no "study", not repeating the title), "The finding in one sentence", then
     "In 30 seconds" as the single results summary, then the layers menu; no "In plain language" block; the technical
     summary (id="technical-summary") opens layer 2; the research outcome line and study metadata sit in layer 2
     (tools/STUDY-PACKAGE.md, "Reading structure"; founder, Dec 12, 2026).
 15. Layer 1 tells the story, not the process: no audit or process wording (protocol, timestamps, hashes, red team,
     AI reviews, confirmatory/exploratory scans, pre-registration, frozen runs) outside the collapsed disclosures. The
     outcome line, its explanation and the study metadata go in layer 2; the audit trail in layer 3.
 16. Links: every other report, page, author or source the page names is linked wherever it is mentioned. study.json
     "mentions" lists each one ({name, text: [the names used on the page], url}); every paragraph, list item, table
     cell or heading that names one must link to its url, and every references/sources entry needs a url, doi or arxiv.
 17. Open links: no link into the private research repository, and no GitHub browse link (tree/blob) for study
     materials: data, code, protocol and reviews are linked on this site (/research/<slug>/materials/), so every
     link opens without an account or sign-in.
 18. Related research: study.json states the study's place in the research. "themes": {question (one of site.json
     research_themes.questions), mechanism: [..], measurement: [..]}. "related": a list of {study (id or slug in
     studies.json), relation (builds_on, tests, contrasts_with, provides_context, part_of_theme), note (one plain line
     saying how they relate)}; an empty list states that nothing genuinely relates. Never force a link.
 20. Connections: study.json "connections" is a list (empty = none, never forced) of {id, study (an EARLIER published
     study in studies.json), question (an untested link between this result and that study, ending in "?")}. Shown
     as "Possible connections (untested)" before Where to go next; filed into idea intake at publication. Missing
     field = FAIL (state none with []). Connections join next questions in check 19's distinctness test.
 21. Lineage and dependencies (founder, Dec 11): each open_questions and connections entry carries "origin" {type, ref?}
     with type one of site.json question_origins (connections default to several_studies); "depends_on" lists what the
     study builds on from earlier studies: [{kind: measure | dataset | finding, id, study, note}] ([] = nothing beyond
     its own data and the measures it lists). Missing origin or depends_on = WARN; an unknown type or kind = FAIL.
 19. Next questions are distinct (WARN): each study.json open_questions entry is compared with every other study's in
     studies/; a near-repeat (half or more of its content words shared) is flagged. Rewrite it as a different angle,
     or, if this study answers the other's question, use "addresses" instead (research workflow, founder Dec 11).
     "measures": the shared measure ids it reports (measures.json; /methods/measures/). "open_questions": [{id, text}]
     with stable ids (kebab-case) for its next questions, [] if none; "addresses" (optional): [{study, question}] naming
     an earlier study's open question this one takes up, so that study shows "Further studied in" under it.
     "findings": [{id, text, kind (observation, classification, interpretation, inference), status (supported,
     replicated, qualified, contradicted, unresolved)}] with stable ids (the ledger's, e.g. F1, N1, I3); shown in layer 2
     only. A related entry that replicates, qualifies or contradicts may name the target's "findings" ids, which sets
     their public status. "what_it_adds": one plain sentence, word for word in the methods layer (layer 2) under
     <h3>What this adds to earlier work</h3>, whose section links the closest earlier work inline; no broader than the
     prior-work review supports (originality standard, founder Dec 12, 2026: no "first" unless the literature review
     supports it; say what TEN adds: updated evidence, a different measurement, a new comparison, an economic
     interpretation or a challenge to an earlier result). "changelog" entries need date, type, text, why and affects_conclusion.
 15. Embed links: every reusable chart (study.json charts and key_chart, image files in outputs/) names the <figure id>
     it is drawn in ("figure"), and that figure is on the page, so build.py puts "Embed this chart" directly under it.
 22. Search title and description: study.json "search_title" (at most 60 characters, no brand) is Google's title and
     the headline ("title") is at most 60 characters too (founder, Dec 14, 2026); "search_description" (70-160 characters) is what Google and social cards show:
     the question or the finding, its key qualification, its scope; never the method, never stronger than the
     evidence (SEARCH-METADATA.md). Missing, wrong length, process wording, a filler word ending the search title
     ("…? Evidence") or promotional/overclaiming words ("proves", "debunks", "shocking") = FAIL. WARN if the page links
     to no glossary definition or methods note (SEO rules, founder Dec 18, 2026).
 24. Plain top (founder, Dec 13, 2026: "we must remain accessible and true to charter"): the title, "The finding in one
     sentence" and "In 30 seconds" must work for a newcomer (PLAYBOOK 7c three-reader test). No technical term from
     PLAIN_TOP_TERMS there unless it is explained where it appears, marked <dfn>term</dfn>; no sentence over 45 words
     (WARN over 35); every number in a sentence that a newcomer can read without a key. Technical wording goes in layer 2.
     "In 30 seconds" aims for about 120 words in three or four points (WARN over 150; founder, Dec 13, 2026: a target,
     not a ceiling); no process history there.
 23. Signature (founder, Dec 13, 2026): SHA256SUMS lists every package file and SHA256SUMS.sig verifies against
     static/allowed_signers (tools/sign.py). Not signed = WARN; a stale or bad signature = FAIL (sign again).
Local full-node verification (scan rerun) is separate and recorded in study.json provenance; this check never needs a node.
 25. What survives (founder decision, Dec 13, 2026): study.json "robustness" lists, for every finding in findings[], the
     reasonable alternatives tried (time window, sample definition, measurement, aggregation, missing data or measurement
     error) as [{finding, alternative, result, note}], result one of holds / weakens / fails / not tested, each with a note.
     build.py shows it as a table in "Methods and full results". FAIL when missing or incomplete, from study #20 onward;
     studies published before the rule (#1 to v1.1, #9 v1, #16 to v2.2) WARN until their next version.
 26. Cross-study consistency (founder decision, Dec 13, 2026): every figure this study reuses from another study, and
     every figure reused from this study in other studies, site pages, study.json related/connections notes and posts,
     matches its source study (tools/consistency_check.py; rounding to fewer decimals allowed). FAIL on any mismatch.
 27. Email digest wording (founder, Dec 14, 2026): the study.json fields the weekly email uses (reader_question,
     finding_sentence, why_it_matters, does_not_show) are plain: no technical term or process wording from the page-top
     list (tools/plain_words.py), no result label, no sentence over 35 words (tools/distribute/digest.py
     study_email_errors). FAIL otherwise, so the Monday digest never carries protocol language. WARN (founder,
     Dec 20, 2026, simulated email journey) when why_it_matters or does_not_show is more than one sentence or over 25
     words, or an email field carries a phrase simulated subscribers tripped on (plain_words.EMAIL_TRIP_PHRASES).
 28. DOI (founder decision, Dec 15, 2026: "keep a DOI on every release"): a study that is live (published in
     studies.json) carries a Zenodo DOI in study.json and studies.json. The DOI is minted after publication by
     distribution-zenodo.yml, so a study published in the last DOI_GRACE_DAYS days WARNs; after that a missing DOI
     FAILs (the deposit workflow missed it: dispatch it, RUNBOOK "Publish a study" step 8). Not yet published = PASS.
 29. Responses to prior work (founder, Dec 16, 2026): every prior_work entry records how this study responds to the work:
     "relation" (agrees, replicates, extends, qualifies, contradicts, method, context; tools/research_index.py RELATIONS)
     and "comparison" (one plain sentence on how our result relates to theirs). Both appear on the research index
     (/research-index/) under the work. Studies published or in a release pull request before the rule WARN until their
     next version; all others FAIL. Every prior_work and not_included source also needs a research-index.json row
     (build.py --check).
 30. Explorer theme (founder, Dec 17, 2026): the study has one primary theme in explorer-themes.json, the editorial theme
     registry of the research explorer, and that theme sits under the study's themes.question. The entry is added in
     the pull request that publishes the study (never earlier: the slug would show an unpublished finding).
 31. Release preflight (founder, Dec 19, 2026): until a study's launch is packaged, `package.py --preflight` passes
     (editorial fields on the page, content bank rules and standards stamp, estimated narrated-video length, Shorts).
 32. Media data (founder, Dec 19, 2026): an upcoming study keeps its video slides and Shorts scripts in
     distribution/media/<slug>.toml, outside the signed package (WARN while study.json still has them).
 33. Expert layers (founder, Dec 20, 2026, after the simulated expert-reader audit; tools/STUDY-PACKAGE.md "Reading
     structure" and "Study at a glance"). One line, WARN only for now, listing what an expert reader would trip on:
     the version in the page's top line, in study.json and in any citation disagree; a hand-written "How to cite"
     instead of the <!-- how-to-cite --> marker build.py fills, or no citation at all; an audit-trail row that still says "Pending" or "to
     follow"; no study.json at_a_glance, or one without its required fields (the result names its interval or says
     there is none); "Research materials, code and data" not opening with "Data and code", or the approval row not
     worded "Editor's approval to publish" and last; no "Data source and extraction" section in "Methods and full
     results"; clock times to the second, "fast-tracked" or "95% range" in page text, a protocol code in a heading; no line
     on multiple tests. It becomes FAIL for new studies by a separate founder decision.
 34. Article voice (founder, Dec 20, 2026, after the simulated voice read; distribution/READING-ORDER.md "Voice"): WARN
     when the article carries a general disclaimer (any mention of "bitcoin as an investment", "financial advice" or
     "investment advice").
     The site footer carries it once; limits in the article are about this finding.
     Also WARN (founder, Dec 20, 2026, after the writing audit; distribution/READING-ORDER.md "House voice"): a point of
     "In 30 seconds" or an article paragraph before "Questions" with more than four figures (years and the base of a
     worked example, "picture 100", "for every 10", not counted), a range in the article ("range 46% to 104%",
     "95% interval", "21% to 46%"), or a finding sentence with a unit or method word ("beyond chance", "for the amount
     held", "same-age", "sats", "BTC").
 35. Main chart note (founder approval, Dec 20, 2026, chart audit; distribution/READING-ORDER.md "Charts"): WARN when
     the note under the article's first chart passes 60 words. Aim for about 40, starting with what to look at.
 36. Key chart form (same approval; tools/STUDY-PACKAGE.md "Chart rules from the reader tests"): WARN when the key
     chart is not the simplest honest picture, a few bars or one line with the number in the title: more than 7 bars or
     cells, more than two lines, a scatter or long dot plot, a multiplying scale, or no number in the title
     (tools/standalone_check.py key_chart_form). The same standalone check now also warns, inside check "standalone
     reused texts", on words in the plot that newcomers stopped at, a number axis that runs backwards, a colour outside
     tools/chart_palette.py and a page chart title that differs from the title in the image.
"""
import datetime as dt, glob, hashlib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_check import rebuild
import zenodo_meta
import rerun_meta
import sign

REQ_FILES = ['index.html', 'study.json', 'data/README.md', 'code/rebuild.py', 'protocol/protocol.md',
             'protocol/protocol.md.ots', 'reviews/responses.md', 'LICENSE.md']
REQ_FIELDS = ['id', 'slug', 'title', 'version', 'date', 'question', 'short_answer', 'finding_type', 'outcome', 'unit',
              'population', 'period', 'claim_type', 'territory', 'provenance', 'protocol', 'reviews', 'limitations']
LEAK = [(r'/home/[a-z]', 'machine path'), (r'\bosuser\b', 'username'), (r'\.scanner_rpc|\.cookie\b|rpcpassword|rpcauth', 'RPC credential reference'),
        (r'\b(?:\d{1,3}\.){3}\d{1,3}\b', 'IP address'), (r'\b[0-9a-f]{64}\b', '64-hex string (txid/block hash/sha256: confirm it is a published hash)'),
        (r'\b(bc1[ac-hj-np-z02-9]{11,71}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})\b', 'Bitcoin address'), (r'sk-[A-Za-z0-9_-]{20,}', 'API key')]

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

UNREAD_ON_PAGE = re.compile(r"still to read|not yet (?:been )?read|haven[\u2019']t (?:yet )?(?:been )?read|have not (?:yet )?(?:been )?read|unread|"
                            r"could not be (?:read|retrieved)|read only (?:through|via|in) (?:summar|abstract)", re.I)

COMPLETE_CLAIM = re.compile(r"(?:comprehensive|complete|exhaustive|systematic) (?:literature )?review|all (?:the )?(?:relevant )?(?:prior|earlier|previous) (?:work|research|studies)", re.I)

def prior_work_warnings(meta):
    """Check 13 (warnings): the literature standard's comparison fields and search record (founder, Dec 13, 2026)."""
    w = []
    for p in meta.get('prior_work') or []:
        if isinstance(p, dict) and not p.get('comparison'):
            w.append(f'{str(p.get("citation"))[:50]}: no comparison (data, period, method, finding, how this study compares)')
    if not meta.get('literature_search'):
        w.append('no literature_search record (date, where, terms, not_included)')
    return w

def prior_work_errors(meta, page_text):
    """Check 13: the literature comparison must be finished before publication."""
    errs = []
    pw = meta.get('prior_work')
    if not isinstance(pw, list) or not pw:
        errs.append('study.json has no prior_work list (each source the novelty and comparison claims rely on)')
    else:
        for i, e in enumerate(pw):
            e = e if isinstance(e, dict) else {}
            name = str(e.get('citation') or f'entry {i + 1}')[:60]
            if e.get('status') != 'read':
                errs.append(f'{name}: status {e.get("status")!r}, must be "read"')
            if not e.get('how'):
                errs.append(f'{name}: no "how" (how the full text was read)')
    # Literature standard (founder, Dec 13, 2026): work not obtained in full is listed under literature_search.not_included
    # and never cited or relied on; the page never claims the review is complete.
    for x in ((meta.get('literature_search') or {}).get('not_included') or []):
        if x.get('url') and x['url'] in (page_text or ''):
            errs.append(f'{str(x.get("citation"))[:60]}: listed as not included (full text unavailable) but linked on the page')
        if any(x.get('citation') == p.get('citation') for p in (pw if isinstance(pw, list) else [])):
            errs.append(f'{str(x.get("citation"))[:60]}: in both prior_work and not_included')
    c = COMPLETE_CLAIM.search(page_text or '')
    if c:
        errs.append(f'index.html claims a complete literature review: "{c.group(0)}"')
    m = UNREAD_ON_PAGE.search(page_text or '')
    if m:
        errs.append(f'index.html still says "{m.group(0)}"')
    return errs

def structure_errors(page_text):
    """Check 14: the standard reading structure (technical summary and layers 2-3 collapsed, where-next after layer 1)."""
    t = page_text or ''
    errs = []
    # founder, Dec 12, 2026: the technical summary opens layer 2; layer 1's top is the finding in one sentence, then
    # "In 30 seconds" as the single results summary (no lede restating the answer, no "In plain language" block)
    ev = re.search(r'<details class="layer"[^>]*\bid="evidence"[^>]*>', t)
    ts = t.find('id="technical-summary"')
    if ts < 0:
        errs.append('no technical summary (id="technical-summary") at the start of layer 2')
    elif not ev or ts < ev.start():
        errs.append('the technical summary belongs at the start of layer 2, not in the article')
    l1 = layer1_html(t)
    if re.search(r'<h[23][^>]*>\s*In plain language\s*</h[23]>', l1):
        errs.append('no "In plain language" block at the top: "In 30 seconds" is the single results summary')
    ledes = re.findall(r'<p class="lede"[^>]*>(.*?)</p>', l1, re.S)
    if len(ledes) > 1:
        errs.append('at most one lede paragraph; the answer comes in "The finding in one sentence"')
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    for lede in ledes:  # founder, Dec 12, 2026: no labels, no "study", no repeat of the title's question
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', lede)).strip()
        if re.search(r"reader'?s question|\bthis study\b|\bthe study\b", txt, re.I):
            errs.append('the lede has no label ("The reader\'s question") and does not call the page "a study"')
        if h1 and re.sub(r'<[^>]+>', '', h1.group(1)).strip().lower() in txt.lower():
            errs.append('the lede repeats the title\'s question')
    for lid, name in (('evidence', 'layer 2'), ('materials', 'layer 3')):
        m = re.search(rf'<details class="layer"[^>]*\bid="{lid}"[^>]*>', t)
        if not m:
            errs.append(f'{name} is not a <details class="layer" id="{lid}"> disclosure')
        elif re.search(r'\bopen\b', m.group(0)):
            errs.append(f'{name} must be closed by default')
    if re.search(r'<span class="label">[^<]*\boptional\b', t, re.I):
        errs.append('layer labels read "Layer 2" and "Layer 3", without "optional" (founder, Dec 12, 2026)')
    fs = t.find('<h2>The finding in one sentence</h2>')
    if fs < 0:
        errs.append('no "The finding in one sentence" section')
    elif (lay := t.find('<nav class="layers"')) >= 0 and lay < fs:
        errs.append('the page must lead with "The finding in one sentence", before the layers menu')
    s30 = t.find('<h2>In 30 seconds</h2>')
    if s30 < 0:
        errs.append('no "In 30 seconds" section')
    elif fs >= 0 and (s30 < fs or (0 <= t.find('<nav class="layers"') < s30)):
        errs.append('"In 30 seconds" follows "The finding in one sentence", before the layers menu')
    if 'class="outcome"' in layer1_html(t):
        errs.append('the research outcome line belongs in layer 2 ("What the research outcome means"), not at the top')
    wn = t.find('<!-- where-next -->')
    if wn < 0:
        errs.append('no <!-- where-next --> marker')
    elif (ev := t.find('id="evidence"')) >= 0 and wn > ev:
        errs.append('<!-- where-next --> must come after layer 1, before layer 2')
    return errs

from plain_words import AUDIT_WORDING, PLAIN_TOP_TERMS, PLAIN_TOP_RE, PAGE_TOP_RE  # noqa: E402  (shared with the email digest)


FINDING_MAX_WORDS = 30  # founder, December 13, 2026: hard limit


def plain_top(page_text):
    """Check 24: plain-language top. Returns (errors, warnings)."""
    t = page_text or ''
    errs, warns = [], []
    i = t.find('The finding in one sentence')
    j = t.find('<nav class="layers"')
    if i < 0 or j < i:
        return ['cannot find "The finding in one sentence" ... layers menu'], []
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    top = (h1.group(1) if h1 else '') + ' . ' + t[i:j]
    defined = {_term_key(m.group(0)) for d in re.findall(r'<dfn>(.*?)</dfn>', top, flags=re.S) for m in PAGE_TOP_RE.finditer(html.unescape(re.sub(r'<[^>]+>', ' ', d)))}
    top = re.sub(r'<dfn>.*?</dfn>', ' ', top, flags=re.S)
    top = re.sub(r'</(?:h[1-6]|li|p|b)>', lambda m: '. ' if m.group(0) != '</b>' else ' ', top)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', top))
    text = re.sub(r'(?:\s*\.\s*){2,}', '. ', text)
    hits = sorted({m.group(0).lower() for m in PAGE_TOP_RE.finditer(text) if _term_key(m.group(0)) not in defined})   # a title may name a term the top then explains
    if hits:
        errs.append('technical term(s) at the top without a plain explanation (<dfn>): ' + ', '.join(hits))
    for sent in re.split(r'(?<=[.!?])\s+(?=[A-Z])|(?<=[;:])\s+', re.sub(r'\s+', ' ', text).replace('The finding in one sentence. ', '').replace('In 30 seconds. ', '')):
        n = len(sent.split())
        if n > 45: errs.append(f'sentence of {n} words at the top: "{sent[:70]}…"')
        elif n > 35: warns.append(f'long sentence at the top ({n} words): "{sent[:60]}…"')
    # Founder, Dec 13, 2026: "The finding in one sentence" holds exactly one plain, general sentence of at most
    # FINDING_MAX_WORDS words, for curious general readers; "In 30 seconds" and the article carry the context.
    m1 = re.search(r'The finding in one sentence</h2>(.*?)</section>', t, re.S)
    if m1:
        fs = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m1.group(1)))).strip()
        ns = len(re.findall(r'[.!?](?=\s+[A-Z]|$)', fs))
        if ns != 1: errs.append(f'"The finding in one sentence" holds {ns} sentences: write one plain sentence (context goes in "In 30 seconds")')
        elif len(fs.split()) > FINDING_MAX_WORDS: errs.append(f'the one-sentence finding is {len(fs.split())} words: the limit is {FINDING_MAX_WORDS}; keep it general (context goes in "In 30 seconds")')
    k = t.find('<h2>In 30 seconds</h2>')
    if k >= 0:
        sec = t[k + len('<h2>In 30 seconds</h2>'):t.find('</section>', k) if t.find('</section>', k) > k else j]
        n = len(html.unescape(re.sub(r'<[^>]+>', ' ', sec)).split())
        if n > SUMMARY_WARN_WORDS:
            warns.append(f'"In 30 seconds" is {n} words: aim for about {SUMMARY_TARGET_WORDS} in three or four points '
                         '(the finding, the qualification that changes its reading, what it means); longer only where '
                         'the finding genuinely needs it. Process history belongs in the article or layer 2.')
    return errs, warns

# "In 30 seconds" length (founder, Dec 13, 2026, after the site UI/UX audit): a target, not a ceiling, so a WARN only.
SUMMARY_TARGET_WORDS = 120
SUMMARY_WARN_WORDS = 150


def layer1_html(page):
    """Layer 1 markup: <main> without <details> disclosures, scripts and styles."""
    m = re.search(r'<main\b[^>]*>(.*)</main>', page or '', re.S | re.I)
    t = m.group(1) if m else (page or '')
    t = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', t)
    out, depth = [], 0
    for tok in re.split(r'(?i)(<details\b[^>]*>|</details>)', t):
        low = tok.lower()
        if low.startswith('<details'): depth += 1
        elif low == '</details>': depth = max(0, depth - 1)
        elif depth == 0: out.append(tok)
    return ''.join(out)

def layer1_text(page):
    """Visible text of layer 1: <main> without <details> disclosures (summary, layers 2-3), scripts and styles."""
    m = re.search(r'<main\b[^>]*>(.*)</main>', page or '', re.S | re.I)
    t = m.group(1) if m else (page or '')
    t = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', t)
    out, depth = [], 0
    for tok in re.split(r'(?i)(<details\b[^>]*>|</details>)', t):
        low = tok.lower()
        if low.startswith('<details'): depth += 1
        elif low == '</details>': depth = max(0, depth - 1)
        elif depth == 0: out.append(tok)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ''.join(out)))

def layer1_errors(page):
    """Check 15: process and audit wording stays out of the main reading path."""
    t = layer1_text(page)
    hits = []
    for m in AUDIT_WORDING.finditer(t):
        hits.append(f'"{m.group(0)}" in "…{t[max(0, m.start() - 40):m.end() + 30].strip()}…"')
    if hits:
        return ['process/audit wording in layer 1 (move it to layer 2 or 3): ' + '; '.join(hits[:5])]
    return []

def layer1_glossary_errors(page):
    """Check 24b (founder, Dec 16, 2026: "the reading standard must be applied to entire level 1"): every technical term
    in the article (PLAIN_TOP_TERMS + BITCOIN_TOP_TERMS) is explained where it first appears, marked <dfn>term</dfn>
    with the gloss beside it, at or before its first plain use. A gloss given once covers the rest of the article."""
    h = layer1_html(page)
    a = h.find('<div id="article">'); h = h[a:] if a >= 0 else h
    h = h.split('<!-- where-next -->')[0]
    h = re.sub(r'(?is)<figure\b.*?</figure>|<svg\b.*?</svg>', ' ', h)   # chart text is checked with the chart notes, not here
    glossed, errs = set(), []
    for tok in re.split(r'(?is)(<dfn>.*?</dfn>)', h):
        if tok.lower().startswith('<dfn>'):
            for m in PAGE_TOP_RE.finditer(html.unescape(re.sub(r'<[^>]+>', ' ', tok))):
                glossed.add(_term_key(m.group(0)))
            continue
        txt = html.unescape(re.sub(r'<[^>]+>', ' ', tok))
        for m in PAGE_TOP_RE.finditer(txt):
            k = _term_key(m.group(0))
            before, after = txt[max(0, m.start() - 2):m.start()], txt[m.end():m.end() + 14]
            if k not in glossed and (before.endswith('(') or re.search(r'(?i)\(\s*technically\b[^()]*$', txt[max(0, m.start() - 60):m.start()]) or re.match(r'\s*\)|"?\s*(?:\(|,\s+(?:a|an|the|which|meaning|that is)\b|\s+(?:is|are|means)\b|:)', after)):
                glossed.add(k)   # explained in words on the spot: "typical (median)", "velocity, a measure of ...", "(Technically, ...)"
                continue
            if k not in glossed:
                errs.append(f'"{m.group(0)}" in "…{re.sub(chr(92) + "s+", " ", txt[max(0, m.start() - 40):m.end() + 30]).strip()}…"')
                glossed.add(k)   # report each term once
    return errs

def _term_key(w):
    w = w.lower()
    return re.sub(r'(?:es|s)$', '', w) if len(w) > 4 else w

RHYTHM_GAP = 500   # words

def rhythm_warnings(page):
    """Chart rhythm (founder, Dec 12, 2026; STUDY-PACKAGE "Chart rhythm"): about one chart per 450 words of layer 1, and
    no run of more than about 500 words without one. Counted from the top to the "Questions" section. A warning only."""
    t = layer1_html(page).split('<h2>Questions</h2>')[0]
    parts = re.split(r'(?is)<figure\b.*?</figure>', t)
    words = [len(re.sub(r'<[^>]+>', ' ', x).split()) for x in parts]
    charts, total = len(parts) - 1, sum(words)
    want = 2 if total < 1400 else 3 if total < 2000 else 4   # articles are about 900 to 1,200 words since Dec 20, 2026
    w = []
    if charts < want: w.append(f'{charts} chart(s) for {total} words of layer 1: aim for {want}')
    long = [n for n in words if n > RHYTHM_GAP]
    if long: w.append(f'{len(long)} run(s) of text without a chart longer than {RHYTHM_GAP} words (longest {max(long)})')
    return w, charts, total

NOTE_WORDS, NOTE_AIM = 60, 40

def chart_note_warnings(page):
    """Main chart note (founder approval, Dec 20, 2026, chart audit; distribution/READING-ORDER.md item 4 and "Charts"):
    the note under the article's first chart is at most 60 words, and best about 40 that start with what to look at.
    About half of simulated readers read only its first sentence. A warning only."""
    m = re.search(r'(?is)<figure\b.*?</figure>', layer1_html(page))
    note = re.search(r'(?is)<p class="read"[^>]*>(.*?)</p>', m.group(0)) if m else None
    if not note:
        return [], 0
    n = len(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)^\s*<b>[^<]*:</b>', '', note.group(1))).split())
    return ([f'the note under the main chart is {n} words: at most {NOTE_WORDS}, best about {NOTE_AIM}, starting with what to look at; '
             'the rest belongs in "Methods and full results"'] if n > NOTE_WORDS else []), n

def key_chart_form_warnings(d, meta):
    """Key chart form (founder approval, Dec 20, 2026, chart audit; STUDY-PACKAGE "Chart rules from the reader tests"):
    the chart that travels is the simplest honest picture, a few bars or one line with the number in the title. A warning
    only: where the finding cannot be drawn that way, say why in the pull request and test the chart as a picture with no
    article (tools/reader_sim/brief_chart.txt)."""
    kf = str((meta.get('key_chart') or {}).get('file') or '')
    p = os.path.join(d, 'outputs', kf)
    if not kf.endswith('.svg') or not os.path.isfile(p):
        return []
    import standalone_check
    return standalone_check.key_chart_form(open(p, encoding='utf-8').read())

ORDER_SINCE = '2026-12-27'   # studies booked through Dec 26 were approved before the rule: WARN, rebuilt by their release owner
ORDER_WORDS = 1300

def reading_order_errors(page):
    """Reading order of the article (founder, Dec 20, 2026, after the reader simulation; STUDY-PACKAGE "Article order",
    distribution/READING-ORDER.md): "What this means for you" comes before the first chart, "In 30 seconds" ends on "What it
    doesn't show" and a "Below:" line, the short method and the limits link into the methods layer, and the article
    stays near 1,200 words before "Questions"."""
    t = layer1_html(page)
    errs = []
    fy, fig = t.find('<h2>What this means for you</h2>'), t.find('<figure')
    if fy < 0: errs.append('no <h2>What this means for you</h2> in the article')
    elif 0 <= fig < fy: errs.append('"What this means for you" comes after the first chart: it goes right after "In 30 seconds"')
    m = re.search(r'(?s)<h2>In 30 seconds</h2>(.*?)</section>', t)
    if m:
        items = re.findall(r'(?s)<li>(.*?)</li>', m.group(1))
        if items and not re.match(r"\s*<b>What it doesn['’]t show", items[-1]):
            errs.append('the last "In 30 seconds" point is not "What it doesn\'t show"')
        if not re.search(r'<p>Below:', m.group(1)): errs.append('no "Below: …" line under the "In 30 seconds" points')
    for h in ('The surprising part', 'The strongest counterargument', "What we can't tell"):
        # the fixed label may carry its point after a colon: <h2>The surprising part: the yen is missing</h2>
        if not re.search(r'<h2>' + re.escape(h) + r'(?:: (?:(?!</h2>).)+)?</h2>', t, re.S): errs.append(f'no <h2>{h}</h2>')
    if not re.search(r'<h2>How we (measured|counted), in short</h2>', t): errs.append('no <h2>How we measured, in short</h2>')
    for anchor in ('how-we-measured', 'limits'):
        if f'id="{anchor}"' not in (page or '') and not (anchor == 'how-we-measured' and 'id="how-we-counted"' in (page or '')):
            errs.append(f'"Methods and full results" has no section with id="{anchor}"')
    body = re.sub(r'(?is)<figure\b.*?</figure>', ' ', t.split('<h2>Questions</h2>')[0])
    n = len(re.sub(r'<[^>]+>', ' ', body).split())
    if n > ORDER_WORDS: errs.append(f'{n} words of article text before "Questions": aim for 900 to 1,200 (at most {ORDER_WORDS})')
    return errs

STOCK_DISCLAIMER = re.compile(r'(?i)\b(?:bitcoin\s+as\s+an\s+investment|(?:financial|investment)\s+advice)\b')

def stock_disclaimer_warnings(page):
    """A general disclaimer inside the article (voice audit, founder approval Dec 20, 2026): "it isn't a view on bitcoin
    as an investment" was the sentence simulated readers most often marked as fine print, on four of six studies. The
    site footer carries it once; limits in the article are about this finding. WARN only."""
    text = html.unescape(re.sub(r'<[^>]+>', ' ', layer1_html(page)))
    hits = sorted({' '.join(m.group(0).lower().split()) for m in STOCK_DISCLAIMER.finditer(text)})
    return [f'general disclaimer in the article ("{h}"): the site footer carries it; keep only limits about this finding' for h in hits]

# One number per point (writing audit, founder approval Dec 20, 2026; READING-ORDER.md "House voice"). The rule is one figure
# a point; the check only warns from the fifth, because a worked example ("9 for every 10", "100 went with 136") needs a few.
FIGURE = re.compile(r'(?<![\w.,])[$€£¥]?\d[\d,]*(?:\.\d+)?%?')
# A year or a span of years ("2016", "2023–25", "2014-2019"), not a count that happens to look like one ("2016 blocks").
YEARISH = re.compile(r'\b20(?:09|[1-3]\d)(?:[–-](?:\d{4}|\d{2}))?\b(?!\s*(?:blocks?|coins?|amounts?|payments?|transactions?|sats?|%))')
# The base of a worked example ("picture 100 amounts", "9 for every 10", "of every 100") is not a figure to remember.
EXAMPLE_BASE = re.compile(r'(?i)\b(?:picture|every|out of)\s+(?:10|100|1,?000)\b')
ARTICLE_RANGE = re.compile(r'(?i)(?:\b95%\s+(?:(?:confidence|credible|bootstrap)\s+)?(?:range|interval|ci)\b'
                           r'|\brange\s+(?:of\s+|from\s+)?[-+−$€£¥]?\d[\d.,]*%?\s+to\s+[-+−$€£¥]?\d'
                           r'|\bbetween\s+[-+−]?\d[\d.,]*%\s+and\s+[-+−]?\d[\d.,]*%'
                           r'|(?<![\w.])[-+−]?\d[\d.,]*%\s*(?:to|[–-])\s*[-+−]?\d[\d.,]*%)')
FINDING_TRIPS = re.compile(r'(?i)\b(?:beyond chance|for the amount held|same[- ]age|sats\b|satoshis?|sat/vB|BTC|per bitcoin held)')
MAX_FIGURES = 4

def number_load_warnings(page, meta=None):
    """Too many figures in one point of the article, a range in the article, or a unit or method word in the finding
    sentence. In the simulated reads, newcomers stopped at these and said the finding back less often. Checks the
    article as far as "Questions" (the answers there are definitions), without chart notes. WARN only."""
    art = layer1_html(page)
    q = re.search(r'(?is)<h2\b[^>]*>\s*Questions\s*</h2>', art)
    if q: art = art[:q.start()]
    art = re.sub(r'(?is)<figure\b.*?</figure>', ' ', art)            # chart notes have their own word limit
    crowded = []
    for block in re.findall(r'(?is)<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>', art):
        text = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', block)).split())
        n = len(FIGURE.findall(EXAMPLE_BASE.sub(' ', YEARISH.sub(' ', text))))
        if n > MAX_FIGURES:
            crowded.append(f'{n} figures in one point ("{text[:50]}…"): keep the one that carries it, move the rest to "Methods and full results"')
    warns = crowded[:3] + ([f'{len(crowded) - 3} more crowded point(s)'] if len(crowded) > 3 else [])
    text = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', art)).split())
    rg = sorted({' '.join(m.group(0).lower().split()) for m in ARTICLE_RANGE.finditer(text)})
    if rg:
        warns.append(f'range in the article ("{rg[0]}"' + (f' and {len(rg) - 1} more' if len(rg) > 1 else '') + '): say "about", and give ranges in "Methods and full results"')
    fs = (meta or {}).get('finding_sentence') or ''
    ft = sorted({m.group(0).lower() for m in FINDING_TRIPS.finditer(fs)})
    if ft:
        warns.append('finding sentence carries a unit or method word (' + ', '.join(f'"{w}"' for w in ft) + '): say it as a plain claim or an everyday comparison')
    return warns

ADDS_H3 = 'What this adds to earlier work'
ADDS_SINCE = '2026-12-12'

def adds_errors(meta, page):
    """Check 18 (originality standard, founder Dec 12, 2026): what_it_adds sits word for word in the methods layer
    (layer 2) under <h3>What this adds to earlier work</h3>, and that section links the closest earlier work."""
    wa = ' '.join((meta.get('what_it_adds') or '').split())
    if not wa: return []
    if str(meta.get('date') or '') < ADDS_SINCE and wa in ' '.join(layer1_text(page).split()):
        # published before the standard: the line moves with the page's next English edit, so its translations are
        # re-reviewed once (translations/README.md, "Finish the English before translating")
        return ['WARN published before Dec 12, 2026 with the line in layer 1: move it to layer 2 at the next English edit']
    # the layer runs to the next layer (or the end of the article), not to the first </details>: a "Show the numbers"
    # table inside the methods layer is a <details> of its own
    m = re.search(r'(?s)<details class="layer"[^>]*\bid="evidence"[^>]*>(.*?)(?=<details class="layer"|</main>|$)', page or '')
    if not m: return ['no methods layer (layer 2) to hold it']
    h = re.search(rf'<h3[^>]*>\s*{re.escape(ADDS_H3)}\s*</h3>(.*?)(?=<h3\b|</section>|$)', m.group(1), re.S)
    if not h: return [f'layer 2 has no <h3>{ADDS_H3}</h3> section']
    errs = []
    if wa not in ' '.join(re.sub(r'<[^>]+>', ' ', h.group(1)).split()).replace(' .', '.').replace(' ,', ','):
        errs.append('study.json what_it_adds must appear word for word in that section')
    if not re.search(r'<a\s[^>]*href="https?://', h.group(1)):
        errs.append('the section must name and link the closest earlier work')
    return errs

def mention_errors(meta, page):
    """Check 16: every named source is linked inline wherever the page mentions it."""
    errs = []
    for r in (meta.get('references') or []) + (meta.get('sources') or []):
        if not (r.get('url') or r.get('doi') or r.get('arxiv')):
            errs.append(f'{str(r.get("citation") or r.get("name"))[:50]}: no url, doi or arxiv')
    ments = meta.get('mentions')
    if not isinstance(ments, list) or not ments:
        return errs + ['study.json has no "mentions" list (each source the page names, with the names used and its url)']
    m = re.search(r'<main\b[^>]*>(.*)</main>', page or '', re.S | re.I)
    body = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', m.group(1) if m else (page or ''))
    blocks = [b.group(0) for b in re.finditer(r'(?s)<(p|li|td|h3|summary)\b[^>]*>.*?</\1>', body)]
    for mt in ments:
        url, names = mt.get('url'), [t for t in (mt.get('text') or []) if t]
        if not url or not names:
            errs.append(f'mention {mt.get("name")!r}: needs text and url'); continue
        pat = re.compile(r'\b(?:' + '|'.join(re.escape(t) for t in names) + r')\b')
        for b in blocks:
            text = re.sub(r'<[^>]+>', '', b)
            if pat.search(text) and f'href="{url}"' not in b:
                errs.append(f'"{pat.search(text).group(0)}" is not linked in "…{text[:70].strip()}…"'); break
    return errs

PRIVATE_LINK = re.compile(r'github\.com/theeconomicnode/research\b|raw\.githubusercontent\.com/theeconomicnode/research\b', re.I)
BROWSE_LINK = re.compile(r'href="https://github\.com/[^"]+/(?:tree|blob)/[^"]*"', re.I)

SEARCH_PROCESS = re.compile(r'\b(protocol|pre-?regist\w*|timestamp\w*|frozen|red[- ]team|confirmatory|exploratory|'
                            r'hypothes\w*|tested with|predictions?)\b', re.I)

TITLE_MAX = 60   # founder, Dec 14, 2026: headline and search title at most 60 characters (a house rule; Google cuts at about 60)
# SEO operating rules (founder, Dec 18, 2026; SEARCH-METADATA.md): no filler words padding a search title, and no
# promotional or overclaiming words in the search title or description.
SEARCH_FILLER = re.compile(r'(?:[:?.,]\s*|\s[-|–]\s*)(evidence|analysis|explained|study|research|data|overview|guide)\s*$', re.I)
SEARCH_HYPE = re.compile(r'\b(proves?|proven|debunk\w*|definitive\w*|shocking|surprising|ultimate|everything you need|'
                         r'the truth|secret\w*|must[- ]read|game[- ]chang\w*|revolutionar\w*)\b', re.I)

# Founder, Dec 22, 2026: a title leads with the economic question, the finding or the simplest interesting hook, never a label.
TITLE_LABEL = re.compile(r',\s*by\s+[\w\s-]+$', re.I)

def search_title_errors(meta):
    t = (meta.get('search_title') or '').strip(); h = (meta.get('title') or '').strip(); bad = []
    if not t:
        bad.append('study.json search_title is missing (what a searcher types plus what the page is about, at most 60 characters; SEARCH-METADATA.md)')
    elif len(t) > TITLE_MAX:
        bad.append(f'search_title is {len(t)} characters (want at most {TITLE_MAX})')
    elif 'Economic Node' in t:
        bad.append('search_title must not carry the brand')
    if t and (m := SEARCH_FILLER.search(t)):
        bad.append(f'search_title ends in a filler word ("{m.group(1)}"): name the subject the way searchers do instead')
    if t and (m := SEARCH_HYPE.search(t)):
        bad.append(f'search_title uses promotional or overclaiming wording ("{m.group(0)}")')
    if h and TITLE_LABEL.search(h):
        bad.append('headline (study.json title) is a topic label ("..., by size"), not the economic question, the finding or a simple hook (READING-ORDER.md "Titles")')
    if len(h) > TITLE_MAX:
        bad.append(f'headline (study.json title) is {len(h)} characters (want at most {TITLE_MAX}: shorter, plain, same finding)')
    return bad

def search_description_errors(meta):
    d = (meta.get('search_description') or '').strip()
    if not d:
        return ['study.json search_description is missing (the question or finding, its key qualification, its scope; SEARCH-METADATA.md)']
    bad = [] if 70 <= len(d) <= 160 else [f'search_description is {len(d)} characters (want 70-160)']
    if (m := SEARCH_PROCESS.search(d)):
        bad.append(f'search_description describes the method ("{m.group(0)}"): lead with the question or finding instead')
    if (m := SEARCH_HYPE.search(d)):
        bad.append(f'search_description uses promotional or overclaiming wording ("{m.group(0)}")')
    return bad

def discovery_warnings(meta):
    """Check 35 (discovery audit, Dec 20, 2026; WARN first): what a searcher, a search engine and an AI assistant need to
    find the study and quote it with its limit. Returns a list of warnings."""
    w = []
    card = meta.get('search_card')
    card = card if isinstance(card, dict) else None
    qs = [q for q in (card or {}).get('queries') or [] if isinstance(q, str) and q.strip()] if isinstance((card or {}).get('queries'), list) else []
    if card is None or len(qs) < 3:
        w.append('no study.json search_card with three queries (how a searcher would phrase the question, not our title) '
                 'and "nearest_answers" (who answers it in search today); record the top five results at release, +14 and +60 days')
    elif not [x for x in card.get('nearest_answers') or [] if str(x).strip()]:
        w.append('search_card has no "nearest_answers" (the outside sources a searcher finds for these queries)')
    d = (meta.get('search_description') or '')
    if d and not re.search(r'\b(?:19|20)\d\d\b(?!\s*(?:sats?|satoshis?|outputs?|blocks?|coins?|BTC|bitcoin|transactions?))', d):
        w.append('search_description names no year or period (searchers and assistants skip a result that does not say when it covers); '
                 'state only a period that is true for this study')
    ql = meta.get('quote_line')
    if not isinstance(ql, dict) or not (isinstance(ql.get('finding'), str) and isinstance(ql.get('limit'), str) and ql['finding'] and ql['limit']):
        w.append('no study.json quote_line {finding, limit}: one sentence that can be quoted alone, and the one limit that must travel with it (written into ai-context.md)')
    else:
        for k in ('finding', 'limit'):
            if len(ql[k]) > 220 or re.search(r'[.!?]\s+[A-Z]', re.sub(r'\b(?:U\.S|e\.g|i\.e|vs|approx)\.', '', ql[k])):
                w.append(f'quote_line.{k} is more than one short sentence ({len(ql[k])} characters; keep it to one sentence under 220)')
    if len([k for k in meta.get('keywords') or [] if str(k).strip()]) < 3:
        w.append('fewer than three study.json keywords (they go to the Zenodo record that searchers and assistants find first; use the words searchers type)')
    return w

def context_link_warning(page):
    """SEO rule 6 (Dec 18, 2026): a study links to at least one glossary definition or methods note it relies on, so
    readers and search engines reach them. Only where it genuinely helps, so a WARN, never a FAIL."""
    if re.search(r'href="[^"]*/(glossary/|methods/notes/)', page or ''):
        return ''
    return 'the page links to no glossary definition or methods note: link the ones the study relies on, where they genuinely help'

def link_errors(page):
    """Check 17: every link opens without a sign-in."""
    errs = []
    if PRIVATE_LINK.search(page or ''):
        errs.append('links into the private research repository (it needs a sign-in): publish the file in the study package')
    for m in BROWSE_LINK.finditer(page or ''):
        errs.append(f'GitHub browse link {m.group(0)[6:80]}…: link the file on this site instead (/research/<slug>/materials/)')
    return errs[:5]

def undeclared_link_warnings(meta):
    """Earlier published studies in the same explorer theme that this study neither relates to nor connects to, so a genuine
    link is not forgotten. Never links anything by itself (a link needs a typed, explained relation); the study page, the other
    study's page, relations.json and the research map then show it both ways automatically."""
    try:
        et = json.load(open(os.path.join(ROOT, 'explorer-themes.json'), encoding='utf-8'))['studies']
        reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))['studies']
    except (OSError, ValueError, KeyError):
        return []
    me = et.get(meta.get('slug'))
    if not me: return []
    if len((meta.get('link_review') or '').strip()) >= 20: return []   # the release thread decided and recorded why (founder, Dec 24, 2026)
    declared = {str(r.get('study')) for r in (meta.get('related') or []) + (meta.get('connections') or []) if isinstance(r, dict)}
    out = []
    for x in reg:
        if x.get('published') and x['slug'] != meta.get('slug') and et.get(x['slug']) == me and str(x['id']) not in declared and x['slug'] not in declared:
            out.append(f'{x["id"]} ({x["title"][:60]}) shares the theme "{me}" but is not in related or connections: the release thread decides with its own judgement (never the founder): add a typed relation with a note, or an untested connection, or record in study.json "link_review" (one plain sentence, 20+ characters) why none fits')
    return out[-5:]   # the five most recent: with hundreds of studies a longer list would only be noise


def question_entry_warnings(meta):
    """Question layer (/questions/): every published study gets its question page by itself. tools/questions.py makes an entry
    from study.json (reader_question, short_answer, finding_sentence, does_not_show, for_you) unless questions.json has a
    hand-written one. WARN only if that automatic entry cannot be made, or when it is the cautious default status."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import questions as Q
    slug = meta.get('slug')
    if slug in (Q.load(ROOT).get('studies') or {}): return []
    e = Q.auto_entry(ROOT, slug)
    if not e:
        return ['no question page: the automatic entry needs study.json reader_question (a plain question naming Bitcoin, ending with ?), short_answer, finding_sentence, '
                'does_not_show and for_you; fix those fields (or add a hand-written entry to questions.json)']
    return [f'automatic question page /questions/{Q.slug_of(e["id"])}/ with status "{e["status"]}"' + ('' if meta.get('question_status') else
            ' (the cautious default; set study.json "question_status" to answered, partly, null or record_cannot_say if the study supports another)')]


def connection_errors(meta, reg=None):
    """Check 20: connections stated (an empty list means none). Entries starting 'WARN ' are warnings."""
    if 'connections' not in meta:
        return ['study.json has no "connections": list untested links to earlier published studies, or [] for none']
    cs = meta.get('connections')
    if not isinstance(cs, list): return ['"connections" must be a list']
    reg = reg if reg is not None else json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    errs, seen = [], set()
    for c in cs:
        if not isinstance(c, dict) or not c.get('id') or not c.get('study') or not (c.get('question') or '').strip().endswith('?'):
            errs.append(f'connection {c!r}: needs id, study and a question ending in "?"'); continue
        if c['id'] in seen: errs.append(f'connection id {c["id"]} repeated')
        seen.add(c['id'])
        t = next((x for x in reg.get('studies', []) if str(c['study']) in (str(x.get('id')), x.get('slug'))), None)
        if not t: errs.append(f'WARN connection {c["id"]}: study {c["study"]!r} not in studies.json yet (not shown until it is published)')
        elif str(t.get('slug')) == meta.get('slug'): errs.append(f'connection {c["id"]} points at this study itself')
    return errs

def lineage_errors(meta, site=None):
    """Check 21: question origins and dependencies. Entries starting 'WARN ' are warnings."""
    site = site if site is not None else json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
    types = {k for k in site.get('question_origins') or {} if not k.startswith('_')}
    errs = []
    for q in meta.get('open_questions') or []:
        o = q.get('origin') if isinstance(q, dict) else None
        if not o: errs.append(f'WARN next question {q.get("id")}: no origin (where the question came from)')
        elif o.get('type') not in types: errs.append(f'next question {q.get("id")}: origin type {o.get("type")!r} not in site.json question_origins')
    for c in meta.get('connections') or []:
        o = c.get('origin') if isinstance(c, dict) else None
        if o and o.get('type') not in types: errs.append(f'connection {c.get("id")}: origin type {o.get("type")!r} not in site.json question_origins')
    if 'depends_on' not in meta: errs.append('WARN no "depends_on": list measures, datasets or findings of earlier studies it builds on, or [] for none')
    for d in meta.get('depends_on') or []:
        if not isinstance(d, dict) or d.get('kind') not in ('measure', 'dataset', 'finding') or not d.get('id'):
            errs.append(f'depends_on {d!r}: needs kind (measure, dataset or finding) and id')
        elif d['kind'] != 'measure' and not d.get('study'):
            errs.append(f'depends_on {d["id"]}: a dataset or finding dependency names its study')
    return errs

STOP = set('a an and are as at be by can do does for from how in into is it its more most much now of on or over than that the their there these this to what when whether which who why will with would'.split())

def next_question_overlaps(meta, d):
    """Check 19 (WARN): open questions that near-repeat another study's next question."""
    words = lambda t: {w for w in re.findall(r"[a-z0-9]+", (t or '').lower()) if w not in STOP and len(w) > 2}
    qs = lambda m: [(q.get('id'), q.get('text')) for q in m.get('open_questions') or []] + [(c.get('id'), c.get('question')) for c in m.get('connections') or []]
    mine = [(i, words(t)) for i, t in qs(meta)]
    hits = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        if os.path.abspath(os.path.dirname(f)) == os.path.abspath(d):
            continue
        try:
            other = json.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        for oid, otext in qs(other):
            ow = words(otext)
            for qid, mw in mine:
                if mw and ow and len(mw & ow) / min(len(mw), len(ow)) >= 0.5:
                    hits.append(f'{qid} repeats {other.get("slug") or os.path.basename(os.path.dirname(f))}:{oid}')
    return hits

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def explorer_theme_errors(meta, root=ROOT):
    """The study's one primary theme in explorer-themes.json, the editorial theme registry of the research explorer
    (founder, December 17, 2026). It is added in the pull request that publishes the study, under the study's big question."""
    sys.path.insert(0, os.path.join(root, 'tools'))
    import explorer
    names, assigned = explorer.registry(root)
    t = assigned.get(meta.get('slug'))
    if t is None:
        return [f'no theme for {meta.get("slug")} in explorer-themes.json: add one existing theme there (a new theme only for a '
                'genuinely distinct research area)']
    if t not in names: return [f'explorer-themes.json gives it the theme {t!r}, which is not in its themes list']
    q = (meta.get('themes') or {}).get('question')
    return [] if names[t] == q else [f'its explorer theme {t!r} sits under {names[t]!r}, not under its question {q!r}']


def relation_errors(meta, site=None, reg=None):
    """Check 18: themes and typed relations are stated (an empty related list means none). Entries starting 'WARN ' are warnings."""
    site = site if site is not None else json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
    reg = reg if reg is not None else json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    kinds = {k for k in (site.get('research_relations') or {}) if not k.startswith('_')}
    questions = (site.get('research_themes') or {}).get('questions') or []
    errs = []
    th = meta.get('themes')
    if not isinstance(th, dict):
        errs.append('no "themes" {question, mechanism, measurement}')
    else:
        if th.get('question') not in questions: errs.append(f'themes.question must be one of site.json research_themes.questions ({"; ".join(questions)})')
        for k in ('mechanism', 'measurement'):
            if not (isinstance(th.get(k), list) and th[k] and all(isinstance(x, str) and x.strip() for x in th[k])): errs.append(f'themes.{k} needs at least one tag')
    rel = meta.get('related')
    if not isinstance(rel, list):
        return errs + ['no "related" list: state each typed relation, or [] when nothing genuinely relates']
    ids = {str(x.get('id')) for x in reg.get('studies', [])} | {x.get('slug') for x in reg.get('studies', [])}
    for r in rel:
        if not isinstance(r, dict):
            errs.append(f'related entry {r!r} is a bare id: give {{study, relation, note}}'); continue
        if str(r.get('study')) not in ids: errs.append(f'WARN related study {r.get("study")!r} is not in studies.json yet: shown once it is published')
        if str(r.get('study')) in (str(meta.get('id')), meta.get('slug')): errs.append('a study cannot relate to itself')
        if r.get('relation') not in kinds: errs.append(f'relation {r.get("relation")!r} is not one of {", ".join(sorted(kinds))}')
        n = (r.get('note') or '').strip()
        if not 20 <= len(n) <= 300: errs.append(f'related {r.get("study")!r}: note must say in one plain line (20-300 characters) how they relate')
        if r.get('findings') is not None:
            if r.get('relation') not in ('replicates', 'qualifies', 'contradicts'):
                errs.append(f'related {r.get("study")!r}: "findings" only goes with replicates, qualifies or contradicts')
            t = next((x for x in reg.get('studies', []) if str(r.get('study')) in (str(x.get('id')), x.get('slug'))), None)
            tp = os.path.join(ROOT, 'studies', t['slug'], 'study.json') if t else ''
            if tp and os.path.isfile(tp):
                have = {f.get('id') for f in json.load(open(tp, encoding='utf-8')).get('findings') or []}
                errs += [f'related {r.get("study")!r}: no finding {x!r} there' for x in r['findings'] if x not in have]
    kinds_f = {k for k in (site.get('finding_kinds') or {}) if not k.startswith('_')}
    sts = {k for k in (site.get('finding_statuses') or {}) if not k.startswith('_')}
    fs = meta.get('findings')
    if not (isinstance(fs, list) and fs): errs.append('no "findings": list each main conclusion with a stable id, kind and status')
    else:
        fids = [f.get('id') for f in fs]
        if len(set(fids)) != len(fids) or not all(isinstance(i, str) and re.fullmatch(r'[A-Z][0-9]+[a-z]?', i) for i in fids):
            errs.append('findings need unique ids like F1, N1, I3 (the ledger\'s)')
        for f in fs:
            if f.get('kind') not in kinds_f: errs.append(f'finding {f.get("id")}: kind must be one of {", ".join(sorted(kinds_f))}')
            if f.get('status') not in sts: errs.append(f'finding {f.get("id")}: status must be one of {", ".join(sorted(sts))}')
            if not (f.get('text') or '').strip(): errs.append(f'finding {f.get("id")}: text missing')
            b = f.get('basis')
            if b is None: errs.append(f'WARN finding {f.get("id")}: no "basis" {{evidence: confirmatory | exploratory | interpretive, test}}; facts.json and the catalogue then cannot tell AI tools and readers whether it was tested')
            elif not isinstance(b, dict) or b.get('evidence') not in ('confirmatory', 'exploratory', 'interpretive'):
                errs.append(f'finding {f.get("id")}: basis.evidence must be confirmatory, exploratory or interpretive')
            elif b['evidence'] == 'confirmatory' and not b.get('test'):
                errs.append(f'finding {f.get("id")}: a confirmatory finding names its frozen test (basis.test, e.g. T2 or A1)')
    aq = os.path.join(ROOT, 'tools', 'monitor', 'ai_questions.json')
    if os.path.isfile(aq) and meta.get('slug') and meta['slug'] not in {q.get('study') for q in json.load(open(aq, encoding='utf-8')).get('questions') or []}:
        errs.append('WARN no question for this study in tools/monitor/ai_questions.json: add one to three plain reader questions it answers '
                    '(never naming us), so the monthly AI-answer check can see whether AI tools cite it accurately')
    if not (meta.get('what_it_adds') or '').strip(): errs.append('no "what_it_adds": one plain sentence, as narrow as the prior-work review supports')
    for c in meta.get('changelog') or []:
        miss = [k for k in ('date', 'type', 'text', 'why') if not c.get(k)] + ([] if isinstance(c.get('affects_conclusion'), bool) else ['affects_conclusion'])
        if miss: errs.append(f'changelog {c.get("date")}: missing {", ".join(miss)}')
        # the "why" is a category, never a description of our operations (founder, Dec 21, 2026; STUDY-PACKAGE.md "changelog"); text lines say only what changed
        w = str(c.get('why') or '')
        if len(w) > 60 or re.search(r'audit|review|simulat|founder|the editor|check|reader|test|standard|rule|\.md|\b\d{4}\b', w, re.I):
            errs.append(f'changelog {c.get("date")}: "why" is a short category (Editorial clarity., Typo corrected., Error corrected., New information added., First publication.), '
                        'never a description of our process, reviews, audits, rules or files')
        u = c.get('updated')
        if u is not None:  # optional one-line "Updated" note at the top of the page (founder, Dec 17, 2026)
            if not isinstance(u, str) or not u.strip() or len(u.strip()) > 140: errs.append(f'changelog {c.get("date")}: "updated" is one plain line of at most 140 characters')
            elif str(c.get('text', '')).lower().startswith('first published') or c.get('date') == min((x.get('date', '') for x in meta.get('changelog') or []), default=''):
                errs.append(f'changelog {c.get("date")}: "updated" never goes on the first-publication entry or one dated the publication day (the page shows it only after that day)')
            elif c.get('type') in ('editorial', 'pre-publication'): errs.append(f'changelog {c.get("date")}: "updated" is only for a finding, number, chart, interpretation or literature change, never an editorial or pre-publication entry')
            elif SEARCH_PROCESS.search(u): errs.append(f'changelog {c.get("date")}: "updated" has process wording ({SEARCH_PROCESS.search(u).group(0)})')
    mp = os.path.join(ROOT, 'measures.json')
    known = {m['id'] for m in json.load(open(mp, encoding='utf-8'))['measures']} if os.path.isfile(mp) else set()
    ms = meta.get('measures')
    if not (isinstance(ms, list) and ms): errs.append('no "measures": list the shared measure ids this study reports (measures.json; add a new measure there first)')
    else: errs += [f'measure {x!r} is not in measures.json' for x in ms if x not in known]
    oq = meta.get('open_questions')
    if not isinstance(oq, list): errs.append('no "open_questions" list: [{id, text}] for the next questions, or [] if none')
    else:
        ids_q = [q.get('id') for q in oq if isinstance(q, dict)]
        if len(ids_q) != len(oq) or len(set(ids_q)) != len(ids_q) or not all(isinstance(i, str) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', i) for i in ids_q):
            errs.append('open_questions need unique kebab-case ids')
        if any(not (q.get('text') or '').strip() for q in oq if isinstance(q, dict)): errs.append('every open question needs its text')
    for a in meta.get('addresses') or []:
        t = next((x for x in reg.get('studies', []) if isinstance(a, dict) and str(a.get('study')) in (str(x.get('id')), x.get('slug'))), None)
        if not t: errs.append(f'WARN addresses {a!r}: study not in studies.json yet'); continue
        tp = os.path.join(ROOT, 'studies', t['slug'], 'study.json')
        if os.path.isfile(tp) and a.get('question') not in {q.get('id') for q in json.load(open(tp, encoding='utf-8')).get('open_questions') or []}:
            errs.append(f'addresses {a!r}: {t["slug"]} has no open question with that id')
    return errs

ROBUSTNESS_RESULTS = ('holds', 'weakens', 'fails', 'not tested')
ROBUSTNESS_BEFORE_RULE = {'1': '1.1', '9': '1.0', '16': '2.2'}  # last version published before check 25

def _vt(v):
    try: return tuple(int(x) for x in str(v).split('.')) + (0,) * (3 - len(str(v).split('.')))
    except ValueError: return (999,)

def robustness_errors(meta):
    """Check 25: the "what survives" table. Returns (errors, grandfathered)."""
    errs = []; rb = meta.get('robustness')
    fids = [f.get('id') for f in meta.get('findings') or [] if isinstance(f, dict)]
    if not rb:
        errs.append('no "robustness" table (every finding against its reasonable alternatives)')
    else:
        seen = set()
        for i, r in enumerate(rb):
            if not isinstance(r, dict): errs.append(f'entry {i + 1} is not an object'); continue
            if r.get('finding') not in fids: errs.append(f'entry {i + 1}: finding {r.get("finding")!r} is not in findings[]')
            if not r.get('alternative'): errs.append(f'entry {i + 1}: no alternative')
            if r.get('result') not in ROBUSTNESS_RESULTS: errs.append(f'entry {i + 1}: result must be one of {", ".join(ROBUSTNESS_RESULTS)}')
            if not r.get('note'): errs.append(f'entry {i + 1}: no note on what the alternative showed')
            seen.add(r.get('finding'))
        miss = [f for f in fids if f not in seen]
        if miss: errs.append('findings with no alternative tried: ' + ', '.join(miss))
    old = ROBUSTNESS_BEFORE_RULE.get(str(meta.get('id')))
    return errs, bool(old) and _vt(meta.get('version')) <= _vt(old)

# Check 29: studies published or with an open release pull request on Dec 16, 2026, when the rule began.
RESPONSES_BEFORE_RULE = {'1', '9', '16', '20', '160', 'F19', '6', '68', '154', '8', '22', 'F17'}

def response_errors(meta):
    """Check 29: how the study responds to each work it read. Returns (errors, grandfathered)."""
    import research_index
    errs = []
    for p in meta.get('prior_work') or []:
        if not isinstance(p, dict): continue
        name = str(p.get('citation'))[:50]
        if p.get('relation') not in research_index.RELATIONS:
            errs.append(f'{name}: relation must be one of {", ".join(research_index.RELATIONS)}')
        if not p.get('comparison'):
            errs.append(f'{name}: no comparison (one sentence on how our result relates to theirs)')
    return errs, str(meta.get('id')) in RESPONSES_BEFORE_RULE

DOI_GRACE_DAYS = 2  # the deposit runs on the push that publishes and daily as a retry; 2 days covers a failed day


# Check 12, Dec 18, 2026 (founder "All three", thread "Add three missing automations"): the daily audit had flagged
# every published study for a missing freshness block since Dec 13 and none got one, so the monthly freshness check
# watched nothing. A new study now needs a "freshness" block, or a "freshness_pending" {"reason": why the frozen
# code cannot rerun on the weekly refresh yet, "needs": what would unblock it}. Studies published, booked or held on
# Dec 18 WARN until their next version.
FRESHNESS_BEFORE_RULE = {'1', '9', '16', '20', '160', 'F19', '6', '68', '154', '8', '22', 'F17', 'F23', '48'}

def freshness_missing(meta):
    """Check 12 without a freshness block. Returns (level, message)."""
    fp = meta.get('freshness_pending')
    if isinstance(fp, dict) and len(str(fp.get('reason') or '')) >= 20 and fp.get('needs'):
        return 'WARN', f'freshness: pending ({fp["reason"]}; needs {fp["needs"]})'
    if fp:
        return 'FAIL', 'freshness: "freshness_pending" needs a "reason" (20+ characters) and "needs"'
    if str(meta.get('id')) in FRESHNESS_BEFORE_RULE:
        return 'WARN', 'freshness: no "freshness" block, so the weekly check cannot watch this study; add one at the next version (tools/freshness/README.md)'
    return 'FAIL', ('freshness: no "freshness" block and no "freshness_pending" reason; add the block from the protocol\'s '
                    'freshness tolerance (tools/freshness/README.md) or say why it must wait')


def doi_status(meta, reg=None, today=None):
    """Check 28. Returns (level, message)."""
    if reg is None:
        rp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'studies.json')
        reg = json.load(open(rp, encoding='utf-8')) if os.path.isfile(rp) else {'studies': []}
    row = next((s for s in reg.get('studies', []) if str(s.get('id')) == str(meta.get('id'))), None)
    if not row or not row.get('published'):
        return 'PASS', 'DOI: not published yet (Zenodo mints it after publication)'
    doi = meta.get('doi') or ''
    if doi and row.get('doi') == doi:
        return 'PASS', f'DOI: {doi}'
    if doi:
        return 'FAIL', f'DOI: study.json has {doi} but studies.json has {row.get("doi")!r}; run zenodo_deposit.py apply'
    # A new version of a live study gets a new version DOI (a new version of concept_doi): the grace runs from the
    # version's first changelog date, not the first publication (study #1 v1.2, #16 v2.3, Dec 16, 2026).
    since = next((c.get('date') for c in meta.get('changelog') or [] if isinstance(c, dict)
                  and str(c.get('version')) == str(meta.get('version')) and c.get('date')), None)
    try:
        age = ((today or dt.date.today()) - dt.date.fromisoformat(str(since or row.get('date') or meta.get('date')))).days
    except ValueError:
        age = DOI_GRACE_DAYS + 1
    if age <= DOI_GRACE_DAYS:
        return 'WARN', f'DOI: published {age} day(s) ago, no DOI yet (distribution-zenodo.yml mints it)'
    return 'FAIL', (f'DOI: live for {age} days with no DOI; dispatch distribution-zenodo.yml with dry_run false and '
                    'merge its DOI pull request (RUNBOOK "Publish a study" step 8)')


GLANCE_REQUIRED = ('question', 'data', 'sample', 'measure', 'result', 'set_in_advance', 'main_threat')

def _layer(page, lid):
    """The HTML of one closed layer (evidence or materials), or ''."""
    m = re.search(r'<details class="layer" id="%s">' % lid, page)
    if not m: return ''
    depth = 0
    for t in re.finditer(r'<details\b|</details>', page[m.start():]):
        depth += 1 if t.group(0) != '</details>' else -1
        if depth == 0: return page[m.start():m.start() + t.end()]
    return page[m.start():]

def _text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', ' ', h, flags=re.S)))).strip()

def _vnorm(v):
    v = str(v).strip().rstrip('.')
    return v if '.' in v else v + '.0'

def expert_layer_warnings(meta, page):
    """Check 33: what the simulated expert readers tripped on (audit of Dec 20, 2026). Returns a list of warnings."""
    w = []
    ev, ma = _layer(page, 'evidence'), _layer(page, 'materials')
    # one version everywhere
    want = _vnorm(meta.get('version', ''))
    k = re.search(r'<p class="kicker">.*?Version (\d+(?:\.\d+)*)', page, re.S)
    if k and meta.get('version') and _vnorm(k.group(1)) != want:
        w.append(f'the top line says version {k.group(1)}, study.json says {meta["version"]}')
    hand = re.search(r'<div class="cite note">.*?</div>', page, re.S)
    if hand:
        w.append('hand-written "How to cite" in the materials layer: replace the block with <!-- how-to-cite --> so build.py writes the one citation')
        for v in re.findall(r'[Vv]ersion (\d+(?:\.\d+)*)', _text(hand.group(0))):
            if meta.get('version') and _vnorm(v) != want: w.append(f'"How to cite" says version {v}, study.json says {meta["version"]}')
    if ma and not hand and not re.search(r'<!--\s*how-to-cite\s*-->', ma):
        w.append('no citation in the materials layer: put <!-- how-to-cite --> there so build.py writes it')
    for v in re.findall(r'this page is version (\d+(?:\.\d+)*)', _text(page)):
        if meta.get('version') and _vnorm(v) != want: w.append(f'the page text says "this page is version {v}", study.json says {meta["version"]}')
    # no unfinished rows in the audit trail
    for row in re.findall(r'<tr>.*?</tr>', ma, re.S):
        t = _text(row)
        if re.search(r'\bPending\b|\bto follow\b', t): w.append(f'audit-trail row not finished: "{t[:70]}"')
    # the card
    g = meta.get('at_a_glance')
    if not isinstance(g, dict) or not g:
        w.append('no study.json at_a_glance (the "Study at a glance" card that opens "Methods and full results")')
    else:
        miss = [f for f in GLANCE_REQUIRED if not g.get(f)]
        if miss: w.append('at_a_glance without ' + ', '.join(miss))
        if g.get('sample') and not re.search(r'\d', str(g['sample'])): w.append('at_a_glance sample gives no count')
        if g.get('result') and not re.search(r'interval', str(g['result']), re.I): w.append('at_a_glance result names no interval (give the 95% interval and its kind, or say "no interval" and why)')
    # order of the materials layer
    h3 = [_text(h) for h in re.findall(r'<h3[^>]*>(.*?)</h3>', ma, re.S)]
    if h3 and not h3[0].lower().startswith('data and code'):
        w.append(f'"Research materials, code and data" opens with "{h3[0][:40]}", not "Data and code"')
    rows = [_text(r) for r in re.findall(r'<tr>.*?</tr>', ma, re.S)]
    appr = [i for i, r in enumerate(rows) if re.search(r'approval to publish', r, re.I)]
    if any(re.search(r'founder approval', rows[i], re.I) for i in appr):
        w.append('audit-trail row "Founder approval to publish": word it "Editor\'s approval to publish"')
    if any(re.search(r'sessions? with the founder', r, re.I) for r in rows):
        w.append('audit-trail row names "the founder": say what was done ("Exploration", "Protocol approved")')
    # methods layer sections and wording
    if ev and not re.search(r'<h3[^>]*>\s*Data source and extraction', ev):
        w.append('no "Data source and extraction" section in "Methods and full results"')
    body = _text(re.sub(r'<pre\b.*?</pre>|<code\b.*?</code>', ' ', page[page.find('<main'):] if '<main' in page else page, flags=re.S))
    if re.search(r'fast-tracked', body, re.I): w.append('"fast-tracked" in page text (process detail stays in the materials)')
    if (m := re.search(r'\b\d{1,2}:\d{2}:\d{2}(?: UTC)?', body)): w.append(f'clock time to the second in page text ("{m.group(0)}"): give the order of events and the dates')
    if (m := re.search(r'\b95% range\b', body)): w.append('"95% range": say "95% interval" where an interval is meant')
    heads = ' '.join(_text(h) for h in re.findall(r'<(h[2-5]|summary|th)\b[^>]*>(.*?)</\1>', ev, re.S) for h in [h[1]])
    codes = sorted(set(re.findall(r'\bPF?\d{2,3}[a-z]?\b(?! percentile)', heads)) - {'P10', 'P25', 'P50', 'P75', 'P90', 'P95', 'P99'})
    if codes: w.append('protocol code(s) in a heading of "Methods and full results": ' + ', '.join(codes[:5]) + ' (name the test in words; give the code in the sentence below)')
    if ev and not re.search(r'multiple (?:tests|testing|comparisons)|multiplicity|no correction for|Holm|Bonferroni', _text(ev), re.I):
        w.append('no line on multiple tests in "Methods and full results" (say what was corrected for, or that nothing was)')
    return w

COMPREHENSION_FROM = '2026-12-22'   # studies dated from here fail without comprehension records; older ones warn


def main(d):
    res = []
    def out(level, msg): res.append((level, msg))
    missing = [f for f in REQ_FILES if not os.path.exists(os.path.join(d, f))]
    out('FAIL' if missing else 'PASS', 'layout' + (': missing ' + ', '.join(missing) if missing else ''))
    meta = {}
    try:
        meta = json.load(open(os.path.join(d, 'study.json')))
        mf = [k for k in REQ_FIELDS if k not in meta or meta[k] in (None, '', [])]
        out('FAIL' if mf else 'PASS', 'findings index' + (': empty or missing ' + ', '.join(mf) if mf else ''))
    except Exception as e:
        out('FAIL', f'findings index: {e}')
    pp = os.path.join(d, 'protocol', 'protocol.md')
    if os.path.exists(pp):
        want = (meta.get('protocol') or {}).get('sha256')
        out('PASS' if want == sha(pp) else 'FAIL', 'protocol hash ' + ('matches' if want == sha(pp) else f'mismatch (file {sha(pp)[:12]}…, index {str(want)[:12]}…)'))
    ok, msg = rebuild(d)  # same comparison CI runs on every pull request (tools/rebuild_check.py)
    out('PASS' if ok else 'FAIL', 'reproducibility: ' + msg)
    dd = os.path.join(d, 'data')
    if os.path.isdir(dd):
        readme = open(os.path.join(dd, 'README.md')).read() if os.path.exists(os.path.join(dd, 'README.md')) else ''
        und = [f for f in os.listdir(dd) if f.endswith('.csv') and f not in readme]
        out('FAIL' if und else 'PASS', 'data documentation' + (': undocumented ' + ', '.join(und) if und else ''))
    hits = []
    for root, dirs, fs in os.walk(d):
        dirs[:] = [x for x in dirs if x != '__pycache__']  # generated bytecode, never published
        for f in fs:
            p = os.path.join(root, f)
            if f.endswith('.ots') or os.path.relpath(p, d) in ('SHA256SUMS', 'SHA256SUMS.sig'): continue  # file hashes and signature, check 22
            t = open(p, encoding='utf-8', errors='ignore').read()
            for pat, what in LEAK:
                for m in re.finditer(pat, t):
                    if what.startswith('64-hex') and m.group(0) in json.dumps(meta): continue
                    hits.append(f'{os.path.relpath(p, d)}: {what} "{m.group(0)[:20]}"')
    hard = [h for h in hits if '64-hex' not in h]
    out('FAIL' if hard else ('WARN' if hits else 'PASS'), 'privacy and leaks' + ('' if not hits else ':\n    ' + '\n    '.join(hits[:20])))
    rv = [f for f in os.listdir(os.path.join(d, 'reviews'))] if os.path.isdir(os.path.join(d, 'reviews')) else []
    n = len([f for f in rv if f != 'responses.md' and f.endswith('.md')])
    out('PASS' if n >= 2 and 'responses.md' in rv else 'FAIL', f'reviews: {n} review(s), responses {"present" if "responses.md" in rv else "missing"}')
    lp = os.path.join(d, 'LICENSE.md')
    if os.path.exists(lp):
        t = open(lp).read().lower()
        ok = all(w in t for w in ('text', 'code', 'data', 'cc by 4.0', 'mit', 'cc0'))
        out('PASS' if ok else 'FAIL', 'licence' + ('' if ok else ': must name text (CC BY 4.0), code (MIT) and data (CC0); see LICENSING.md'))
    led = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'protocol-ledger', 'ledger.csv')
    listed = {l.split(',')[0] for l in open(led).read().splitlines()[1:]} if os.path.exists(led) else set()
    pr = meta.get('protocol') or {}
    on = [h for h in (pr.get('sha256'), pr.get('manifest_sha256')) if h and h in listed]
    out('PASS' if on else 'WARN', 'protocol ledger' + (': listed' if on else ': protocol hash not on protocol-ledger/ledger.csv (verified proof not yet added)'))
    zb = zenodo_meta.check(d)
    out('FAIL' if zb else 'PASS', 'deposit metadata' + (': ' + '; '.join(zb) if zb else ': zenodo.json and CITATION.cff match study.json'))
    if rerun_meta.applies(meta):
        rb = rerun_meta.check(d)
        out('FAIL' if rb else 'PASS', 'rerun files' + (': ' + '; '.join(rb) if rb else ': README.md and codecheck.yml match the package'))
    kc = meta.get('key_chart') or {}
    kf = str(kc.get('file') or '')
    kerr = [m for ok, m in [(kf, 'no key_chart.file'), (not kf or os.path.isfile(os.path.join(d, 'outputs', kf)), f'outputs/{kf} missing'),
                            (not kf.startswith('latest/') and 'latest' not in kf.split('/')[:-1], 'must be a published chart, not a latest-data one'),
                            (kc.get('caption'), 'no caption (the principal finding, a sentence from the page)'),
                            (not any(c.get('page_only') for c in meta.get('charts') or [] if c.get('file') == kf),
                             'a page-only chart cannot be the key chart (WRITING-STANDARD.md 3b)'),
                            (40 <= len(kc.get('alt') or '') <= 1000, 'alt text must be 40 to 1,000 characters')] if not ok]
    out('FAIL' if kerr else 'PASS', 'key chart' + (': ' + '; '.join(kerr) if kerr else f': outputs/{kf}'))
    import corpus
    ipage = open(os.path.join(d, 'index.html'), encoding='utf-8').read() if os.path.isfile(os.path.join(d, 'index.html')) else ''
    eerr = [f'{c["file"]}: no "figure" (the id of its <figure> on the page)' if not c.get('figure') else
            f'{c["file"]}: no <figure id="{c["figure"]}"> on the page' for c in corpus.embed_charts(meta)
            if not c.get('figure') or not re.search(r'<figure\b[^>]*\bid="' + re.escape(c['figure']) + '"', ipage)]
    out('FAIL' if eerr else 'PASS', 'embed links' + (': ' + '; '.join(eerr) if eerr else ': every reusable chart gets "Embed this chart" under it'))
    if meta.get('freshness'):
        sp = os.path.join(d, 'data', 'latest', 'status.json')
        if not os.path.isfile(sp):
            out('FAIL', 'freshness: no data/latest/status.json; run tools/freshness/check.py --apply on this study')
        else:
            st = json.load(open(sp))
            age = (dt.date.today() - dt.date.fromisoformat(st['data_through'])).days
            ferr = ([] if st.get('within_tolerance') else ['a headline number is beyond its tolerance or an outcome changed: publication is held (protocol)']) + \
                   ([] if age <= 13 else [f'data end {st["data_through"]}, {age} days ago: rerun before merge'])
            out('FAIL' if ferr else 'PASS', 'freshness' + (': ' + '; '.join(ferr) if ferr else f': data through {st["data_through"]}, within tolerance'))
    else:
        lvl, msg = freshness_missing(meta)
        out(lvl, msg)
    ip = os.path.join(d, 'index.html')
    page = open(ip, encoding='utf-8', errors='ignore').read() if os.path.exists(ip) else ''
    pe = prior_work_errors(meta, page)
    out('FAIL' if pe else 'PASS', 'prior work' + (': ' + '; '.join(pe) if pe else f': {len(meta.get("prior_work") or [])} source(s) read'))
    pw_w = prior_work_warnings(meta)
    if pw_w and not pe: out('WARN', 'literature standard: ' + '; '.join(pw_w[:4]) + (f' (+{len(pw_w) - 4} more)' if len(pw_w) > 4 else ''))
    rs_e, rs_old = response_errors(meta)
    out(('WARN' if rs_old else 'FAIL') if rs_e else 'PASS', 'responses to prior work' + (': ' + '; '.join(rs_e[:4]) + (f' (+{len(rs_e) - 4} more)' if len(rs_e) > 4 else '') + (' (before check 29: required at the next version)' if rs_old else '') if rs_e else ': relation and comparison for every source (shown on the research index)'))
    rb_e, rb_old = robustness_errors(meta)
    out(('WARN' if rb_old else 'FAIL') if rb_e else 'PASS', 'what survives' + (': ' + '; '.join(rb_e[:4]) + (' (published before check 25: required at the next version)' if rb_old else '') if rb_e else f': {len(meta.get("robustness") or [])} alternative(s) across every finding'))
    se = structure_errors(page)
    out('FAIL' if se else 'PASS', 'reading structure' + (': ' + '; '.join(se) if se else ': summary and layers 2-3 collapsed, where-next after layer 1'))
    pt_e, pt_w = plain_top(page)
    out('FAIL' if pt_e else ('WARN' if pt_w else 'PASS'), 'plain top' + (': ' + '; '.join(pt_e + pt_w) if pt_e or pt_w else ': title, one-sentence finding and summary in plain language'))
    # Standalone ("cold reader") and evidence-word checks on every reused text (distribution/WRITING-STANDARD.md, Dec 19, 2026)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
    import standalone_check, evidence_words
    sa = standalone_check.check_study(d)
    sa_f = [m for l, m in sa if l == 'FAIL']; sa_w = [m for l, m in sa if l == 'WARN']
    ew = [f'{f}: "{h}" (say {w})' for f, h, w in evidence_words.scan_studies(os.path.dirname(os.path.abspath(d)) or '.') if f.startswith('studies/' + os.path.basename(os.path.abspath(d)) + '/')]
    _root = os.path.dirname(os.path.dirname(os.path.abspath(d)))
    _slug = os.path.basename(os.path.abspath(d))
    import chart_title_source
    cts_r = chart_title_source.check_study(d)
    out('FAIL' if any(l == 'FAIL' for l, _ in cts_r) else ('WARN' if cts_r else 'PASS'), 'chart title source' + (': ' + '; '.join(m for _, m in cts_r[:3]) if cts_r else ': every chart image carries the title set in code/standalone.py'))
    import review_fix_check
    rf_r = review_fix_check.check_study(d)
    out('FAIL' if any(l == 'FAIL' for l, _ in rf_r) else ('WARN' if rf_r else 'PASS'), 'review responses checked by search' + (': ' + '; '.join(m for _, m in rf_r[:3]) if rf_r else ': no wording a response calls removed still stands in the package'))
    import required_words
    rq_hits = [h for h in required_words.scan(_root) if h[1] == _slug]
    out('FAIL' if any(h[0] == 'FAIL' for h in rq_hits) else ('WARN' if rq_hits else 'PASS'), 'words the finding cannot travel without' + (': ' + '; '.join(required_words.fmt(h) for h in rq_hits[:3]) if rq_hits else ': every text that makes a listed claim carries its scope words'))
    import card_check
    cd_r = card_check.check_study(d) + [('FAIL', f'{p}: prints the link "/s/None"') for p in card_check.none_links(_root)]
    out('FAIL' if any(l == 'FAIL' for l, _ in cd_r) else ('WARN' if cd_r else 'PASS'), 'cards match their sources' + (': ' + '; '.join(m for _, m in cd_r[:3]) if cd_r else ': every card was drawn from the current chart and text'))
    import outcome_label_check
    ol_r = outcome_label_check.check_study(d)
    out('FAIL' if any(l == 'FAIL' for l, _ in ol_r) else ('WARN' if ol_r else 'PASS'), 'outcome label matches the preset tests' + (': ' + '; '.join(m for _, m in ol_r[:3]) if ol_r else ': "confirmed" only where every preset test was met'))
    import calendar_words
    cw_hits = [h for h in calendar_words.scan(_root) if h[1] == _slug]
    cw_h = [calendar_words.fmt(h) for h in cw_hits]
    cw_f = [h for h in cw_hits if h[0] == 'FAIL']
    out('FAIL' if cw_f else ('WARN' if cw_h else 'PASS'), 'calendar words' + (': ' + '; '.join(cw_h[:3]) if cw_h else ': every "now", "lately", "last year" names its period'))
    import claim_check
    cc_r = claim_check.check_study(d)
    out('FAIL' if any(l == 'FAIL' for l, _ in cc_r) else ('WARN' if cc_r else 'PASS'), 'claim check (finding, short answer, quote line)' + (': ' + '; '.join(m for _, m in cc_r[:4]) if cc_r else ': figures are in the study record, no unrecorded tie, review stamp current'))
    import vocabulary_check
    _vh = [h for h in vocabulary_check.scan_studies(_root) if h[1] == _slug]
    vw = [vocabulary_check.fmt(h) for h in _vh]
    vw_f = [vocabulary_check.fmt(h) for h in _vh if h[0] == 'FAIL']
    out('FAIL' if vw_f else ('WARN' if vw else 'PASS'), 'study vocabulary' + (': ' + '; '.join(vw[:4]) if vw else ': no word the protocol does not use appears in chart, card, reused or post text'))
    out('FAIL' if sa_f or ew else ('WARN' if sa_w else 'PASS'), 'standalone reused texts' + (': ' + '; '.join(sa_f + ew + sa_w) if sa_f or ew or sa_w else ': headline, finding, search text and reader question each make sense on their own'))
    # 37. Newcomer comprehension (founder, Dec 21, 2026; tools/comprehension_gate.py): every short public text of the study
    # (chart titles, subtitles, captions, alt texts, search titles, title, finding, short answer, reader question, "In 30 seconds"
    # bullets) needs a passing six-reader record for its current wording in content/comprehension.json. Studies dated before
    # COMPREHENSION_FROM warn until their next version; TEN_COMPREHENSION=warn downgrades while records are being written.
    import comprehension_gate
    cg, cg_n, cg_ok = comprehension_gate.check_study(d)
    cg_old = str(meta.get('date') or '') < COMPREHENSION_FROM or os.environ.get('TEN_COMPREHENSION') == 'warn'
    out(('WARN' if cg_old else 'FAIL') if cg else 'PASS', 'newcomer comprehension' + (': ' + '; '.join(cg) + (' (published before the check: required at the next version)' if str(meta.get('date') or '') < COMPREHENSION_FROM else '') if cg else f': {cg_ok} short texts each read by six simulated newcomers and understood'))
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'distribute'))
    # 31. Release preflight (founder, Dec 19, 2026, release-process audit item 3): until the study's launch is packaged,
    # everything package.py would refuse on release morning that needs no new compute (editorial fields word for word,
    # the content bank and its standards stamp, the narrated video's estimated length, the Shorts' scripts).
    import bank as _bank, package as _package
    if _bank.upcoming(os.path.basename(os.path.normpath(d))):
        pf = _package.preflight(d)
        out('FAIL' if pf else 'PASS', 'release preflight' + (': ' + '; '.join(pf[:6]) + (f' (+{len(pf) - 6} more)' if len(pf) > 6 else '') if pf else ': posts, video and Shorts can be packaged as they stand'))
        # 32. Media data outside the signed package (founder, Dec 19, 2026, audit item 6)
        mk = [k for k in ('video', 'shorts') if k in meta]
        out('WARN' if mk else 'PASS', 'media data outside the signed package' + (
            f': study.json still has {" and ".join(mk)}; run python3 tools/distribute/package.py studies/<slug> --move-media, then re-sign'
            if mk else ': video slides and Shorts live in distribution/media/'))
    import digest
    de = digest.study_email_errors(meta)
    out('FAIL' if de else 'PASS', 'email digest wording' + (': ' + '; '.join(de) if de else ': question, finding, why it matters and caveat are plain'))
    dw = digest.study_email_warnings(meta)       # advisory (founder, Dec 20, 2026): one short sentence each, no trip phrases
    if dw: out('WARN', 'email digest wording: ' + '; '.join(dw[:4]) + (f' (+{len(dw) - 4} more)' if len(dw) > 4 else ''))
    rw_, nc, nw = rhythm_warnings(page)
    out('WARN' if rw_ else 'PASS', 'chart rhythm' + (': ' + '; '.join(rw_) if rw_ else f': {nc} charts for {nw} words of layer 1'))
    cn, cn_n = chart_note_warnings(page)
    out('WARN' if cn else 'PASS', 'main chart note' + (': ' + '; '.join(cn) if cn else f': {cn_n} words'))
    kw = key_chart_form_warnings(d, meta)
    out('WARN' if kw else 'PASS', 'key chart form' + (f': outputs/{(meta.get("key_chart") or {}).get("file")} is not the simplest picture of the finding ('
        + '; '.join(kw) + '): aim for a few bars or one line with the number in the title, and test it as a picture with no article' if kw
        else ': a few bars or one line, with the number in the title'))
    oe = reading_order_errors(page)
    out(('FAIL' if not meta.get('date') or str(meta['date']) >= ORDER_SINCE else 'WARN') if oe else 'PASS',
        'reading order' + (': ' + '; '.join(oe) if oe else ': article follows the tested order'))
    sd = stock_disclaimer_warnings(page) + number_load_warnings(page, meta)
    out('WARN' if sd else 'PASS', 'article voice' + (': ' + '; '.join(sd) if sd else ': no general disclaimer, no crowded point, plain finding sentence'))
    xw = expert_layer_warnings(meta, page)
    out('WARN' if xw else 'PASS', 'expert layers' + (': ' + '; '.join(xw[:12]) + (f' (+{len(xw) - 12} more)' if len(xw) > 12 else '') if xw else
        ': one version and one citation, the card, data and code first, no unfinished audit rows'))
    ge = layer1_glossary_errors(page)
    ge_old = str(meta.get('date') or '') <= '2026-12-16' and not os.environ.get('TEN_STRICT_READING')   # published before the rule: WARN until their next version
    out(('WARN' if ge_old else 'FAIL') if ge else 'PASS', 'layer 1 reading level' + (': technical term(s) used before they are explained (mark the first use <dfn>term</dfn> with a plain gloss beside it, or say it plainly): ' + '; '.join(ge[:8]) + (f' (+{len(ge) - 8} more)' if len(ge) > 8 else '') if ge else ': every technical term in the article is explained where it first appears'))
    le = layer1_errors(page)
    out('FAIL' if le else 'PASS', 'layer 1 wording' + (': ' + '; '.join(le) if le else ': no process or audit wording in the article'))
    ke = link_errors(page)
    out('FAIL' if ke else 'PASS', 'open links' + (': ' + '; '.join(ke) if ke else ': no private-repository or GitHub browse links'))
    ae = adds_errors(meta, page)
    aw = [x[5:] for x in ae if x.startswith('WARN ')]; ae = [x for x in ae if not x.startswith('WARN ')]
    if aw: out('WARN', 'what this adds to earlier work: ' + '; '.join(aw))
    if ae: out('FAIL', 'what this adds to earlier work: ' + '; '.join(ae))
    re_ = relation_errors(meta)
    rw = [x[5:] for x in re_ if x.startswith('WARN ')]; re_ = [x for x in re_ if not x.startswith('WARN ')]
    if rw: out('WARN', 'related research: ' + '; '.join(rw))
    out('FAIL' if re_ else 'PASS', 'related research' + (': ' + '; '.join(re_[:6]) if re_ else
        f': themes stated, {len(meta.get("related") or [])} typed relation(s)' + (' (none genuinely relate)' if meta.get('related') == [] else '')))
    qe = question_entry_warnings(meta)
    out('WARN' if qe and qe[0].startswith('no question page') else 'PASS', 'question page' + (': ' + qe[0] if qe else ': hand-written entry in questions.json'))
    ul = undeclared_link_warnings(meta)
    if ul: out('WARN', 'study links: ' + '; '.join(ul))
    xe = explorer_theme_errors(meta)
    out('FAIL' if xe else 'PASS', 'explorer theme' + (': ' + '; '.join(xe) if xe else f': {json.load(open(os.path.join(ROOT, "explorer-themes.json")))["studies"][meta["slug"]]}'))
    ce = connection_errors(meta)
    cw = [x[5:] for x in ce if x.startswith('WARN ')]; ce = [x for x in ce if not x.startswith('WARN ')]
    if cw: out('WARN', 'connections: ' + '; '.join(cw))
    out('FAIL' if ce else 'PASS', 'connections' + (': ' + '; '.join(ce) if ce else f': {len(meta.get("connections") or [])} untested connection(s) stated' + (' (none)' if meta.get('connections') == [] else '')))
    le = lineage_errors(meta)
    lw = [x[5:] for x in le if x.startswith('WARN ')]; le = [x for x in le if not x.startswith('WARN ')]
    if lw: out('WARN', 'lineage: ' + '; '.join(lw[:5]))
    out('FAIL' if le else 'PASS', 'lineage' + (': ' + '; '.join(le[:5]) if le else f': origins and {len(meta.get("depends_on") or [])} dependency(ies) stated'))
    nq = next_question_overlaps(meta, d)
    out('WARN' if nq else 'PASS', 'next questions' + (': near-repeats of other studies (rewrite as a different angle or use addresses): ' + '; '.join(nq[:5]) if nq else ': distinct from other studies\' next questions'))
    st = search_title_errors(meta)
    out('FAIL' if st else 'PASS', 'search title and headline length' + (': ' + '; '.join(st) if st else f': {len(meta["search_title"].strip())} and {len(meta["title"].strip())} characters'))
    sd = search_description_errors(meta)
    out('FAIL' if sd else 'PASS', 'search description' + (': ' + '; '.join(sd) if sd else f': {len(meta["search_description"].strip())} characters, finding-led'))
    if (dw := discovery_warnings(meta)): out('WARN', 'discovery: ' + '; '.join(dw))
    else: out('PASS', 'discovery: search card, year in the description, quote line and keywords present')
    if (cw := context_link_warning(page)): out('WARN', 'context links: ' + cw)
    me = mention_errors(meta, page)
    out('FAIL' if me else 'PASS', 'links' + (': ' + '; '.join(me[:6]) if me else f': {len(meta.get("mentions") or [])} named source(s) linked wherever mentioned'))
    sg = sign.status(d)
    out('PASS' if sg == 'signed' else ('WARN' if sg == 'unsigned' else 'FAIL'), 'signature' + (
        ': SHA256SUMS signed and matches every file' if sg == 'signed' else
        ': not signed yet (dispatch sign-release.yml on the branch; RUNBOOK "Signed releases")' if sg == 'unsigned' else f': {sg}'))
    import consistency_check
    slug = os.path.basename(os.path.abspath(d))
    cx = [p for p in consistency_check.check() if slug in p]
    out('FAIL' if cx else 'PASS', 'cross-study consistency' + (': ' + '; '.join(cx[:5]) if cx else
        ': every reused figure matches its source study'))
    out(*doi_status(meta))
    for lvl, msg in res: print(f'{lvl:4}  {msg}')
    fails = sum(1 for l, _ in res if l == 'FAIL')
    print(f'\nRELEASE CHECK {"PASSED" if not fails else "FAILED"} ({fails} failure(s), {sum(1 for l, _ in res if l == "WARN")} warning(s))')
    return 0 if not fails else 1

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    sys.exit(main(sys.argv[1].rstrip('/')))
