#!/usr/bin/env python3
"""
explorer.py: "Explore the research", the interactive map of how our studies connect (page /research/explore/).

Founder decisions, December 17, 2026: the design is the drill-down network (version 3 with his refinements; preview
previews/scale-2026-12-17/network-drilldown-scale-v5.html): an overview of the big questions, then the themes of one
question, then the studies of one theme and their links. It launches automatically at 20 published studies (founder, December 17, 2026, 19:07Z and 19:17Z: "post this page
automatically at 20 studies"): build.py makes the page, and links it from the research register, once LAUNCH_AT studies
are published, or for a local preview with TEN_EXPLORER_PREVIEW=1 (then marked noindex). Solid lines are called
"Links stated in published studies", never "tested links".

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
import html, json, os, sys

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


LAUNCH_AT = 20
EXTRA_LABELS = {'answers_question': 'Takes up its question', 'uses_measure': 'Uses its measure',
                'uses_dataset': 'Uses its dataset', 'uses_finding': 'Uses its finding'}
e = html.escape


def _study(root, slug):
    with open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8') as f:
        return json.load(f)


def live(n_published):
    """Whether build.py makes the page: at LAUNCH_AT published studies, or for a local preview."""
    return n_published >= LAUNCH_AT or os.environ.get('TEN_EXPLORER_PREVIEW') == '1'


CARD_TITLE = 'Explore how our research connects'
CARD_TEXT = ('See how published studies relate to one another, which links have been established, '
             'and which questions remain open.')
CARD_CSS = ('<style>.xcard{margin:28px 0;padding:16px 20px;border:1px solid var(--line);border-radius:10px;background:var(--soft);'
            'font-family:var(--sans)}.xcard h2{font:600 1.05rem/1.3 var(--sans);margin:0 0 4px}.xcard p{margin:0 0 8px;font-size:var(--t-small);'
            'color:var(--ink2)}.xcard a.xgo{font-weight:600}</style>')


def card(n_published):
    """The one shared "Explore how our research connects" card for /reading-paths/ and the /research/ register
    (founder, December 17, 2026): an alternative way in, not a destination of its own, so it is in neither header nor
    nav. Empty until the page exists (same gate as the page, live()), so no link ever points at a missing page. The
    wording is translated with the page that carries it."""
    if not live(n_published):
        return ''
    return (CARD_CSS + f'<aside class="xcard" aria-labelledby="xcard-h"><h2 id="xcard-h">{e(CARD_TITLE)}</h2><p>{e(CARD_TEXT)}</p>'
            '<p style="margin-bottom:0"><a class="xgo" href="/research/explore/">Open the explorer</a></p></aside>')


def data(root, S, graph):
    """{themes, studies, links} for the map from relations_graph() (build.py)."""
    labels = dict(S.get('research_relations') or {}, **EXTRA_LABELS)
    themes = (S.get('research_themes') or {}).get('questions', [])
    reg_t, assigned = registry(root)
    studies = []
    for n in graph['nodes']:
        sj = _study(root, n['id'])
        th = sj.get('themes') or {}
        if th.get('question') not in themes or assigned.get(n['id']) not in reg_t:
            continue
        studies.append({'id': n['id'], 'title': sj.get('title') or n['title'], 'theme': th['question'],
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
        kind = 'open' if x['status'] == 'untested' else 'stated'
        key = (kind, x['type'], *sorted((x['source'], x['target'])))
        if key in seen:
            continue
        seen.add(key)
        links.append({'a': x['source'], 'b': x['target'], 'kind': kind,
                      'label': 'Possible connection' if kind == 'open' else labels.get(x['type'], 'Stated link'),
                      'text': x['explanation']})
    return {'themes': themes, 'studies': studies, 'links': links}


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
    for x in graph['edges']:
        if x['type'] in NEVER:
            errs.append(f'explorer: {x["source"]} declares "{x["type"]}" with {x["target"]}: a shared topic is shown by '
                        'the grouping and is never a link (founder, December 17, 2026)')
        if x['status'] != 'pending' and not (x.get('explanation') or '').strip():
            errs.append(f'explorer: the link {x["source"]} - {x["target"]} ({x["type"]}) has no explanation, so it has '
                        'no traceable basis to show')
    return errs


def _static(d):
    """Every study by big question and theme, readable without JavaScript (and by search engines)."""
    out = []
    for q in d['themes']:
        st = [s for s in d['studies'] if s['theme'] == q]
        if not st:
            continue
        groups = {}
        for s in st:
            groups.setdefault(s['idea'], []).append(s)
        out.append(f'<h2>{e(q)}</h2>' + ''.join(
            f'<h3>{e(t[:1].upper() + t[1:])}</h3><ul>' + ''.join(
                f'<li><a href="{e(s["url"])}">{e(s["title"])}</a></li>' for s in ss) + '</ul>' for t, ss in groups.items()))
    return ''.join(out)


def body(root, S, graph):
    d = data(root, S, graph)
    with open(SCRIPT, encoding='utf-8') as f:
        js = f.read()
    blob = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
    n, k = len(d['studies']), sum(1 for x in d['links'] if x['kind'] == 'stated')
    o = len(d['links']) - k
    return f'''<div class="rx">
<p class="kicker-top muted small"><a href="/research/">Research</a> / Explore the research</p>
<h1>How our studies connect</h1>
<p class="lede">Start with the big questions. Tap one to see its themes, then tap a theme to see its studies and how they link.</p>
<p class="muted small">{n} published studies. A solid line is a link a published study states, with its reason. A dotted line is a possible connection a study raises as an untested question, not a finding. Studies on the same topic are grouped, not linked.</p>
<div class="bar" hidden>
 <div class="find"><input type="search" id="q" placeholder="Find a study" aria-label="Find a study" autocomplete="off"><ul id="hits" role="listbox" hidden></ul></div>
</div>
<div class="wrap" hidden>
 <div><div class="stage"><nav class="bc" aria-label="Where you are" id="bc"></nav><svg id="g" role="img" aria-label="Map of our research at the current level"></svg>
  <ul class="key gk"><li><span class="ln"></span>Link stated in a published study (solid)</li><li><span class="ln dash"></span>Possible connection, untested (dotted)</li><li><span class="thick"></span>Thicker = more links</li></ul></div><div id="quick" class="quick" hidden aria-live="polite"></div></div>
 <aside id="side"><div id="panel" aria-live="polite"></div><div id="out"></div><h2 class="lh" id="lh"></h2><ul class="items" id="items"></ul><button class="moreb" id="moreb" hidden></button></aside>
</div>
<div id="rx-static">{_static(d)}</div>
<p class="muted small">The links come from each study's own record and are also published as data in <a href="/research/relations.json">relations.json</a>. {k} stated link{"" if k == 1 else "s"} and {o} possible connection{"" if o == 1 else "s"} so far.</p>
</div>
<script>{{const DATA={blob};
document.querySelector('.rx .bar').hidden=false;document.querySelector('.rx .wrap').hidden=false;document.getElementById('rx-static').hidden=true;
{js}
}}</script>'''


if __name__ == '__main__' and sys.argv[1:] == ['check']:
    sys.path.insert(0, ROOT)
    import build as B
    errs = check(ROOT, B.S, B.relations_graph())
    print('\n'.join(errs) or f'explorer: {len(B.relations_graph()["nodes"])} studies, 0 errors')
    sys.exit(1 if errs else 0)
