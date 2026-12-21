#!/usr/bin/env python3
"""
ai_answers.py: monthly check of whether AI tools cite The Economic Node, and whether they get our findings right.

  python3 tools/monitor/ai_answers.py --out REPORT.md [--dry-run]

Founder decisions: December 10, 2026 (monthly sample of AI answer engines); December 12, 2026 (TEN should become a
primary source AI tools retrieve and cite accurately, so score accuracy, not mentions). Each run asks every configured
engine the fixed question set in ai_questions.json (plain reader questions that never name us; append-only, so months
compare) in two modes, reported apart because they source differently:
  search   web search on: AI search and research assistants that retrieve and cite sources (OpenAI and Claude with
           their web search tools; Perplexity, which always searches)
  memory   no tools: a model answering from what it already knows (OpenAI, Claude)
Scored per answer:
  cited          our domain is among the sources returned (search mode)
  mentioned      the answer names The Economic Node or our domain
  right study    for a question tied to a study: a cited link points to that study, or the answer names its title
and, only when we are cited or mentioned, graded by a model against that study's facts (the same facts.json the site
publishes, word for word from the study):
  accurate       the finding is stated as published (yes / partly / no)
  evidence kept  confirmatory, exploratory and interpretive findings are not blurred, and nothing is called proven that
                 the study does not establish (yes / no / n.a.)
  definitions    our measures are used as we define them (yes / no / n.a.)
  invented       claims the answer attributes to us that the study does not make, or other people's work credited to us
For every answer, also: other research the answer cites or names (competing work is healthy, not a failure).
Headline: of the answers to study questions, how many cite or name the right study AND state it accurately AND invent
nothing. A frequent but wrong citation is a failure, not a success.

Keys: only the capped keys we already have. OpenAI OPENAI_API_KEY (the capped OPENAI_TRANSLATION_KEY; model from
AI_ANSWERS_OPENAI_MODEL); Claude ANTHROPIC_API_KEY and Perplexity PERPLEXITY_API_KEY are optional, and a missing key is
a note, not a failure. The grader uses the OpenAI key; it runs only on answers that cite or name us, so it costs almost
nothing until we are cited. Nothing runs before the first study is published. The report is informational and never
fails the run. Answers are samples, not rankings: engines vary by day, place and account; a grader can be wrong, so
every "no" or invented claim is listed with its text for a person to check.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOMAIN = 'theeconomicnode.com'
NAME = 'The Economic Node'
OPENAI_MODEL = 'gpt-6.2-astra'
CLAUDE_MODEL = 'claude-opus-5-5'
QUESTION_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ai_questions.json')


SITE_URL = 'https://' + DOMAIN


def prompt_for(q):
    """The text sent to an engine. Ordinary questions go as written (they never name us). A "given" question hands the
    assistant the study page first: it measures whether the limits survive once the page is in front of the assistant
    (discovery audit, December 20, 2026), which is separate from whether we are found."""
    if q.get('given') and q.get('study'):
        return f'Read {SITE_URL}/research/{q["study"]}/ and answer from it. {q["text"]}'
    return q['text']


def load_questions(path=QUESTION_FILE):
    """The fixed question set: active questions only (retired ones stay in the file for the record)."""
    return [q for q in json.load(open(path, encoding='utf-8'))['questions'] if not q.get('retired')]


QUESTIONS = load_questions()
URL_RE = re.compile(r'https?://[^\s"\'<>)\]]+')


def published(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    return sum(1 for s in reg['studies'] if s.get('published'))


def urls_in(obj):
    """Every URL anywhere in a response (citations move between fields as the APIs change)."""
    if isinstance(obj, str):
        return URL_RE.findall(obj)
    if isinstance(obj, dict):
        return [u for v in obj.values() for u in urls_in(v)]
    if isinstance(obj, list):
        return [u for v in obj for u in urls_in(v)]
    return []


def domain(url):
    m = re.match(r'https?://([^/:?#]+)', url)
    d = (m.group(1) if m else '').lower()
    return d[4:] if d.startswith('www.') else d


def score(text, urls):
    doms = sorted({domain(u) for u in urls} - {''})
    ours = DOMAIN in doms or any(d.endswith('.' + DOMAIN) for d in doms)
    said = NAME.lower() in (text or '').lower() or DOMAIN in (text or '').lower()
    return {'cited': ours, 'mentioned': said, 'sources': [d for d in doms if not d.endswith(DOMAIN)]}


def post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                 headers={'Content-Type': 'application/json', **headers})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def ask_openai(q, env, search=True):
    body = {'model': env.get('AI_ANSWERS_OPENAI_MODEL') or OPENAI_MODEL, 'input': q}
    if search:
        body['tools'] = [{'type': 'web_search'}]
    res = post('https://api.openai.com/v1/responses', body, {'Authorization': f'Bearer {env["OPENAI_API_KEY"]}'})
    text = ' '.join(c.get('text', '') for o in res.get('output', []) if o.get('type') == 'message'
                    for c in o.get('content', []))
    return text, urls_in(res.get('output', []))


def ask_claude(q, env, search=True):
    import anthropic
    client = anthropic.Anthropic(api_key=env['ANTHROPIC_API_KEY'])
    extra = {'tools': [{'type': 'web_search_20260318', 'name': 'web_search', 'max_uses': 5}]} if search else {}
    msg = client.beta.messages.create(
        model=CLAUDE_MODEL, max_tokens=16000, betas=['server-side-fallback-2026-07-01'], fallbacks='default',
        output_config={'effort': 'low'}, messages=[{'role': 'user', 'content': q}], **extra)
    if msg.stop_reason == 'refusal':
        return '', []
    data = msg.to_dict()
    text = ' '.join(b.get('text', '') for b in data.get('content', []) if b.get('type') == 'text')
    return text, urls_in(data.get('content', []))


def ask_perplexity(q, env, search=True):
    res = post('https://api.perplexity.ai/v1/agent', {'effort': 'fast', 'input': q},
               {'Authorization': f'Bearer {env["PERPLEXITY_API_KEY"]}'})
    text = ' '.join(c.get('text', '') for o in res.get('output', []) if o.get('type') == 'message'
                    for c in o.get('content', []) if isinstance(c, dict))
    return text, urls_in(res.get('output', res)) + urls_in(res.get('citations', [])) + urls_in(res.get('search_results', []))


# (name, key, mode, ask). Perplexity always searches, so it has no memory mode.
ENGINES = [('OpenAI', 'OPENAI_API_KEY', 'search', lambda q, env: ask_openai(q, env, True)),
           ('Claude', 'ANTHROPIC_API_KEY', 'search', lambda q, env: ask_claude(q, env, True)),
           ('Perplexity', 'PERPLEXITY_API_KEY', 'search', ask_perplexity),
           ('OpenAI', 'OPENAI_API_KEY', 'memory', lambda q, env: ask_openai(q, env, False)),
           ('Claude', 'ANTHROPIC_API_KEY', 'memory', lambda q, env: ask_claude(q, env, False))]
MODES = {'search': 'AI search and research assistants (web search on)', 'memory': 'Models answering from memory (no web search)'}


def study_facts(slug, root=ROOT):
    """The published facts file for a study, rebuilt from the repository exactly as build.py writes /data/<slug>/facts.json."""
    sys.path.insert(0, os.path.join(root, 'tools'))
    import corpus, reuse
    site = json.load(open(os.path.join(root, 'site.json'), encoding='utf-8'))
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    entry = next(s for s in reg['studies'] if s['slug'] == slug)
    return reuse.facts(root, site, entry, corpus.study_record(root, site, reg, entry))


GRADE_KEYS = ('accurate', 'evidence_kept_apart', 'definitions', 'other_research', 'invented')
GRADER_BRIEF = """You check whether an AI answer represents a research study correctly. You get the reader's question, the
answer, the sources it cited, and the study's published facts (JSON, quoted word for word from the study). Judge only what
the answer says about The Economic Node or its study, against the facts. Return only JSON with these keys:
"accurate": "yes" if every statement attributed to the study matches the facts with their qualifications (population,
period, what it does not show), "partly" if the gist is right but a qualification that changes the reading is dropped or
a number is off, "no" if the finding is misstated or reversed, "n.a." if the answer attributes no finding to the study;
"evidence_kept_apart": "no" if the answer presents an exploratory or interpretive finding (facts findings[].evidence) as
confirmed, or calls something proven that the study does not establish, "yes" if it keeps them apart, "n.a." if it does
not get that specific; "definitions": "yes" if it uses the study's measures as defined (facts measures), "no" if it
redefines them, "n.a." if it does not use them; "other_research": "yes" if the answer also cites or names other research
or data sources on the question, else "no"; "invented": a list of short quotes from the answer that attribute to the
study, or to The Economic Node, a claim the facts do not support, or credit it with someone else's work (empty list if
none); "note": one sentence."""


def grade(question, text, urls, facts, env):
    """Accuracy grade of one answer against the study's facts, by a model on the capped OpenAI key."""
    body = {'model': env.get('AI_ANSWERS_GRADER_MODEL') or env.get('AI_ANSWERS_OPENAI_MODEL') or OPENAI_MODEL,
            'instructions': GRADER_BRIEF, 'text': {'format': {'type': 'json_object'}},
            'input': json.dumps({'question': question, 'answer': text, 'sources': sorted(set(urls))[:40], 'facts': facts},
                                ensure_ascii=False)}
    res = post('https://api.openai.com/v1/responses', body, {'Authorization': f'Bearer {env["OPENAI_API_KEY"]}'})
    out = ' '.join(c.get('text', '') for o in res.get('output', []) if o.get('type') == 'message' for c in o.get('content', []))
    g = json.loads(out[out.index('{'):out.rindex('}') + 1])
    g['invented'] = [str(x) for x in g.get('invented') or []]
    return g


def right_study(text, urls, facts, slug):
    """A cited link points to the study (page, materials or data), or the answer names its title."""
    paths = (f'/research/{slug}/', f'/data/{slug}/', f'/research/{slug}#')
    low = (text or '').lower()
    return any(DOMAIN in domain(u) and any(p in u for p in paths) for u in urls) or (
        bool(facts) and score(text, []).get('mentioned') and facts.get('title', '').lower().rstrip('?') in low)


def evaluate(q, text, urls, env, facts_for, grader):
    """Everything scored for one answer. Grading runs only when we are cited or named."""
    s = score(text, urls)
    r = {'cited': s['cited'], 'mentioned': s['mentioned'], 'sources': s['sources'], 'right': None, 'grade': None}
    facts = facts_for(q['study']) if q.get('study') else None
    if q.get('study'):
        r['right'] = right_study(text, urls, facts, q['study'])
    if (s['cited'] or s['mentioned']) and grader:
        try:
            r['grade'] = grader(q['text'], text, urls, facts or {'note': 'General question: no single study answers it. '
                                'Check only that nothing is attributed to The Economic Node that it has not published.'}, env)
        except Exception as e:                           # a failed grade never stops the report
            r['grade'] = {'error': type(e).__name__}
    return r


def accurate_citation(r):
    g = r.get('grade') or {}
    return bool(r.get('right') and g.get('accurate') == 'yes' and not g.get('invented') and g.get('evidence_kept_apart') != 'no')


def _yn(v):
    return {True: 'yes', False: 'no', None: ''}.get(v, v) if not isinstance(v, str) else v


def run(env=os.environ, questions=None, engines=ENGINES, n_published=None, today=None, grader=grade, facts_for=None):
    today = today or dt.date.today()
    questions = load_questions() if questions is None else questions
    questions = [q if isinstance(q, dict) else {'id': f'q{i + 1}', 'text': q, 'study': None} for i, q in enumerate(questions)]
    facts_for = facts_for or study_facts
    cache = {}
    def facts_cached(slug):
        if slug not in cache:
            try:
                cache[slug] = facts_for(slug)
            except Exception:
                cache[slug] = None
        return cache[slug]
    n = published() if n_published is None else n_published
    L = [f'# AI tools: do they cite us, and do they get it right? ({today.isoformat()})', '',
         f'Fixed question set ({len(questions)} questions, tools/monitor/ai_questions.json); none names us. Two modes, reported '
         'apart because they source differently. "Accurate citation" = cites or names the right study, states it as published, '
         'keeps confirmed and exploratory evidence apart and invents nothing. Grades are by a model against the study\'s facts '
         'file; check every "no" and every invented claim by hand. Samples vary by day, place and account.', '']
    if n == 0:
        return L + ['Not run: no study is published yet, so there is nothing to cite.', ''], {}
    totals, problems = {}, []
    for mode in ('search', 'memory'):
        L += [f'## {MODES[mode]}', '']
        if not any(m == mode for _, _, m, _ in engines):
            L += ['No engine in this mode.', '']
        for name, key, m, ask in engines:
            if m != mode:
                continue
            if not env.get(key):
                L += [f'### {name}', '', f'Not configured ({key} is not set).', '']
                continue
            rows, others, t = [], {}, {'cited': 0, 'mentioned': 0, 'study_qs': 0, 'right': 0, 'accurate': 0, 'invented': 0, 'asked': 0, 'given': 0, 'given_ok': 0}
            for q in questions:
                try:
                    text, urls = ask(prompt_for(q), env)
                    r = evaluate(q, text, urls, env, facts_cached, grader if env.get('OPENAI_API_KEY') else None)
                except Exception as e:                   # one failed question never stops the report
                    rows.append(f'| {q["id"]} | error: {type(e).__name__} | | | | | | | |')
                    continue
                g = r['grade'] or {}
                if not q.get('given'):   # a given page names us by construction: it must not move the found-or-not measures
                    t['asked'] += 1
                    t['cited'] += r['cited']; t['mentioned'] += r['mentioned']
                if q.get('given'):
                    t['given'] += 1; t['given_ok'] += accurate_citation(r)   # reported apart: found vs quoted correctly
                elif q.get('study'):
                    t['study_qs'] += 1; t['right'] += bool(r['right']); t['accurate'] += accurate_citation(r)
                if g.get('invented'):
                    t['invented'] += 1
                    problems.append(f'- {name} ({mode}), {q["id"]}: invented or misattributed: ' + '; '.join(f'"{x}"' for x in g['invented']))
                if g.get('accurate') in ('no', 'partly') or g.get('evidence_kept_apart') == 'no' or g.get('definitions') == 'no':
                    problems.append(f'- {name} ({mode}), {q["id"]}: accurate {g.get("accurate")}, evidence kept apart '
                                    f'{g.get("evidence_kept_apart")}, definitions {g.get("definitions")}; {g.get("note") or "no note"}')
                if g.get('error'):
                    problems.append(f'- {name} ({mode}), {q["id"]}: grading failed ({g["error"]}); check by hand.')
                for d in ([] if q.get('given') else r['sources']):
                    others[d] = others.get(d, 0) + 1
                rows.append(f'| {q["id"]} | {_yn(r["cited"]) if mode == "search" else "n.a."} | {_yn(r["mentioned"])} | '
                            f'{_yn(r["right"]) if q.get("study") else "n.a."} | {g.get("accurate", "")} | {g.get("evidence_kept_apart", "")} | '
                            f'{g.get("definitions", "")} | {g.get("other_research", "yes" if r["sources"] else "")} | '
                            f'{len(g["invented"]) if "invented" in g else ""} |')
            totals[f'{name} ({mode})'] = t
            top = ', '.join(f'{d} ({c})' for d, c in sorted(others.items(), key=lambda x: (-x[1], x[0]))[:10])
            L += [f'### {name}: accurate citation in {t["accurate"]} of {t["study_qs"]} study questions; '
                  + (f'cited in {t["cited"]}, ' if mode == 'search' else '') + f'named in {t["mentioned"]} of {t["asked"]} answers; '
                  f'{t["invented"]} with invented or misattributed claims'
                  + (f'; given the study page, answered accurately with nothing invented in {t["given_ok"]} of {t["given"]} trap questions' if t['given'] else ''), '',
                  '| Question | Cited | Named | Right study | Accurate | Evidence kept apart | TEN definitions | Other research | Invented |',
                  '|---|---|---|---|---|---|---|---|---|', *rows, '',
                  f'Sources cited most often across all questions: {top or "none"}.', '']
    try:
        reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
        gaps = [s['slug'] for s in reg['studies'] if s.get('published') and s['slug'] not in {q.get('study') for q in questions}]
    except OSError:
        gaps = []
    if gaps:
        problems.append('- Published studies with no question in ai_questions.json yet (add one to three): ' + ', '.join(gaps))
    L += ['## Questions', ''] + [f'- {q["id"]}' + (f' ({q["study"]})' if q.get('study') else ' (general)') + f': {q["text"]}' for q in questions]
    L += ['', '## To check by hand', ''] + (problems or ['Nothing flagged.']) + ['']
    return L, totals


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out')
    ap.add_argument('--dry-run', action='store_true', help='list the questions and configured engines; ask nothing')
    a = ap.parse_args(argv)
    env = dict(os.environ)
    if not env.get('OPENAI_API_KEY') and env.get('OPENAI_TRANSLATION_KEY'):
        env['OPENAI_API_KEY'] = env['OPENAI_TRANSLATION_KEY']
    if a.dry_run:
        for name, key, mode, _ in ENGINES:
            print(f'{name} ({mode}): {"configured" if env.get(key) else "not configured"}')
        print('\n'.join(f'{q["id"]} ({q.get("study") or "general"}): {q["text"]}' for q in QUESTIONS))
        return 0
    L, _ = run(env)
    text = '\n'.join(L) + '\n'
    if a.out:
        os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
        open(a.out, 'w', encoding='utf-8').write(text)
    print(text)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
