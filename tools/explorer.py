#!/usr/bin/env python3
"""
explorer.py: the "Bitcoin research map" (name: founder, December 28, 2026), the interactive map of how our studies connect (page /research/explore/).

Design (founder, December 28, 2026, "Lets go with A"): one ring with every study as a dot, grouped by theme. While the
names fit (FIT in explorer.js) they stand beside the dots; with more studies the ring shows dots and theme names, and a
theme opens into a named view. It replaces the drill-down of December 17, 2026. Launched on the founder's go of
December 28, 2026 ("Right after #22 is live"), with 12 published studies: build.py makes the page, and links it from the
research register, while LAUNCH_APPROVED is True and at least LAUNCH_AT studies are published, or for a local preview with TEN_EXPLORER_PREVIEW=1 (then marked noindex). Links are never called "tested".

What the map may show (founder, December 17, 2026: "make sure every tested link has a traceable basis in a published
study, and that possible connections are genuinely proposed research relationships rather than merely thematic
similarity"):

- Nodes are published studies only, placed by study.json themes.question (a big question from site.json
  research_themes) and their theme in explorer-themes.json, the editorial theme registry (founder, December 17, 2026:
  one primary theme per study, assigned when it is approved; new themes only for a genuinely distinct research area;
  public themes are kept apart from the granular internal tags such as themes.mechanism).
- A solid line is a relation a published study states in study.json "related" (with its note), a later study taking up
  another's question ("addresses"), or a declared use of another study's measure, dataset or finding. Each carries the
  study's own explanation. None is called "tested" unless a study tested it.
- A dotted line is a connection a published study poses as an untested question (study.json "connections").
- Never drawn: "part_of_theme" relations (a shared topic is shown by the grouping, never as a link), links to studies
  that are not published, and links without an explanation. check() refuses the first and last.

The script (tools/explorer.js) draws the map; the server-rendered page also lists every study by big question and
theme, so the page reads without JavaScript.

  python3 tools/explorer.py check
"""
import html, json, math, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'explorer.js')
NEVER = {'part_of_theme'}

def registry(root):
    """(themes {name: question}, studies {slug: theme}) from explorer-themes.json, the editorial theme registry."""
    p = os.path.join(root, 'explorer-themes.json')
    if not os.path.isfile(p):
        return {}, {}
    with open(p, encoding='utf-8') as f:
        r = json.load(f)
    return {t['name']: t['question'] for t in r.get('themes', [])}, dict(r.get('studies') or {})


def map_labels(root):
    """{slug: question} from explorer-themes.json: the name a study carries on the map when its own title is a statement
    we kept (founder, December 28, 2026). Only the map uses it; the study page keeps its title."""
    p = os.path.join(root, 'explorer-themes.json')
    if not os.path.isfile(p):
        return {}
    with open(p, encoding='utf-8') as f:
        return dict(json.load(f).get('map_labels') or {})


LAUNCH_AT = 12            # founder, December 28, 2026: launch right after study 22, the twelfth (it was 20)
LAUNCH_APPROVED = True    # founder's go of December 28, 2026, for the day study 22 went live (December 29, 2026)
EXTRA_LABELS = {'answers_question': 'Takes up its question', 'uses_measure': 'Uses its measure',
                'uses_dataset': 'Uses its dataset', 'uses_finding': 'Uses its finding'}
e = html.escape
PATH = '/research/explore/'
# Every word explorer.js shows besides the studies' own; {n} is a number. In DATA.t, so a translated map needs only other
# data. The last five are the card's and the "Where to go next" line's (see WORDS below).
UI = {'one': '1 study', 'many': '{n} studies', 'all': 'All {n} studies', 'themes': 'Themes', 'read': 'Read the study',
      'links': 'Links the studies explain', 'open': 'Questions we have not tested', 'from': 'From that study:',
      'none': 'No link to another study yet.', 'tap': 'Tap one to see its links.',
      'most': 'The map shows the {n} with the most links.',
      'intro': 'Tap a study to see what it found and what it connects to.', 'nomatch': 'No match'}
FIXED = {'stop': '. ', 'en': ''}   # not translated as text: tools/translate/translation.py sets them per language
CARD_MARK, NEXT_MARK = '<!--map:card-->', re.compile(r'<!--map:next:([a-z0-9-]+)-->')   # where a translated page shows its own card


# Links whose reviewed wording waits for the Monday window (English edits to translated pages merge on Mondays). The
# older wording did not pass the map's outside review, so these stay off the map until then (January 4, 2027). Empty
# this with that merge.
WAITING = {
    ('small-bitcoin-coins-are-spent-more-often', 'provides_context', 'big-bitcoin-coins-move-faster-but-the-gap-has-narrowed'),
    ('small-bitcoin-coins-are-spent-more-often', 'possible_connection', 'big-bitcoin-coins-move-faster-but-the-gap-has-narrowed'),
    ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 'possible_connection', 'when-bitcoin-blocks-come-slower-fees-rise'),
    ('which-currencies-do-bitcoin-amounts-round-to', 'builds_on', 'does-anyone-price-in-bitcoin'),
    ('which-currencies-do-bitcoin-amounts-round-to', 'uses_finding', 'does-anyone-price-in-bitcoin'),
}


def _study(root, slug):
    with open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8') as f:
        return json.load(f)


def live(n_published):
    """Whether build.py makes the page: once the founder has approved the launch and LAUNCH_AT is reached, or for a
    local preview."""
    return (LAUNCH_APPROVED and n_published >= LAUNCH_AT) or os.environ.get('TEN_EXPLORER_PREVIEW') == '1'


CARD_TITLE = 'Our Bitcoin research map'
CARD_TEXT = ('See which of our published studies link to each other, why, and which questions between them we have '
             'not tested yet.')
CARD_GO = 'Open the map'
RING = 'The dot with a ring around it is this study.'


def card(root, S, graph, n_published):
    """The one shared "Our Bitcoin research map" card for /reading-paths/ and the /research/ register
    (founder, December 17, 2026): an alternative way in, not a destination of its own, so it is in neither header nor
    nav. Empty until the page exists (same gate as the page, live()), so no link ever points at a missing page. The English card is English-only;
    CARD_MARK is where a translated page gets its own (localize)."""
    if not live(n_published):
        return ''
    return f'<!--en-only-->{_card(data(root, S, graph), e)}<!--/en-only-->{CARD_MARK}'


def _card(d, w, tag='h2', words=(CARD_TITLE, CARD_TEXT), me=None):
    """The one map card: the small picture beside the words, all of it the link (founder, December 29, 2026: "the links to
    research map should have visual example like the homepage"). w gives a string in the page's language, escaped; me is
    the study whose page it stands on."""
    head, *text = words
    return (f'<a class="card linked mapcard rx" href="{PATH}">{_thumb(d, me)}'
            f'<div><{tag}>{w(head)}</{tag}><p>{" ".join(w(t) for t in text)}</p><p class="go">{w(CARD_GO)} <span aria-hidden="true">→</span></p>'
            '</div></a>')


def card_css(root):
    """The map card's rules from static/style.css, for study pages, which carry their own styles."""
    with open(os.path.join(root, 'static', 'style.css'), encoding='utf-8') as f:
        css = f.read()
    colors = re.search(r'^\.rx(\{--c0:.*?\})$', css, re.M).group(1)
    return '.mapcard' + colors + re.search(r'/\* map card:.*?\*/\n(.*?)\n\n', css, re.S).group(1).replace('\n', '')


def next_card(root, S, graph, slug, entry):
    """The card under "Where to go next" on a study's page: the same picture with this study ringed and its lines dark."""
    return (f'<!--en-only-->{_next_card(data(root, S, graph), e, slug, entry["lead"], entry["text"])}<!--/en-only-->'
            f'<!--map:next:{slug}-->')


def _next_card(d, w, slug, lead, text):
    on_map = any(s['id'] == slug for s in d['studies'])
    return _card(d, w, 'h3', (lead, text) + ((RING,) if on_map else ()), slug)


def _thumb(d, me=None):
    """The small picture of the map on its cards (with one study ringed on that study's own page, me): the same dots, colours and lines as the map (explorer.js), drawn at
    build time from the same data, so it follows every new study. Decorative: the card's words carry the link."""
    q = {t: i for i, t in enumerate(d['themes'])}
    groups = {}
    for s in d['studies']:
        groups.setdefault(s['idea'], []).append(s)
    L = [s for _, v in sorted(groups.items(), key=lambda kv: (q[kv[1][0]['theme']], -len(kv[1]), kv[0])) for s in v]
    W, H, rx, ry, right_n, pos = 250, 190, 96, 78, math.ceil(len(L) / 2), {}
    for i, s in enumerate(L):
        right = i < right_n
        m, k = (right_n, i) if right else (len(L) - right_n, len(L) - 1 - i)
        v = (-1 + 2 * k / (m - 1)) * .94 if m > 1 else 0
        pos[s['id']] = (W / 2 + (rx if right else -rx) * math.sqrt(1 - v * v * .86), H / 2 + v * ry)
    pairs = {}  # one line per linked pair; solid if any of its links is stated
    for x in d['links']:
        k = tuple(sorted((x['a'], x['b'])))
        if k not in pairs or x['kind'] == 'stated':
            pairs[k] = x
    out = ''
    for x in pairs.values():
        (ax, ay), (bx, by) = pos[x['a']], pos[x['b']]
        cls = ' '.join((['o'] if x['kind'] == 'open' else []) + (['on' if me in (x['a'], x['b']) else 'off'] if me else []))
        cls = f' class="{cls}"' if cls else ''
        out += (f'<path{cls} d="M{ax:.0f},{ay:.0f} '
                f'Q{(ax + bx) / 4 + W / 4:.0f},{(ay + by) / 4 + H / 4:.0f} {bx:.0f},{by:.0f}"/>')
    r = max(1.5, min(7, .42 * 2 * ry * .94 / max(1, right_n - 1)))  # dots shrink before they touch
    for s in L:
        x, y = pos[s['id']]
        if s['id'] == me:
            out += f'<circle class="me" cx="{x:.0f}" cy="{y:.0f}" r="{r + 4.5:.3g}"/>'
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.3g}" style="fill:var(--c{q[s["theme"]]})"/>'
    return f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">{out}</svg>'


def home_card(root, S, graph, n_published):
    """The card under "What we study" on the home page (founder, December 29, 2026, on the HTML preview: "Now"). Same
    words and same gate as card(). The landing page of each language gets its own (localize_home)."""
    if not live(n_published):
        return ''
    return f'<!--en-only-->{_card(data(root, S, graph), e, "h3")}<!--/en-only-->'


def data(root, S, graph):
    """{themes, studies, links} for the map from relations_graph() (build.py)."""
    labels = dict(S.get('research_relations') or {}, **EXTRA_LABELS)
    themes = (S.get('research_themes') or {}).get('questions', [])
    reg_t, assigned = registry(root)
    named = map_labels(root)
    studies = []
    for n in graph['nodes']:
        sj = _study(root, n['id'])
        th = sj.get('themes') or {}
        if th.get('question') not in themes or assigned.get(n['id']) not in reg_t:
            continue
        title = sj.get('title') or n['title']
        studies.append({'id': n['id'], 'title': named.get(n['id'], title), 'page_title': title, 'theme': th['question'],
                        'idea': assigned[n['id']], 'finding': sj.get('finding_sentence', ''), 'date': sj.get('date', ''),
                        'url': n['url']})
    studies.sort(key=lambda s: s['date'])
    pub = {s['id'] for s in studies}  # only studies placed on the map; a link to any other would break it
    links, seen = [], set()
    for x in graph['edges']:
        if x['type'] in NEVER or x['status'] == 'pending' or not (x.get('explanation') or '').strip():
            continue
        if x['source'] not in pub or x['target'] not in pub or x['source'] == x['target']:
            continue
        if (x['source'], x['type'], x['target']) in WAITING:
            continue
        kind = 'open' if x['status'] == 'untested' else 'stated'
        key = (kind, x['type'], *sorted((x['source'], x['target'])))
        if key in seen:
            continue
        seen.add(key)
        links.append({'a': x['source'], 'b': x['target'], 'kind': kind,
                      'label': 'Possible connection' if kind == 'open' else labels.get(x['type'], 'Stated link'),
                      'text': x['explanation']})
    nxt = next((x for x in (S.get('where_next') or {}).get('entries', []) if x['href'] == PATH), None)
    words = [CARD_TITLE, CARD_TEXT, CARD_GO] + ([nxt['lead'], nxt['text'], RING] if nxt else [])
    return {'themes': themes, 'studies': studies, 'links': links, 't': dict(UI, **FIXED), 'words': words}


def check(root, S, graph):
    """Errors as strings: a published study with no theme, or a link the map must never draw."""
    errs = []
    themes = (S.get('research_themes') or {}).get('questions', [])
    reg_t, assigned = registry(root)
    for name, q in reg_t.items():
        if q not in themes:
            errs.append(f'explorer: theme {name!r} sits under {q!r}, which is not a big question in site.json research_themes')
    for slug, t in assigned.items():
        if t not in reg_t:
            errs.append(f'explorer: {slug} is given the theme {t!r}, which is not in the explorer-themes.json list')
    for n in graph['nodes']:
        th = _study(root, n['id']).get('themes') or {}
        if th.get('question') not in themes:
            errs.append(f'explorer: {n["id"]} has no themes.question from site.json research_themes, so it has no place on the map')
        t = assigned.get(n['id'])
        if t is None:
            errs.append(f'explorer: {n["id"]} has no theme in explorer-themes.json: give every approved study one primary '
                        'theme there (founder, December 17, 2026)')
        elif reg_t.get(t) not in (None, th.get('question')):
            errs.append(f'explorer: {n["id"]} is a study of {th.get("question")!r} but its theme {t!r} sits under {reg_t[t]!r}')
    for slug, q in map_labels(root).items():
        if slug not in {n['id'] for n in graph['nodes']}:
            errs.append(f'explorer: map_labels names {slug}, which is not a published study')
        if not q.endswith('?') or len(q) > 60:
            errs.append(f'explorer: the map label {q!r} must be a question of 60 characters or fewer')
    for x in graph['edges']:
        if x['type'] in NEVER:
            errs.append(f'explorer: {x["source"]} declares "{x["type"]}" with {x["target"]}: a shared topic is shown by '
                        'the grouping and is never a link (founder, December 17, 2026)')
        if x['status'] != 'pending' and not (x.get('explanation') or '').strip():
            errs.append(f'explorer: the link {x["source"]} - {x["target"]} ({x["type"]}) has no explanation, so it has '
                        'no traceable basis to show')
    return errs


def _static(d):
    """Every study by big question and theme, always shown under the map: readable without JavaScript and by search engines."""
    out = []
    for i, q in enumerate(d['themes']):
        st = [s for s in d['studies'] if s['theme'] == q]
        if not st:
            continue
        groups = {}
        for s in st:
            groups.setdefault(s['idea'], []).append(s)
        out.append(f'<div><h3><span class="dot d{i}"></span>{e(q)}</h3>' + ''.join(
            f'<h4>{e(t[:1].upper() + t[1:])}</h4><ul>' + ''.join(
                f'<li><a href="{e(s["url"])}">{e(s["title"])}</a></li>' for s in ss) + '</ul>' for t, ss in groups.items()) + '</div>')
    return '<div class="rx-q">' + ''.join(out) + '</div>'


def ld(root, S, graph):
    """The studies on the map as an ItemList, for search engines."""
    b = S['base_url']
    return [{'@type': 'ItemList', '@id': b + '/research/explore/#studies', 'name': 'Studies on the Bitcoin research map',
             'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': s['title'], 'url': b + s['url']}
                                 for i, s in enumerate(data(root, S, graph)['studies'], 1)]}]


def body(root, S, graph):
    d = data(root, S, graph)
    return f'''<div class="rx">
<p class="kicker-top muted small"><a href="/research/">Research</a> / Bitcoin research map</p>
<h1>Bitcoin research map: how our studies connect</h1>
<p class="lede">This is our Bitcoin research map. Every dot is one of our studies. Tap a dot to see what it found. Solid lines join studies where one explains how it connects to the other. Each dotted line marks an untested question about the two studies it joins.</p>
<div class="bar" hidden><!--map:legend-->{_legend(d)}<!--/map:legend-->
 <div class="find"><input type="search" id="q" placeholder="Find a study" aria-label="Find a study" autocomplete="off"><ul id="hits" hidden></ul></div>
</div>
<div class="wrap" hidden>
 <div class="stage"><nav class="bc" aria-label="Where you are" id="bc"></nav><svg id="g" role="group" aria-label="Bitcoin research map: each dot is one of our studies, and lines join studies that connect"></svg><div class="tip" id="tip" hidden></div>
  <ul class="key gk"><li><span class="ln"></span>One study explains the link</li><li><span class="ln dash"></span>A question we have not tested</li></ul></div>
 <aside><div id="panel" aria-live="polite"></div></aside>
</div>
<p>Each study asks a question about money, what Bitcoin transactions cost, or what the blockchain reveals, and says what it found and what it can't tell you. Studies on the same topic share a color band, which is not a link.</p>
<section class="rx-list" aria-labelledby="rx-h"><h2 id="rx-h">Questions our published studies asked</h2>
<!--map:list-->{_static(d)}<!--/map:list--></section>
</div>
<!--map:script-->{_script(d)}<!--/map:script-->'''


def _legend(d):
    return '<ul class="key">' + ''.join(f'<li><span class="dot d{i}"></span>{e(q)}</li>' for i, q in enumerate(d['themes'])
                                        if any(s['theme'] == q for s in d['studies'])) + '</ul>'


def _script(d):
    with open(SCRIPT, encoding='utf-8') as f:
        js = f.read()
    blob = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
    return f'''<script>{{const DATA={blob};
document.querySelector('.rx .bar').hidden=false;document.querySelector('.rx .wrap').hidden=false;
{js}
}}</script>'''


# ---------- the map in other languages (founder, December 29, 2026: "we want map all languages and on all language
# homepages") ----------
# The page is translated like any page (tools/translate/translation.py), with one difference. Its legend, study list and
# script change with every new study, so they are cut out (PART) and rebuilt from the same data in the reader's language.
# Every string in that data is listed at the end of the text to translate (WORDS), so one file per language holds, and one
# review reads, the page and its map. A string not translated yet, say a new study's, shows in English and never takes the
# map offline; `translate.py todo` lists the page until it is translated.
PART = re.compile(r'<!--map:(legend|list|script)-->.*?<!--/map:\1-->', re.S)
SLOT = re.compile(r'<div data-map="(legend|list|script)"></div>')
WORDS = '<section data-map-words>'
WORDS_BLOCK = re.compile(re.escape(WORDS) + r'.*?</section>', re.S)


def page_data(doc):
    """The map's data, read back from the built English page."""
    return json.loads(re.search(r'<script>\{const DATA=(.*);\n', doc).group(1).replace('<\\/', '</'))


def words(d):
    """Every English string of the map's data, once each, in an order that new studies and links only add to."""
    out = d['words'] + [v for k, v in d['t'].items() if k not in FIXED]
    out += [q for q in d['themes'] if any(s['theme'] == q for s in d['studies'])]
    for s in d['studies']:
        out += [s['idea'], s['title'], s['finding']]
    return list(dict.fromkeys(x for x in out + [x['text'] for x in d['links']] if x))


def source(doc):
    """The English text a translation of the map is made from: the page with its changing parts cut out and their strings listed."""
    listed = WORDS + ''.join(f'<p>{html.escape(x, quote=False)}</p>' for x in words(page_data(doc))) + '</section>'
    return PART.sub(r'<div data-map="\1"></div>', doc).replace('</main>', listed + '</main>', 1)


def fill(page, d, tr, live, tr_url, fixed):
    """The translated page with its map: d is the English data, tr {English: translation}, live {English address: (title,
    description)} of the pages in that language, tr_url(address) their address, fixed the language's FIXED values."""
    w = lambda x: tr.get(x, x)
    def study(s):
        here = s['url'] in live
        title = w(s['title'])
        page_title = title if s['page_title'] == s['title'] else html.unescape(live[s['url']][0]) if here else s['page_title']
        return dict(s, title=title, page_title=page_title, theme=w(s['theme']), idea=w(s['idea']), finding=w(s['finding']),
                    url=tr_url(s['url']) if here else s['url'], **({} if here else {'en': True}))
    d = dict(d, themes=[w(q) for q in d['themes']], studies=[study(s) for s in d['studies']],
             links=[dict(x, text=w(x['text'])) for x in d['links']], words=[],
             t=dict({k: w(v) for k, v in d['t'].items()}, **fixed))
    parts = {'legend': _legend, 'list': _static, 'script': _script}
    page = page.replace('placeholder="Find a study"', f'placeholder="{e(w("Find a study"))}"')
    return SLOT.sub(lambda m: parts[m.group(1)](d), WORDS_BLOCK.sub('', page))


def localize(page, d, tr):
    """A translated page with its own map card and "Where to go next" card (marks left by card() and build.py where_next);
    tr is None while the map is not live in that language, and the marks then go."""
    w = lambda x: html.escape(tr.get(x, x))
    page = page.replace(CARD_MARK, _card(d, w) if tr else '')
    return NEXT_MARK.sub(lambda m: _next_card(d, w, m.group(1), *d['words'][3:5]) if tr and len(d['words']) > 4 else '', page)


def localize_home(page, d, tr):
    """A language's landing page with the map card, after its list of studies."""
    card = '\n' + _card(d, lambda x: html.escape(tr.get(x, x)), 'h3') + '\n'
    m = re.search(r'<section class="tr-group" data-group="research">.*?</section>', page, re.S)
    at = m.end() if m else page.rindex('</main>')
    return page[:at] + card + page[at:]


if __name__ == '__main__' and sys.argv[1:] == ['check']:
    sys.path.insert(0, ROOT)
    import build as B
    errs = check(ROOT, B.S, B.relations_graph())
    print('\n'.join(errs) or f'explorer: {len(B.relations_graph()["nodes"])} studies, 0 errors')
    sys.exit(1 if errs else 0)
