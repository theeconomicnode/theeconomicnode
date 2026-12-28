#!/usr/bin/env python3
"""
glossary.py: TEN operational definitions (founder decision, December 17, 2026; page /glossary/).

Plain-language entries for our measures and key words, each with how we count it, a formula where there is one, its
limits, the study that first used it and a citation. The data lives in glossary.json; build.py renders the page with
body() and runs check() in --check.

- An entry with "measure" explains a registry measure in measures.json. Its version, date and first study come from the
  registry, and the entry shows only once the study that introduced the measure is published (founder: the glossary
  lists only measures of published studies). A changed definition is a new, dated registry version, never an edit.
- Any other entry names the published study that first used the term ("first_used"); it shows once that study is live.
- Every registry measure of a published study should have an entry: missing() lists those without one (a warning in
  build.py --check, so a study's publication pull request remembers to add it).

Built to scale to hundreds of entries without a redesign: the server-rendered page lists every entry in full (readable
without JavaScript, and what translations work from); a small script adds search, topic filters with counts, an A to Z
bar that stays in view, and shows entries 40 at a time when there are many.

  python3 tools/glossary.py check
"""
import datetime as dt, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
BATCH = 40


def load(root=ROOT):
    return json.load(open(os.path.join(root, 'glossary.json'), encoding='utf-8'))


def registry(root=ROOT):
    return {m['id']: m for m in json.load(open(os.path.join(root, 'measures.json'), encoding='utf-8'))['measures']}


def long_date(d):
    d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
    return f'{d:%B} {d.day}, {d.year}'


def letter(term):
    c = term.strip()[:1].upper()
    return c if 'A' <= c <= 'Z' else '#'


def check(root=ROOT):
    errs, data, reg = [], load(root), registry(root)
    topics = {t['id'] for t in data.get('topics', [])}
    seen, measures = set(), set()
    for x in data.get('entries', []):
        i = x.get('id', '')
        if not SLUG.match(i): errs.append(f'glossary id {i!r} must be lowercase letters, digits and hyphens')
        if i in seen: errs.append(f'glossary id {i!r} is used twice')
        seen.add(i)
        for k in ('term', 'topic', 'plain', 'how'):
            if not (x.get(k) or '').strip(): errs.append(f'glossary {i}: {k} is missing')
        if x.get('topic') and x['topic'] not in topics: errs.append(f'glossary {i}: topic {x["topic"]!r} is not in topics')
        if bool(x.get('measure')) == bool(x.get('first_used')):
            errs.append(f'glossary {i}: give exactly one of "measure" (a measures.json id) or "first_used" (a study slug)')
        if x.get('measure'):
            if x['measure'] not in reg: errs.append(f'glossary {i}: measure {x["measure"]!r} is not in measures.json')
            if x['measure'] in measures: errs.append(f'glossary {i}: measure {x["measure"]!r} has two entries')
            measures.add(x['measure'])
            if x['measure'] in reg:
                cur = reg[x['measure']]['versions'][-1]['version']
                if x.get('registry_version') != cur:
                    errs.append(f'glossary {i}: written for registry version {x.get("registry_version")!r} of '
                                f'{x["measure"]}, but the registry is at version {cur}: check "how", "formula" and '
                                f'"limits" against the new definition, then set "registry_version": {cur}')
        if x.get('first_used') and not os.path.isfile(os.path.join(root, 'studies', x['first_used'], 'study.json')):
            errs.append(f'glossary {i}: first_used {x["first_used"]!r} is not a study in this repository')
    return errs


def missing(root, reg_studies):
    """Registry measures introduced by a published study that have no glossary entry."""
    pub = {s['slug'] for s in reg_studies if s.get('published')}
    have = {x.get('measure') for x in load(root).get('entries', [])}
    return sorted(m for m, r in registry(root).items() if r.get('introduced_by') in pub and m not in have)


def _auto(root, reg_studies):
    """Automatic entry for a registry measure of a published study that has no hand-written one (founder, Dec 24, 2026:
    a new study's measures reach the glossary the day it publishes, without holding the release). Made only from the
    registry: term = measure name, plain = the definition's first sentence, how = the full definition."""
    have = {x.get('measure') for x in load(root).get('entries', [])}
    out = []
    for mid in missing(root, reg_studies):
        m, v = registry(root)[mid], registry(root)[mid]['versions'][-1]
        d = (v.get('definition') or '').strip()
        if not d:
            continue
        first = re.split(r'(?<=[.!?])\s+', d)[0]
        out.append({'id': mid, 'term': re.sub(r'\s*\([A-Za-z]{1,3}\)\s*$', '', m.get('name') or mid), 'topic': 'reading', 'plain': first,
                    'how': d, 'formula': v.get('formula') or '', 'limits': m.get('limitations') or '', 'measure': mid,
                    'registry_version': v['version'], 'auto': True})
    return out


def entries(root, reg_studies):
    """Entries shown today, alphabetical, each with its source study (slug, title) and, for a measure, its registry
    version and date."""
    pub = {s['slug']: s for s in reg_studies if s.get('published')}
    reg, out = registry(root), []
    for x in load(root).get('entries', []) + _auto(root, reg_studies):
        x = dict(x)
        if x.get('measure'):
            m = reg.get(x['measure'])
            if not m or m.get('introduced_by') not in pub: continue
            cur = m['versions'][-1]
            x.update(study=m['introduced_by'], version=cur['version'], vdate=cur['date'])
        else:
            if x.get('first_used') not in pub: continue
            x['study'] = x['first_used']
        x['study_title'] = pub[x['study']].get('title', x['study'])
        x['year'] = str(x.get('vdate') or pub[x['study']].get('date') or '')[:4]
        out.append(x)
    return sorted(out, key=lambda x: (letter(x['term']) != '#', x['term'].lower()))


def citation(S, x):
    return f'{S["name"]}. ({x["year"]}). {x["term"]}. In TEN operational definitions. {S["base_url"]}/glossary/#{x["id"]}'


def body(S, root, reg_studies):
    e = html.escape
    data, shown = load(root), entries(root, reg_studies)
    topics = [t for t in data.get('topics', []) if any(x['topic'] == t['id'] for x in shown)]
    label = {t['id']: t['label'] for t in data.get('topics', [])}
    out = ['<div class="gl">', '<h1>Glossary</h1>',
           '<p class="lede">Plain meanings for the words in our Bitcoin studies, with the exact way we count each measure. '
           'You can link to any entry.</p>',
           # Kept in English only: its text is the list of basic words, so each new word would restart every translation.
           (lambda w: '<!--en-only--><p>New to Bitcoin? Start with the basic words: ' + ', '.join(w) + '.</p><!--/en-only-->' if w else '')(
               [f'<a href="#{e(x["id"])}">{e(x["term"].split(" (")[0].lower())}</a>' for x in shown if x.get('topic') == 'words']),
           '<p class="muted small">A measure\'s wording never changes in place: a changed definition becomes a new, dated '
           'version in our <a href="/methods/measures/">measures registry</a>.</p>',
           '<div class="tools"><input type="search" id="gl-q" placeholder="Search terms, such as turnover or fee" '
           'aria-label="Search the glossary" autocomplete="off"></div>',
           '<div class="chips" role="group" aria-label="Filter by topic" hidden><button type="button" aria-pressed="true" data-g="all">All <b></b></button>'
           + ''.join(f'<button type="button" aria-pressed="false" data-g="{e(t["id"])}">{e(t["label"])} <b></b></button>' for t in topics) + '</div>']
    letters = []
    for x in shown:
        if letter(x['term']) not in letters: letters.append(letter(x['term']))
    out.append('<nav class="az" aria-label="Jump to a letter">' + ''.join(
        f'<a href="#l-{c}" data-l="{c}">{c}</a>' if c in letters else f'<span aria-hidden="true">{c}</span>'
        for c in ['#'] + [chr(i) for i in range(65, 91)] if c != '#' or '#' in letters) + '</nav>')
    out.append(f'<p class="count muted" id="gl-count" aria-live="polite">{len(shown)} entries</p><div id="gl-list">')
    cur = None
    for x in shown:
        L = letter(x['term'])
        if L != cur:
            out.append(f'<p class="lt" id="l-{L}">{L}</p>'); cur = L
        tag = (f'Registry <a href="/methods/measures/#{e(x["measure"])}">version {e(x["version"])}</a>, {long_date(x["vdate"])}'
               if x.get('measure') else 'Defined in study text')
        words = ' '.join([x['term'], x['plain'], x['how']]).lower()
        cite = citation(S, x)
        dl = f'<dt>How we measure it</dt><dd>{e(x["how"])}</dd>'
        if x.get('formula'): dl += f'<dt>Formula</dt><dd><code class="f">{e(x["formula"])}</code></dd>'
        if x.get('limits'): dl += f'<dt>Limits</dt><dd>{e(x["limits"])}</dd>'
        dl += f'<dt>First used in</dt><dd><a href="/research/{e(x["study"])}/">{e(x["study_title"])}</a></dd>'
        out.append(f'<section class="term" id="{e(x["id"])}" data-g="{e(x["topic"])}" data-l="{L}" data-t="{e(words)}">'
                   f'<h2>{e(x["term"])}<a class="perm" href="#{e(x["id"])}" aria-label="Link to {e(x["term"])}">#</a></h2>'
                   f'<p class="tags">{e(label.get(x["topic"], ""))} · {tag}</p><p class="plain">{e(x["plain"])}</p><dl>{dl}</dl>'
                   f'<details class="cite"><summary>Cite this definition</summary><pre><code>{e(cite)}</code></pre>'
                   f'<button type="button" data-copy="{e(cite)}" hidden>Copy citation</button></details></section>')
    out.append('</div><button type="button" class="more" id="gl-more" hidden></button>')
    out.append('<p id="gl-empty" class="none">No entry matches. Try a shorter word, or <a href="/contact/">tell us what is missing</a>.</p>')
    out.append('<p class="muted small" style="margin-top:36px">The full registry of measures, with hashes and version history, is on our '
               '<a href="/methods/measures/">measures page</a>.</p></div>')
    out.append(SCRIPT.replace('__BATCH__', str(BATCH)))
    return '\n'.join(out)


# Progressive enhancement: without JavaScript every entry shows in full. The script only hides and reveals.
SCRIPT = r'''<script>(function(){var R=document.querySelector('.gl');if(!R)return;
var q=R.querySelector('#gl-q'),C=R.querySelector('.chips'),chips=[].slice.call(C.querySelectorAll('button')),terms=[].slice.call(R.querySelectorAll('.term')),
heads=[].slice.call(R.querySelectorAll('.lt')),az=[].slice.call(R.querySelectorAll('.az [data-l]')),more=R.querySelector('#gl-more'),g='all',lim=__BATCH__,B=__BATCH__;
C.hidden=false;function clr(i){var w=document.createElement('span');w.className='sbox';i.parentNode.insertBefore(w,i);w.appendChild(i);var b=document.createElement('button');b.type='button';b.className='sclear';b.setAttribute('aria-label','Clear search');b.textContent='\u00d7';b.hidden=!i.value;w.appendChild(b);
 i.addEventListener('input',function(){b.hidden=!i.value});b.addEventListener('click',function(){i.value='';b.hidden=true;i.dispatchEvent(new Event('input',{bubbles:true}));i.focus()})}
clr(q);
function ok(t){var s=q.value.trim().toLowerCase();return(g==='all'||t.dataset.g===g)&&(!s||t.dataset.t.indexOf(s)>-1)}
function run(){var s=q.value.trim().toLowerCase(),hits=terms.filter(ok),big=terms.length>B*1.5&&!s&&g==='all',has={};
 chips.forEach(function(c){var k=c.dataset.g;c.querySelector('b').textContent=terms.filter(function(t){return(k==='all'||t.dataset.g===k)&&(!s||t.dataset.t.indexOf(s)>-1)}).length;c.setAttribute('aria-pressed',String(k===g))});
 var n=0;terms.forEach(function(t){var v=hits.indexOf(t)>-1&&(!big||n<lim);if(hits.indexOf(t)>-1)n++;t.hidden=!v;if(v)has[t.dataset.l]=1});
 heads.forEach(function(h){h.hidden=!has[h.id.slice(2)]});
 az.forEach(function(a){var on=hits.some(function(t){return t.dataset.l===a.dataset.l});a.classList.toggle('off',!on);a.setAttribute('aria-disabled',String(!on))});
 more.hidden=!big||hits.length<=lim;more.textContent='Show '+Math.min(B,hits.length-lim)+' more of '+(hits.length-lim);
 var sc=R.querySelector('.sclear');if(sc)sc.hidden=!q.value;R.querySelector('#gl-count').textContent=hits.length+(hits.length==1?' entry':' entries');R.querySelector('#gl-empty').classList.toggle('none',hits.length>0)}
function save(){var u=new URLSearchParams(location.search),t=q.value.trim();if(g!=='all')u.set('topic',g);else u.delete('topic');
 if(t)u.set('q',t);else u.delete('q');var s=u.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash)}
(function(){var u=new URLSearchParams(location.search);if(chips.some(function(c){return c.dataset.g===u.get('topic')}))g=u.get('topic');if(u.get('q'))q.value=u.get('q')})();
q.addEventListener('input',function(){lim=B;run();save()});chips.forEach(function(c){c.addEventListener('click',function(){g=c.dataset.g;lim=B;run();save()})});
more.addEventListener('click',function(){lim+=B;run()});
az.forEach(function(a){a.addEventListener('click',function(ev){if(a.classList.contains('off')){ev.preventDefault();return}
 var i=terms.filter(ok).findIndex(function(t){return t.dataset.l===a.dataset.l});if(i>=lim){lim=i+B;run()}})});
function reveal(){var h=decodeURIComponent(location.hash.slice(1)),t=h&&document.getElementById(h);
 if(t&&t.classList.contains('term')&&t.hidden){q.value='';g='all';lim=terms.indexOf(t)+B;run();t.scrollIntoView()}}
R.querySelectorAll('[data-copy]').forEach(function(b){b.hidden=false;b.addEventListener('click',function(){var t=b.dataset.copy;
 try{navigator.clipboard.writeText(t).then(function(){b.textContent='Copied'},function(){b.textContent='Select the text above'})}catch(e){b.textContent='Select the text above'}})});
if('IntersectionObserver' in window)new IntersectionObserver(function(es){if(es[0].isIntersecting&&!more.hidden){lim+=B;run()}},{rootMargin:'400px'}).observe(more);
run();reveal();addEventListener('hashchange',reveal)})();</script>'''


def ld(S, root, reg_studies):
    base = S['base_url']
    return [{'@type': 'DefinedTermSet', '@id': base + '/glossary/#set', 'name': 'TEN operational definitions',
             'hasDefinedTerm': [{'@type': 'DefinedTerm', '@id': f'{base}/glossary/#{x["id"]}', 'name': x['term'],
                                 'description': x['plain'], 'url': f'{base}/glossary/#{x["id"]}',
                                 'inDefinedTermSet': base + '/glossary/#set'} for x in entries(root, reg_studies)]}]


def main(argv):
    if argv[1:2] == ['check']:
        errs = check()
        for x in errs: print('ERROR:', x)
        reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))['studies']
        for m in missing(ROOT, reg): print(f'WARNING: measure {m} of a published study has no glossary entry')
        print(f'glossary.json: {len(load()["entries"])} entries, {len(errs)} errors')
        return 1 if errs else 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
