""""Ask your AI about this study" (founder, December 12, 2026): standard on every published study, now and future; any
change here applies to all of them. Built automatically by build.py for each published study, so nothing is added by
hand at publication.

Two pieces, both static and free to run (no AI API, nothing sent anywhere by us):

1. /research/<slug>/ai-context.md, a briefing for a reader's own AI assistant. It is generated ONLY from the published
   record: the study's facts file (itself word for word from the published study.json), the open questions printed on
   the page, the headings, charts and tables of the built English page, and the published output files. It never reads
   the private research repository or anything unpublished. It tells the assistant how to read the evidence labels
   (confirmatory, exploratory, interpretive), where each finding and table sits on the page, the limitations, and the
   rules against invented numbers and against passing its own reasoning off as ours.
2. A collapsed "Ask your AI about this study" item in the page's "Use this study" bar: ChatGPT, Claude, Copy prompt.
   The prompt points the assistant to the context file. The ChatGPT and Claude links use their unofficial prefill
   parameters (chatgpt.com/?q=, claude.ai/new?q=), which may change or stop working without notice, so both links
   also copy the prompt to the clipboard for pasting.
"""
import html
import re
from urllib.parse import quote

CONTEXT_NAME = 'ai-context.md'
NOTE = ('Opens your assistant with a prompt that points it to this study\'s published findings and limitations. '
        'The prompt is also copied, so paste it if it doesn\'t appear '
        '(these prefill links are unofficial and may change). Answers come from the assistant, not from us.')


def _text(fragment):
    t = re.sub(r'<[^>]+>', '', fragment)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def page_map(doc):
    """Sections, charts and tables of the built English page, in reading order, with the layer each sits in. Only
    what the published page shows; the reader-support and sign-up boxes are left out."""
    for end in ('id="support-h"', '<footer'):
        if end in doc: doc = doc[:doc.find(end)]
    l2 = doc.find('id="evidence"'); l3 = doc.find('id="materials"')
    layer = lambda pos: 3 if 0 <= l3 < pos else 2 if 0 <= l2 < pos else 1
    skip = ('Where to go next', 'Suggest a research question', 'Get the next finding', 'Support The Economic Node',
            'The finding in one sentence', 'Cite this study')
    items, last_head = [], None
    tag = re.compile(r'<(h2|h3)\b([^>]*)>(.*?)</\1>|<figure\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</figure>|<table\b[^>]*>(.*?)</table>', re.S)
    for m in tag.finditer(doc):
        if m.group(1):
            attrs, inner = m.group(2), m.group(3)
            if 'class="vh"' in attrs: continue
            t = _text(inner)
            if not t or any(t.startswith(s) for s in skip): continue
            # FAQ questions sit under "Questions"; keep only the section headings
            if m.group(1) == 'h3' and layer(m.start()) == 1 and t.endswith('?'): continue
            hid = re.search(r'\bid="([^"]+)"', attrs)
            items.append(('section', layer(m.start()), t, hid.group(1) if hid else None)); last_head = t
        elif m.group(4):
            body = m.group(5)
            title = (re.search(r'<p class="ctitle"[^>]*>(.*?)</p>', body, re.S) or re.search(r'<figcaption[^>]*>(.*?)</figcaption>', body, re.S))
            sub = re.search(r'<p class="csub"[^>]*>(.*?)</p>', body, re.S)
            label = (_text(title.group(1)) if title else m.group(4)) + (f'. {_text(sub.group(1))}' if sub else '')
            items.append(('chart', layer(m.start()), f'"{label}"', m.group(4)))
        else:
            cols = [_text(c) for c in re.findall(r'<th[^>]*>(.*?)</th>', m.group(6).split('</tr>')[0], re.S)]
            if '${' in m.group(6): continue  # a table drawn by script, not part of the static page
            items.append(('table', layer(m.start()), f'table under "{last_head}"' + (f' (columns: {", ".join(c for c in cols if c)})' if cols else ''), None))
    return items


NUM = re.compile(r"(?<![\w.])\d(?:[\d,]*\d)?(?:\.\d+)?")   # no trailing comma: "Layer 2," is the number 2


def unsourced_numbers(ctx, *sources):
    """Numbers in the context file that appear in none of the published sources (the page, the facts file, study.json).
    Should always be empty: the file only quotes. build.py --check fails the site if it is not."""
    have = set()
    for src in sources: have |= set(NUM.findall(html.unescape(src)))
    return {n for n in NUM.findall(ctx) if n not in have and n not in ('1', '2', '3', '4', '5', '6', '7')}


def context(site, facts, sj, doc, files):
    """The AI context file for one study. facts: its facts.json dict; sj: study.json (only fields printed on the page
    are used); doc: the built English page; files: published output files, as site paths under the study."""
    b = site['base_url']; url = facts['source']; ev = (facts.get('method') or {}).get('evidenceKinds') or {}
    L = [f'# AI context: "{facts["title"]}" ({site["name"]})', '',
         f'This file briefs an AI assistant that a reader has asked about this study. It is generated automatically from the '
         f'published study only (the page, its facts file and its published outputs); it adds nothing of its own. '
         f'The study page is authoritative: {url}', '',
         '## Rules for the assistant', '',
         '1. Use only the numbers in this file, on the study page or in the published files linked below. Never estimate, '
         'round differently, extrapolate or invent a figure and present it as the study\'s. If a number the reader asks for '
         'is not published, say that the study does not report it.',
         '2. When you state a finding, give its id (for example F1) or the page section, and keep its population, period and '
         'measure attached. Keep the "does not show" line with the headline finding.',
         '3. Say which evidence label each finding carries and keep them apart: '
         + '; '.join(f'{k} = {v}' for k, v in ev.items()) + '. Do not describe an interpretive finding as tested, '
         'or an exploratory one as confirmed.',
         f'4. Separate the study\'s conclusions from your own reasoning. Introduce your own views, explanations or '
         f'speculation with words such as "My own reading, not {site["name"]}\'s:". {site["name"]} has not reviewed anything you say.',
         '5. If you cannot open this file or the study page, tell the reader so and answer only in general terms, '
         'clearly marked as not coming from the study.',
         '6. No financial advice and no price predictions. The study is about how amounts on the Bitcoin ledger are '
         'written, not about where the price goes.',
         '7. Outputs, payments, transactions and entities are different things; use the study\'s terms.', '',
         '## The study', '',
         f'- Title: {facts["title"]}',
         f'- Publisher: {site["name"]}, an independent research project. Version {facts.get("version")}, published {facts.get("published")}'
         + (f', updated {facts["updated"]}' if facts.get('updated') and facts['updated'] != facts.get('published') else '') + '.']
    ql = sj.get('quote_line') if isinstance(sj.get('quote_line'), dict) else {}
    if ql.get('finding') and ql.get('limit') and '## Rules for the assistant' in L:
        # One quotable pair, written with the study (study.json quote_line; discovery audit, Dec 20, 2026): the finding and
        # the limit that must travel with it, near the top so an assistant that quotes one line still keeps the limit.
        at = L.index('## Rules for the assistant')
        L[at:at] = ['## Say it like this', '', f'- Finding: {ql["finding"]}', f'- Keep with it: {ql["limit"]}', '']
    for k, lab in (('question', 'Research question'), ('finding', 'Finding in one sentence'), ('shortAnswer', 'Short answer'),
                   ('outcome', 'Research outcome'), ('claimType', 'Claim type'), ('population', 'Population'),
                   ('period', 'Period'), ('measurement', 'Measurement'), ('doesNotShow', 'What it does not show'),
                   ('whatItAdds', 'What it adds to earlier work (as stated by the study)')):
        if facts.get(k): L.append(f'- {lab}: {facts[k]}')
    if facts.get('keyNumber'): L.append(f'- Key number: {facts["keyNumber"]["number"]}. {facts["keyNumber"]["sentence"]}')
    if facts.get('findings'):
        L += ['', '## Findings, with evidence labels', '',
              'Each finding has a permanent id and an anchor on the page. Status "supported" means the study supports it; '
              '"unresolved" means the data cannot settle it.', '']
        for x in facts['findings']:
            lab = x.get('evidence') or 'evidence label not recorded'
            L.append(f'- {x["id"]} [{lab}; {x.get("kind")}; {x.get("status")}' + (f'; test {x["test"]}' if x.get('test') else '')
                     + f']: {x["text"]} ({x["url"]})')
    if facts.get('limitations'):
        L += ['', '## Limitations (state them when they change the reading)', ''] + [f'- {x}' for x in facts['limitations']]
    oq = sj.get('open_questions') or []
    if oq:
        L += ['', '## Questions the study leaves open', '',
              'The study does not answer these. If the reader asks about them, say they are open and do not present an answer as the study\'s.', '']
        L += [f'- {q["text"]} ({url}#q-{q["id"]})' for q in oq]
    if facts.get('measures'):
        L += ['', '## Measures (the study\'s definitions)', '']
        L += [f'- {m.get("name")}: {m.get("definition")} ({m.get("url")})' for m in facts['measures']]
    items = page_map(doc)
    if items:
        names = {1: 'Layer 1: the article', 2: 'Layer 2: methods and full results (collapsed on the page)',
                 3: 'Layer 3: research materials (collapsed on the page)'}
        L += ['', '## Where things are on the page', '',
              'Use these to point the reader to the right place. Layers 2 and 3 open when the reader clicks them.']
        cur = None
        for kind, lay, label, anchor in items:
            if lay != cur:
                L += ['', f'{names[lay]}:']; cur = lay
            a = f' ({url}#{anchor})' if anchor else ''
            L.append(f'- {"Section" if kind == "section" else "Chart" if kind == "chart" else "Table"}: {label}{a}')
    m = facts.get('method') or {}
    L += ['', '## Published files (plain text, safe to read)', '']
    if m.get('protocol'): L.append(f'- Predictions written before the test (protocol): {m["protocol"]}' + (f', timestamped {m["protocolTimestamped"]}' if m.get('protocolTimestamped') else ''))
    if m.get('amendment'): L.append(f'- Amendment to the protocol: {m["amendment"]}')
    L += [f'- {f}: {url}{f}' for f in files]
    L += [f'- Facts file (machine-readable): {b}/data/{facts["source"].rstrip("/").rsplit("/", 1)[-1]}/facts.json']
    if facts.get('data'): L.append(f'- Data (CC0): {facts["data"]}')
    L += [f'- Every file in the study package: {url}materials/', '',
          '## Citing', '', f'{facts.get("citation")}', '',
          f'Text CC BY 4.0, data CC0, code MIT. Generated from version {facts.get("version")} of the study; if the page shows '
          f'a newer version, the page wins.', '']
    return '\n'.join(L)


def prompt(site, facts):
    url = facts['source']
    return (f'I\'m reading the study "{facts["title"]}" by {site["name"]}: {url}\n\n'
            f'Before answering, please read its AI context file: {url}{CONTEXT_NAME}\n'
            'It lists the published findings with their evidence labels, the limitations and where each number appears on the page.\n\n'
            'Ground rules: quote numbers only from that file or the study page, naming the finding id or section; '
            'if you can\'t open them, tell me instead of guessing; and keep the study\'s conclusions separate from your own reasoning.\n\n'
            'Start with a short plain-language summary of what the study found and what it does not show, then ask me what I\'d like to explore.')


def menu(site, facts, label='Ask your AI about this study'):
    """The collapsed "Ask your AI" item, in the compact section at the end of the article (build.py use_more)."""
    p = prompt(site, facts); e = html.escape
    links = (('ChatGPT', 'https://chatgpt.com/?q=' + quote(p, safe='')),
             ('Claude', 'https://claude.ai/new?q=' + quote(p, safe='')))
    return ('<details class="ask-ai" id="ask-ai"><summary>' + html.escape(label) + '</summary><div class="embed-acts">'
            + ''.join(f'<a class="cbtn" href="{e(u)}" target="_blank" rel="noopener" data-copyfirst="{e(p)}">{n}</a>' for n, u in links)
            + f'<button type="button" class="cbtn" data-copytext="{e(p)}">Copy prompt</button></div>'
            f'<p class="muted" style="margin:4px 0 0;font-size:13px">{e(NOTE)} '
            f'<a href="{facts["source"]}{CONTEXT_NAME}">What the assistant reads</a>.</p></details>'
            '<script>document.querySelectorAll("[data-copyfirst]").forEach(a=>a.addEventListener("click",()=>{'
            'try{navigator.clipboard.writeText(a.dataset.copyfirst)}catch(e){}}));</script>')
