#!/usr/bin/env python3
"""
ai_answers.py: monthly sample of whether AI answer engines cite or mention The Economic Node.

  python3 tools/monitor/ai_answers.py --out REPORT.md [--dry-run]

Founder decision, December 10, 2026: AI-search discoverability is part of the ongoing technical strategy, and the
monthly monitor checks whether answer engines cite the work. Each run asks every configured engine the same standard
questions (QUESTIONS: plain questions a curious reader might ask, never naming us) with web search on, and records:
  cited      our domain is among the sources the engine returned
  mentioned  the answer text names The Economic Node or our domain
  sources    the other domains it cited, so we can see who answers these questions today

Engines run only when their key is set; a missing key is a note, not a failure:
  OpenAI      OPENAI_API_KEY (the capped OPENAI_TRANSLATION_KEY), Responses API with the web_search tool; model from
              AI_ANSWERS_OPENAI_MODEL (default below)
  Claude      ANTHROPIC_API_KEY, Messages API with the server-side web search tool (needs `pip install anthropic`)
  Perplexity  PERPLEXITY_API_KEY, Agent API
Nothing runs before the first study is published (there is nothing to cite yet). The report is informational: it never
fails the run. Answers are samples, not rankings: engines vary by day, place and account.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOMAIN = 'theeconomicnode.com'
NAME = 'The Economic Node'
OPENAI_MODEL = 'gpt-6.2-astra'
CLAUDE_MODEL = 'claude-opus-5-5'
QUESTIONS = [
    'Is bitcoin actually used as money, or mostly held as an investment?',
    'What does on-chain data show about how people use bitcoin for payments?',
    'Do bitcoin users think in dollars or in bitcoin when they send transactions?',
    'Has the way people use bitcoin changed over the last ten years? What is the evidence?',
    'What can the Bitcoin blockchain tell us about economic behaviour, and what can it not tell us?',
    'Is there independent, reproducible research on Bitcoin as an economic system?',
    'How do bitcoin transaction fees affect how people use the network?',
    'Where can I find open datasets about Bitcoin economic activity?',
]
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


def ask_openai(q, env):
    res = post('https://api.openai.com/v1/responses',
               {'model': env.get('AI_ANSWERS_OPENAI_MODEL') or OPENAI_MODEL, 'tools': [{'type': 'web_search'}], 'input': q},
               {'Authorization': f'Bearer {env["OPENAI_API_KEY"]}'})
    text = ' '.join(c.get('text', '') for o in res.get('output', []) if o.get('type') == 'message'
                    for c in o.get('content', []))
    return text, urls_in(res.get('output', []))


def ask_claude(q, env):
    import anthropic
    client = anthropic.Anthropic(api_key=env['ANTHROPIC_API_KEY'])
    msg = client.beta.messages.create(
        model=CLAUDE_MODEL, max_tokens=16000, betas=['server-side-fallback-2026-07-01'], fallbacks='default',
        output_config={'effort': 'low'},
        tools=[{'type': 'web_search_20260318', 'name': 'web_search', 'max_uses': 5}],
        messages=[{'role': 'user', 'content': q}])
    if msg.stop_reason == 'refusal':
        return '', []
    data = msg.to_dict()
    text = ' '.join(b.get('text', '') for b in data.get('content', []) if b.get('type') == 'text')
    return text, urls_in(data.get('content', []))


def ask_perplexity(q, env):
    res = post('https://api.perplexity.ai/v1/agent', {'effort': 'fast', 'input': q},
               {'Authorization': f'Bearer {env["PERPLEXITY_API_KEY"]}'})
    text = ' '.join(c.get('text', '') for o in res.get('output', []) if o.get('type') == 'message'
                    for c in o.get('content', []) if isinstance(c, dict))
    return text, urls_in(res.get('output', res)) + urls_in(res.get('citations', [])) + urls_in(res.get('search_results', []))


ENGINES = [('OpenAI', 'OPENAI_API_KEY', ask_openai), ('Claude', 'ANTHROPIC_API_KEY', ask_claude),
           ('Perplexity', 'PERPLEXITY_API_KEY', ask_perplexity)]


def run(env=os.environ, questions=QUESTIONS, engines=ENGINES, n_published=None, today=None):
    today = today or dt.date.today()
    n = published() if n_published is None else n_published
    L = [f'# AI answer engines: do they cite us? ({today.isoformat()})', '',
         'Sample of standard reader questions (they never name us), asked with web search on. "Cited" means our domain '
         'is among the sources returned; "mentioned" means the answer names us. Samples vary by day, place and account.', '']
    if n == 0:
        return L + ['Not run: no study is published yet, so there is nothing to cite.', ''], {}
    totals = {}
    for name, key, ask in engines:
        if not env.get(key):
            L += [f'## {name}', '', f'Not configured ({key} is not set).', '']
            continue
        rows, cited, mentioned, others = [], 0, 0, {}
        for q in questions:
            try:
                text, urls = ask(q, env)
                s = score(text, urls)
            except Exception as e:                       # one failed question never stops the report
                rows.append(f'| {q} | error: {type(e).__name__} | | |')
                continue
            cited += s['cited']
            mentioned += s['mentioned']
            for d in s['sources']:
                others[d] = others.get(d, 0) + 1
            rows.append(f'| {q} | {"yes" if s["cited"] else "no"} | {"yes" if s["mentioned"] else "no"} | '
                        f'{", ".join(s["sources"][:5])} |')
        totals[name] = (cited, mentioned, len(questions))
        top = ', '.join(f'{d} ({c})' for d, c in sorted(others.items(), key=lambda x: (-x[1], x[0]))[:10])
        L += [f'## {name}: cited in {cited} of {len(questions)}, mentioned in {mentioned}', '',
              '| Question | Cited | Mentioned | Other sources (first five) |', '|---|---|---|---|', *rows, '',
              f'Most cited sources across all questions: {top or "none"}.', '']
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
        for name, key, _ in ENGINES:
            print(f'{name}: {"configured" if env.get(key) else "not configured"}')
        print('\n'.join(QUESTIONS))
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
