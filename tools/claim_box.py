#!/usr/bin/env python3
"""claim_box.py: the "Check a claim about this study" box (design: three-study test, December 23, 2026).

Off by default. site.json `claim_box`:
  enabled  false  show the box on the studies listed in `studies`
  counts   false  also count taps as no-cookie events; stays false until the Privacy page says such taps are counted
  studies  []     slugs, each with content/claim-box/<slug>.json (claims written from the study's own findings)

The box runs in the reader's browser. It is not a form and has no name or action, so typed text is never sent, stored,
put in the address or counted. The answer comes from the claims file only, never from a model. With `counts` off the
page carries no counting code at all. Result classes: tested, partial, not tested here, and a fixed refusal.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'content', 'claim-box')
CLASSES = ('tested', 'partial', 'not')
LABELS = {'confirmatory': 'tested against a rule written down before the test was run',
          'descriptive': 'planned in advance, but only described: no pass-or-fail rule was set for it',
          'exploratory': 'found while looking, not tested against a rule set in advance',
          'interpretive': "our reading of what the results mean"}
SHARE = 0.67   # a typed sentence must also hit this share of a claim's word groups, or it gets the plain "not on our list" answer
MIN_HITS = 2   # a typed sentence needs at least two of a claim's word groups to be matched to it
REFUSE = (r"\b(?:will|won'?t|going to|gonna|should|shall|predict|forecast|invest|investing|advice|worth)\b|\$\s?\d[\d,.]*\s?(?:k|m|b|thousand|million|billion)\b|\$\s?\d{5,}|"
          r"\bprice (?:of|target|prediction)\b|\bprice\b[^.?]*\b(?:next|tomorrow|soon|tonight|later|20\d\d)\b|\bgo (?:up|down)\b|\b(?:buy|sell)\s+(?:bitcoin|btc|now|the dip)\b|"
          r"\b(?:satoshi|nakamoto|saylor|musk|binance|coinbase|tesla|microstrategy|blackrock|bitmain|foundry|antpool|f2pool)\b")
REFUSAL = ("We can't answer questions about prices, what will happen, or what someone should do, or claims about a named "
           "person or company. This study only reports what happened on Bitcoin's record.")
FOOTER = ('This is a guide to one study\'s evidence, not a fact-check, advice, an audit or a guarantee. It does not say whether a claim is true in the world. '
          'Want a person to check your own claim in writing? See <a href="/work-with-us/" data-ev="want-written-check">Work With Us</a>.')


def settings(S):
    c = (S or {}).get('claim_box') or {}
    return bool(c.get('enabled')), bool(c.get('enabled') and c.get('counts')), [str(x) for x in (c.get('studies') or [])]


def load(slug):
    f = os.path.join(DATA, slug + '.json')
    return json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else None


def validate(d):
    """Problems in a claims file (build.py --check)."""
    out = []; ids = set()
    for c in d.get('claims') or []:
        k = c.get('id')
        if k in ids: out.append(f'claim {k}: duplicate id')
        ids.add(k)
        if c.get('cls') not in CLASSES: out.append(f'claim {k}: class must be one of {CLASSES}')
        if not str(c.get('text', '')).strip(): out.append(f'claim {k}: no text')
        for g in c.get('keys') or []:
            if not g or any((not isinstance(w, str)) or not w.strip() or w != w.lower() or w.startswith(' ') or not norm(w) for w in g):
                out.append(f'claim {k}: each word group needs lowercase words and no leading space')
        if len(c.get('keys') or []) < MIN_HITS: out.append(f'claim {k}: needs at least {MIN_HITS} word groups')
        if c.get('cls') == 'tested' and not (c.get('found') and c.get('limit') and c.get('label') in LABELS):
            out.append(f'claim {k}: tested needs found, limit and a known label')
        if c.get('cls') == 'partial' and not (c.get('gap') and c.get('scope') and c.get('limit')):
            out.append(f'claim {k}: partial needs scope, gap and limit')
    if not 3 <= len(d.get('claims') or []) <= 6: out.append('3 to 6 claims per study')
    for k in ('topic', 'tested', 'slug', 'version'):
        if not d.get(k): out.append(f'missing {k}')
    return out


def norm(text):
    """One normal form for typed text and for keys: a dollar sign reads as the word dollar, every other character outside
    a-z, 0-9 and % becomes a space (so "0.01" is "0 01" and "low-fee" is "low fee" on both sides)."""
    r = re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9% ]+', ' ', text.lower().replace('$', ' dollar '))).strip()
    return r + ' ' if r and text.endswith(' ') else r   # a key's trailing space ("age ") means a whole word: keep it


def match(text, claims):
    """Deterministic word overlap: the claim with the most word groups hit (at least MIN_HITS), else None. Python twin
    of the page script, used by the tests."""
    t = ' ' + norm(text) + ' '
    best, hits = None, 0   # more groups hit wins; on a tie, the larger share of the claim's own groups
    for c in claims:
        n = sum(1 for g in c['keys'] if any(w and (' ' + w) in t for w in map(norm, g)))
        v = sum(1 for g in c['keys'] for w in map(norm, g) if w and (' ' + w) in t)   # last tie-break: more distinct key words hit
        sc = n + n / len(c['keys']) / 10 + v / 10000
        if n >= MIN_HITS and n / len(c['keys']) >= SHARE and sc > hits: best, hits = c, sc
    return best


def refused(text):
    return bool(re.search(REFUSE, text.lower()))


JS = r"""(function(){var R=document.getElementById('claim-box');if(!R)return;var D=JSON.parse(R.querySelector('script[type="application/json"]').textContent);
var CNT=R.getAttribute('data-counts')==='1';var S=D.slug,opened=false,rated=false;
function gc(p){if(!CNT)return;try{window.goatcounter&&window.goatcounter.count&&window.goatcounter.count({path:'claim-box/'+S+'/'+p,title:'claim-box/'+S+'/'+p,event:true})}catch(e){}}
function open1(){if(!opened){opened=true;gc('open')}}
var out=R.querySelector('.cb-out'),rate=R.querySelector('.cb-rate'),inp=R.querySelector('input');
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function show(cls,paras,link,n){out.textContent='';paras.forEach(function(p){out.appendChild(el('p',null,p))});
if(link){var a=el('a',null,'Where this is in the study');a.href=link;var p=el('p');p.appendChild(a);out.appendChild(p)}
gc('result-'+cls);if(rate){rate.hidden=false;rate.querySelector('.cb-thanks').hidden=true;rated=false;
rate.querySelectorAll('button').forEach(function(b){b.disabled=false})}out.setAttribute('tabindex','-1');out.focus()}
function lab(c){return 'Kind of evidence: '+D.labels[c.label]+'.'}
function answer(c,typed){var head=typed?(c.cls==='not'?'The closest claim we have on file: \u201c'+c.text+'\u201d.':'The closest thing this study looked at: \u201c'+c.text+'\u201d.'):'\u201c'+c.text+'\u201d';var P=[];
if(c.cls==='tested'){P.push(head+(typed?'':' This study looked at that.'));if(c.plain)P.push(c.plain);P.push(c.found);P.push(lab(c)+' Main limit: '+c.limit);if(D.null_note)P.push(D.null_note)}
else if(c.cls==='partial'){P.push(head+' This study covers part of that. It looked at '+c.scope+'. It did not look at '+c.gap+', so it says nothing about that part.');P.push(lab(c)+' Main limit: '+c.limit);if(D.null_note)P.push(D.null_note)}
else{P.push(head+' This study did not test that, so it cannot say. What it did test: '+D.tested+'.')}
return P}
R.querySelectorAll('[data-pick]').forEach(function(b){b.addEventListener('click',function(){open1();var c=D.claims[+b.getAttribute('data-pick')];gc('pick/'+c.id);
show(c.cls==='not'?'not-tested':c.cls,answer(c,false),c.cls==='not'?null:D.link)})});
function nm(x){var r=x.toLowerCase().split('$').join(' dollar ').replace(/[^a-z0-9% ]+/g,' ').replace(/\s+/g,' ').trim();return r&&/ $/.test(x)?r+' ':r}
var RF=new RegExp(D.refuse,'i');
function ask(){open1();var t=inp.value.replace(/\s+/g,' ').trim();if(!t)return;gc('typed');
if(RF.test(t)){show('refused',[D.refusal]);return}
var s=' '+nm(t)+' ',best=null,hits=0;
D.claims.forEach(function(c){var n=0,v=0;c.keys.forEach(function(g){var k=0;g.forEach(function(w){w=nm(w);if(w&&s.indexOf(' '+w)>=0)k++;v+=w&&s.indexOf(' '+w)>=0?1:0});if(k)n++});var sc=n+n/c.keys.length/10+v/10000;if(n>=D.min&&n/c.keys.length>=D.share&&sc>hits){best=c;hits=sc}});
if(best&&best.cls!=='not'){show(best.cls,answer(best,true),D.link)}
else show('not-tested',['That is not one of the claims we have on file for this study, so we cannot say what it found about it. What it did test: '+D.tested+'.'])}
R.querySelector('.cb-ask').addEventListener('click',ask);inp.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();ask()}});
inp.addEventListener('focus',open1);
(rate?rate.querySelectorAll('button'):[]).forEach(function(b){b.addEventListener('click',function(){if(rated)return;rated=true;gc('helpful-'+b.getAttribute('data-rate'));
rate.querySelectorAll('button').forEach(function(x){x.disabled=true});rate.querySelector('.cb-thanks').hidden=false})});
R.querySelectorAll('[data-ev]').forEach(function(a){a.addEventListener('click',function(){gc(a.getAttribute('data-ev'))})});
})();"""

CSS = ('<style>#claim-box .cb-picks{list-style:none;margin:0 0 12px;padding:0}#claim-box .cb-picks li{margin:0 0 6px}'
       '#claim-box button{font:500 15px/1.2 var(--sans);padding:10px 14px;border:1px solid var(--line);border-radius:6px;background:var(--soft);color:var(--ink);cursor:pointer;text-align:left}'
       '#claim-box button:disabled{cursor:default;opacity:.7}#claim-box .cb-row{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 6px}'
       '#claim-box input{flex:1 1 260px;min-width:0;font:16px/1.3 var(--sans);padding:10px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink)}'
       '#claim-box .cb-out{margin:12px 0;padding:0 0 0 12px;border-left:3px solid var(--acc)}#claim-box .cb-out:empty{display:none}'
       '#claim-box .cb-note{font-size:.9em}</style>')


def block(S, slug):
    """The box for one study, or '' (flag off, study not listed, or no claims file). English only."""
    on, counts, studies = settings(S)
    if not on or slug not in studies: return ''
    d = load(slug)
    if not d: return ''
    e = html.escape
    claims = [{k: c[k] for k in ('id', 'cls', 'text', 'plain', 'found', 'scope', 'gap', 'label', 'limit', 'keys') if k in c} for c in d['claims']]
    payload = {'slug': slug, 'topic': d['topic'], 'tested': d['tested'], 'null_note': d.get('null_note', ''), 'claims': claims,
               'labels': LABELS, 'min': MIN_HITS, 'share': SHARE, 'refuse': REFUSE, 'refusal': REFUSAL, 'link': '#limits'}
    data = json.dumps(payload, ensure_ascii=False).replace('</', '<\\/')
    picks = ''.join(f'<li><button type="button" data-pick="{i}">{e(c["text"])}</button></li>' for i, c in enumerate(d['claims']))
    return ('<!--en-only--><h3 id="claim-box-h">Check a claim about this study</h3>'
            f'<div id="claim-box" class="glance" data-audio="skip" data-counts="{1 if counts else 0}">'
            f'<p>You may have heard something about {e(d["topic"])}. Pick a sentence below or type your own. We will tell you what this study '
            'found about it, and what it did not look at. We do not guess. The box only covers the claims listed for this study. It is not a way to check any claim about Bitcoin.</p>'
            f'<ul class="cb-picks">{picks}</ul>'
            '<div class="cb-row"><input type="text" aria-label="Type a claim to check" maxlength="200" autocomplete="off" autocapitalize="off" spellcheck="false">'
            '<button type="button" class="cb-ask">Check it</button></div>'
            '<p class="cb-note">Typed text stays in your browser. We never see it.</p>'
            '<div class="cb-out" role="status" aria-live="polite"></div>'
            + ('<p class="cb-rate" hidden>Did this help? <button type="button" data-rate="yes">Yes</button> <button type="button" data-rate="no">No</button> '
               '<span class="cb-thanks" hidden>Thanks. We count the tap, nothing about you.</span></p>' if counts else '') +
            f'<p class="cb-note">{FOOTER}</p>'
            f'<script type="application/json">{data}</script></div>{CSS}<script>{JS}</script><!--/en-only-->')


def add(doc, S, slug):
    """Puts the box in the open article, before "What comes next" (else after "Check this claim" in the materials layer). Once."""
    if 'id="claim-box"' in doc: return doc
    b = block(S, slug)
    if not b: return doc
    # In the open article, just before "What comes next", so a reader sees it without opening a fold-out.
    m = re.search(r'<h2 id="s-what-comes-next">', doc)
    if m: return doc[:m.start()] + b + doc[m.start():]
    m = re.search(r'<h3 id="check-claim">.*?</dl></div>', doc, re.S)
    return doc if not m else doc[:m.end()] + b + doc[m.end():]
