#!/usr/bin/env python3
"""
reading_paths.py: reading paths by reader question (founder decision, December 17, 2026; page /reading-paths/).

A reading path is one reader question with a short list of our studies that bear on it. Paths are grouped under the
big questions in site.json research_themes. The data lives in reading-paths.json; build.py renders the page with
body() and runs check() in --check. Rules (founder, December 17, 2026):

- A path is an editorial reading order, never a chain of proven steps. No arrows, no "next", "then", "builds on",
  "follow-up", "leads to" or causal "so" (check() refuses them, except in a plain denial such as "not a follow-up").
  Each step says why its study is in the path, not how it follows the one before. The page carries the note that says
  so.
- A step shows its study's finding and "What it doesn't show" from the study's own study.json, so a path never
  restates a finding in other words.
- A study that is not published yet shows only while it is booked on the public /releases/ page (title, date and
  reader question from the booking). Once it is published it shows as a normal step. A step that is neither is left
  out until it is.

Built to scale to dozens of paths and hundreds of studies without a redesign: the server-rendered page lists every
path in full (readable without JavaScript, and what translations work from); a small script adds search, big-question
filters (topics by their short names from research_themes.short, wrapping onto new lines rather than
scrolling sideways), at most four paths per group until "Show all", and the first five studies of a long path until "Show more".

  python3 tools/reading_paths.py check
"""
import datetime as dt, html, json, os, re, sys, tomllib

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DATA = os.path.join(ROOT, 'reading-paths.json')
# Sequence or causal wording a path never uses (founder, December 17, 2026). "not a follow-up" style denials pass.
CHAIN = re.compile(r'(?<!not a )(?<!not an )\b(next|then|builds? on|built on|follow[- ]?ups?|follows? on|leads? to|'
                   r'therefore|hence|as a result|which means|so)\b', re.I)
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
AUTO_MAX = 8   # most steps a path may reach through automatic additions; past that a person curates the path
STEPS_SHOWN, PATHS_SHOWN = 5, 4   # what the script shows before "Show more" / "Show all"
SHORT_MAX = 24   # longest short topic name, so the topic filter stays compact on a phone


def load(root=ROOT):
    return json.load(open(os.path.join(root, 'reading-paths.json'), encoding='utf-8'))


def _study(root, slug):
    p = os.path.join(root, 'studies', slug, 'study.json')
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else None


def long_date(d):
    d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
    return f'{d:%B} {d.day}, {d.year}'


def check_short(rt):
    """Errors in site.json research_themes.short, the short topic names on the /reading-paths/ filter, and in
    research_themes.label, the question each topic shows as its heading."""
    qs, errs = rt.get('questions', []), []
    for k, v in (rt.get('label') or {}).items():
        if k.startswith('_'): continue
        if k not in qs: errs.append(f'research_themes.label: {k!r} is not one of research_themes.questions')
        if not isinstance(v, str) or not v.strip(): errs.append(f'research_themes.label: the heading for {k!r} is empty')
    for k, v in (rt.get('short') or {}).items():
        if k.startswith('_'): continue
        if k not in qs: errs.append(f'research_themes.short: {k!r} is not one of research_themes.questions')
        if not isinstance(v, str) or not v.strip() or len(v) > SHORT_MAX:
            errs.append(f'research_themes.short: the name for {k!r} must be 1 to {SHORT_MAX} characters')
    return errs


def check(root=ROOT, themes=None):
    """Errors in reading-paths.json, as a list of strings (empty when it is fine)."""
    errs, data = [], load(root)
    themes = themes if themes is not None else json.load(open(os.path.join(root, 'site.json'), encoding='utf-8')).get(
        'research_themes', {}).get('questions', [])
    known = set(os.listdir(os.path.join(root, 'studies'))) if os.path.isdir(os.path.join(root, 'studies')) else set()
    rel = os.path.join(root, 'distribution', 'releases.toml')
    if os.path.isfile(rel):
        known |= {r.get('slug') for r in tomllib.load(open(rel, 'rb')).get('release', [])}
    st = data.get('start') or {}
    if st:
        if st.get('study') not in known: errs.append(f'reading-paths.json start: {st.get("study")!r} is not a study')
        if not (st.get('why') or '').strip(): errs.append('reading-paths.json start: "why" is missing')
        m = CHAIN.search(st.get('why') or '')
        if m: errs.append(f'reading-paths.json start: {m.group(0)!r} reads as a chain of steps')
    seen = set()
    for p in data.get('paths', []):
        pid = p.get('id', '')
        if not SLUG.match(pid): errs.append(f'reading path id {pid!r} must be lowercase letters, digits and hyphens')
        if pid in seen: errs.append(f'reading path id {pid!r} is used twice')
        seen.add(pid)
        for k in ('question', 'group', 'intro'):
            if not (p.get(k) or '').strip(): errs.append(f'reading path {pid}: {k} is missing')
        if p.get('group') and p['group'] not in themes:
            errs.append(f'reading path {pid}: group {p["group"]!r} is not one of site.json research_themes.questions')
        if not p.get('steps'): errs.append(f'reading path {pid}: no steps')
        texts = [('intro', p.get('intro', ''))]
        slugs = []
        for i, s in enumerate(p.get('steps') or [], 1):
            if not SLUG.match(s.get('study') or ''): errs.append(f'reading path {pid} step {i}: study must be a slug')
            if not (s.get('why') or '').strip(): errs.append(f'reading path {pid} step {i}: "why" is missing')
            texts.append((f'step {i} why', s.get('why', '')))
            slugs.append(s.get('study'))
        if len(slugs) != len(set(slugs)): errs.append(f'reading path {pid}: a study appears twice')
        for i, slug in enumerate(slugs, 1):
            if slug and SLUG.match(slug) and slug not in known:
                errs.append(f'reading path {pid} step {i}: {slug!r} is not a study in studies/ or a booking in '
                            'distribution/releases.toml (a typo, or a renamed study, would hide the step)')
        for where, t in texts:
            m = CHAIN.search(t)
            if m: errs.append(f'reading path {pid} {where}: {m.group(0)!r} reads as a chain of steps; say why the study '
                              'is in the path instead (founder rule, December 17, 2026)')
    return errs


def steps(root, path, published, booked):
    """The steps of a path as shown today: published studies in full, booked ones as "Coming", others left out."""
    out = []
    for s in path['steps']:
        slug = s['study']
        if slug in published:
            sj = _study(root, slug) or {}
            out.append({'kind': 'study', 'slug': slug, 'title': published[slug].get('title') or sj.get('title'),
                        'date': sj.get('date') or published[slug].get('date'), 'finding': sj.get('finding_sentence', ''),
                        'limit': sj.get('does_not_show', ''), 'why': s['why']})
        elif slug in booked:
            b = booked[slug]
            out.append({'kind': 'coming', 'slug': slug, 'title': b['title'], 'date': b['date'], 'question': b.get('question', ''),
                        'why': s['why']})
    return out


def auto_steps(root, paths, published):
    """A published study that no reading path names yet is added to a path by itself (founder, Dec 24, 2026: nothing manual):
    the first path, in file order, holding a study with the same explorer theme (explorer-themes.json), else the first path of the
    same big question. Its "why" is the study's own reader question, so it says nothing the study does not. Hand-written steps
    are never changed; a path stops growing by itself at AUTO_MAX steps, and a study that fits no path (or a full one) waits for an editor; to choose another path or wording, add the step to reading-paths.json."""
    try:
        et = json.load(open(os.path.join(root, 'explorer-themes.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return paths
    theme, question = et.get('studies') or {}, {t['name']: t['question'] for t in et.get('themes') or []}
    named = {st.get('study') for p in paths for st in p.get('steps') or []}
    paths = [dict(p, steps=list(p.get('steps') or [])) for p in paths]
    for slug in published:
        if slug in named or slug not in theme:
            continue
        match = next((p for p in paths if any(theme.get(st.get('study')) == theme[slug] for st in p['steps'])), None) \
            or next((p for p in paths if p.get('group') == question.get(theme[slug])), None)
        sj = _study(root, slug) or {}
        if match is not None and len(match['steps']) < AUTO_MAX and (sj.get('reader_question') or '').strip():
            match['steps'].append({'study': slug, 'why': 'It tests this question: ' + sj['reader_question'].strip(), 'auto': True})
    return paths


def visible(root, reg, booked_list):
    """[(path, steps)] for every path with at least one published step, in file order."""
    published = {x['slug']: x for x in reg['studies'] if x.get('published')}
    booked = {b['slug']: b for b in booked_list}
    out = []
    paths = auto_steps(root, load(root).get('paths', []), published)
    for p in paths:
        st = steps(root, p, published, booked)
        if any(x['kind'] == 'study' for x in st):
            out.append((p, st))
    return out


def _meta(st):
    n, pub = len(st), sum(x['kind'] == 'study' for x in st)
    return f'{n} {"study" if n == 1 else "studies"} · ' + ('all published' if pub == n else f'{pub} published so far')


def _step_html(x, seen=None):
    """One step. A study already shown in full in an earlier path on this page (seen: {slug: (path id, question)})
    appears compactly: its title, why it is in this path, and a link to the full summary (UX audit, founder decision
    Dec 19, 2026: the same finding and limits repeated two or three times made the page long)."""
    e = html.escape
    if x['kind'] == 'study' and seen and x['slug'] in seen:
        pid, pq = seen[x['slug']]
        return (f'<li class="again"><span class="badge b-study">Study</span> <span class="muted">{long_date(x["date"])}</span>\n'
                f'<a class="pt" href="/research/{e(x["slug"])}/">{e(x["title"])}</a>\n'
                f'<p class="why"><b>Why it is in this path:</b> {e(x["why"])}</p>'
                f'<p class="lim muted">Its finding and limits are summarized under <a href="#{e(pid)}">{e(pq)}</a>.</p></li>')
    if x['kind'] == 'study':
        return (f'<li><span class="badge b-study">Study</span> <span class="muted">{long_date(x["date"])}</span>\n'
                f'<a class="pt" href="/research/{e(x["slug"])}/">{e(x["title"])}</a>\n'
                f'<p class="find">{e(x["finding"])}</p><p class="why"><b>Why it is in this path:</b> {e(x["why"])}</p>'
                + (f'<p class="lim"><b>What it doesn\'t show:</b> {e(x["limit"])}</p>' if x['limit'] else '') + '</li>')
    # Booked steps and the published count change with each release, so translations keep them in English
    # (<!--tr-keep:inline-->, tools/translate/translation.py) instead of going offline until the next review.
    return (f'<!--tr-keep:inline--><li class="soon"><span class="badge">Coming</span> <span class="muted">Booked for {long_date(x["date"])}</span>\n'
            f'<span class="pt">{e(x["title"])}</span>\n'
            + (f'<p class="find">{e(x["question"])}</p>' if x['question'] else '')
            + f'<p class="why">{e(x["why"])} Dates can move, so check the <a href="/releases/">research program</a>.</p></li><!--/tr-keep-->')


def topic_id(short_name):
    """A topic's address from its short name ("Rules and incentives" -> rules-and-incentives), as build.py topic_id."""
    return re.sub(r'[^a-z0-9]+', '-', short_name.lower()).strip('-')


def start_card(root, reg):
    """"New here?": one published study suggested for a first read (reading-paths.json "start"). Left out if the
    study is not published."""
    e, st = html.escape, load(root).get('start') or {}
    pub = {x['slug']: x for x in reg['studies'] if x.get('published')}
    slug = st.get('study')
    if slug not in pub: return ''
    sj = _study(root, slug) or {}
    return (f'<aside class="rp-start" aria-labelledby="rp-start-h"><p class="kicker-top" id="rp-start-h">New here? Start with this study</p>'
            f'<a class="pt" href="/research/{e(slug)}/">{e(pub[slug].get("title") or sj.get("title", ""))}</a>'
            f'<p class="find">{e(sj.get("finding_sentence", ""))}</p><p class="why">{e(st.get("why", ""))}</p>'
            f'<p class="go"><a href="/research/{e(slug)}/">Read the study</a></p></aside>')


def body(S, root, reg, booked_list, explore_card='', signup=''):
    """The /reading-paths/ page: every path in full, grouped by big question, plus the script that adds search,
    filters and "Show more" for when there are many."""
    e = html.escape
    vis = visible(root, reg, booked_list)
    groups = [g for g in S.get('research_themes', {}).get('questions', []) if any(p['group'] == g for p, _ in vis)]
    out = ['<div class="rp">', '<p class="kicker-top">Start here</p>', '<h1>Start with a question</h1>',
           # One short line, then the questions (entry-page test, founder approval Dec 20, 2026: with the questions first
           # and no topic filter, 9 of 12 simulated newcomers tapped a question, against 8 with two paragraphs and a filter
           # ahead of them).
           '<p class="lede">You don\'t need to know Bitcoin. Pick the question you would most like answered.</p>']
    vis = visible(root, reg, booked_list)
    if vis:
        out.append('<div class="qs"><ul class="toc" aria-label="All questions">'
                   + ''.join(f'<li><a href="#{e(p["id"])}">{e(p["question"])}</a></li>' for p, _ in vis) + '</ul></div>')
    out.append(start_card(root, reg))
    if not vis:
        out.append('<p>No reading paths yet.</p></div>')
        return '\n'.join(out)
    short = S.get('research_themes', {}).get('short', {})
    label = S.get('research_themes', {}).get('label', {})   # the question readers see as the group heading
    # data-id is the topic address (?topic=money), the same one the research register and charts use (build.py topic_id)
    chips = ''.join(f'<button type="button" aria-pressed="false" data-g="{i}" data-id="{topic_id(short.get(g, g))}" title="{e(label.get(g, g))}">{e(short.get(g, g))} <b></b></button>'
                    for i, g in enumerate(groups))
    out.append('<div class="finder" hidden><div class="tools"><input type="search" id="rp-q" placeholder="Find a question or a study" '
               'aria-label="Find a reading path" autocomplete="off"></div>'
               f'<div class="chips" role="group" aria-labelledby="rp-topic"><span class="clab" id="rp-topic">Topic</span><button type="button" aria-pressed="true" data-g="">All <b></b></button>{chips}</div>'
               '<p class="count muted" id="rp-count" aria-live="polite"></p></div>')
    out.append('<p class="rp-order muted"><b>How to read a path.</b> The numbers are a suggested reading order, not a '
               'chain of proven steps. Each study stands on its own.</p>')
    seen = {}
    for i, g in enumerate(groups):
        ps = [(p, st) for p, st in vis if p['group'] == g]
        out.append(f'<section class="pgroup" data-g="{i}" aria-labelledby="g{i}-h"><h2 class="gh" id="g{i}-h">{e(label.get(g, g))}</h2>')
        for p, st in ps:
            # Search reads the question, intro and each step's title, finding and reason (Dec 18, 2026 audit: "difficulty"
            # found nothing because only titles were searched).
            words = ' '.join([p['question'], p['intro']] + [' '.join([x['title'], x.get('finding') or x.get('question') or '', x.get('why') or ''])
                                                             for x in st]).lower()
            out.append(f'<section class="path" id="{e(p["id"])}" data-t="{e(words)}" aria-labelledby="{e(p["id"])}-h">'
                       f'<h3 id="{e(p["id"])}-h">{e(p["question"])}</h3><p class="intro">{e(p["intro"])}</p>'
                       '<ol class="steps2">' + ''.join(_step_html(x, seen) for x in st) + f'</ol><!--tr-keep:inline--><p class="meta">{_meta(st)}</p><!--/tr-keep--></section>')
            for x in st:
                if x['kind'] == 'study': seen.setdefault(x['slug'], (p['id'], p['question']))
        out.append('</section>')
    out.append('<p class="none" id="rp-empty">No path matches. Try a shorter word, or <a href="/contact/">tell us what you would like to ask</a>.</p>')
    out.append(explore_card)  # shared with the research register; empty before the explorer launches
    out.append('<div class="gap"><h2>Not answered yet</h2><p>A path only lists what we have published. Where a question needs more '
               'evidence, we say so instead of stretching a study to fit. A path grows when a new study is published.</p>'
               '<p style="margin-bottom:0">Missing a question? <a href="/contact/">Tell us what you would like to ask.</a></p></div>')
    out.append(signup)  # the "Get the next finding" box (build.py home_signup style); empty without a newsletter
    out.append('<p class="muted small">Prefer a full list? See the <a href="/research/">research register</a>.</p></div>')
    out.append(SCRIPT.replace('__STEPS__', str(STEPS_SHOWN)).replace('__PATHS__', str(PATHS_SHOWN)))
    return '\n'.join(out)


# Progressive enhancement: without JavaScript every path shows in full. The script never removes content, it only hides.
SCRIPT = r'''<script>(function(){var R=document.querySelector('.rp');if(!R)return;
var q=R.querySelector('#rp-q'),F=R.querySelector('.finder'),chips=[].slice.call(R.querySelectorAll('.chips button')),
paths=[].slice.call(R.querySelectorAll('.path')),groups=[].slice.call(R.querySelectorAll('.pgroup')),g='',open={},S=__STEPS__,P=__PATHS__;
function clr(i){var w=document.createElement('span');w.className='sbox';i.parentNode.insertBefore(w,i);w.appendChild(i);var b=document.createElement('button');b.type='button';b.className='sclear';b.setAttribute('aria-label','Clear search');b.textContent='\u00d7';b.hidden=!i.value;w.appendChild(b);
 i.addEventListener('input',function(){b.hidden=!i.value});b.addEventListener('click',function(){i.value='';b.hidden=true;i.dispatchEvent(new Event('input',{bubbles:true}));i.focus()})}
clr(q);if(paths.length>8){F.hidden=false;R.querySelector('.qs').hidden=true}
paths.forEach(function(p){var li=[].slice.call(p.querySelectorAll('ol.steps2>li'));if(li.length<=S+1)return;
 li.slice(S).forEach(function(x){x.hidden=true});var b=document.createElement('button');b.type='button';b.className='more';
 b.textContent='Show '+(li.length-S)+' more '+(li.length-S==1?'study':'studies');
 b.addEventListener('click',function(){li.forEach(function(x){x.hidden=false});b.remove()});p.querySelector('ol').after(b)});
groups.forEach(function(s){var b=document.createElement('button');b.type='button';b.className='more more-p';b.hidden=true;
 b.addEventListener('click',function(){open[s.dataset.g]=1;run()});s.appendChild(b)});
function hit(p){var t=q.value.trim().toLowerCase();return(g===''||p.closest('.pgroup').dataset.g===g)&&(!t||p.dataset.t.indexOf(t)>-1)}
function run(){var t=q.value.trim().toLowerCase(),n=0;
 chips.forEach(function(c){var k=c.dataset.g,m=paths.filter(function(p){return(k===''||p.closest('.pgroup').dataset.g===k)&&(!t||p.dataset.t.indexOf(t)>-1)}).length;
  c.querySelector('b').textContent=m;c.setAttribute('aria-pressed',String(k===g))});
 groups.forEach(function(s){var ps=paths.filter(function(p){return p.closest('.pgroup')===s}),shown=0,lim=(t||g!==''||open[s.dataset.g])?1e9:P,m=0;
  ps.forEach(function(p){var ok=hit(p);if(ok)m++;p.hidden=!ok||shown>=lim;if(ok&&shown<lim)shown++});
  s.hidden=m===0;n+=m;var b=s.querySelector('.more-p');b.hidden=m<=shown;b.textContent='Show all '+m+' paths'});
 var sc=R.querySelector('.sclear');if(sc)sc.hidden=!q.value;R.querySelector('#rp-count').textContent=n+(n==1?' reading path':' reading paths');R.querySelector('#rp-empty').classList.toggle('none',n>0)}
function save(){var u=new URLSearchParams(location.search),t=q.value.trim(),c=chips.filter(function(x){return x.dataset.g===g})[0];
 if(c&&c.dataset.id)u.set('topic',c.dataset.id);else u.delete('topic');if(t)u.set('q',t);else u.delete('q');
 var s=u.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash)}
(function(){var u=new URLSearchParams(location.search),c=chips.filter(function(x){return x.dataset.id&&x.dataset.id===u.get('topic')})[0];
 if(c)g=c.dataset.g;if(u.get('q'))q.value=u.get('q')})();
q.addEventListener('input',function(){run();save()});q.addEventListener('search',function(){run();save()});q.addEventListener('change',run);chips.forEach(function(c){c.addEventListener('click',function(){g=c.dataset.g;run();save()})});
function reveal(){var h=decodeURIComponent(location.hash.slice(1)),p=h&&document.getElementById(h);
 if(p&&p.classList.contains('path')&&p.hidden){q.value='';g='';open[p.closest('.pgroup').dataset.g]=1;run();p.scrollIntoView()}}
run();reveal();addEventListener('hashchange',reveal)})();</script>'''


def ld(S, root, reg, booked_list):
    """An ItemList of the paths, for search engines."""
    base = S['base_url']
    return [{'@type': 'ItemList', '@id': base + '/reading-paths/#paths', 'name': 'Reading paths',
             'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': p['question'], 'url': f'{base}/reading-paths/#{p["id"]}'}
                                 for i, (p, _) in enumerate(visible(root, reg, booked_list), 1)]}]


def main(argv):
    if argv[1:2] == ['check']:
        errs = check()
        for x in errs: print('ERROR:', x)
        print(f'reading-paths.json: {len(load()["paths"])} paths, {len(errs)} errors')
        return 1 if errs else 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
