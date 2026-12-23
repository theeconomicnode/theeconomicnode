#!/usr/bin/env python3
"""
questions.py: the question layer's data (founder, December 23, 2026: agreed in principle; data only, no public page yet).

questions.json holds, per published study, a stable question id, the plain question a reader would type and an
evidence status (answered, partly, null, record_cannot_say), plus a "not answered yet" list. The answer text is never
written there: payload() copies short_answer and does_not_show from the study's own study.json, so an answer can
never say more than its study. build.py writes the payload to /research/questions.json (read by the MCP research
server's list_questions tool) and runs errors() in --check.

Rules: every published study gets exactly one entry (a missing one is listed as a notice, not a failure); ids are unique and never reused; the status is one of the four;
a "not answered yet" entry shows only when public is true (a study that is filed or in progress is not named
publicly before the founder says so).

  python3 tools/questions.py check
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
STATUSES = ('answered', 'partly', 'null', 'record_cannot_say')
STATES = ('in_progress', 'planned', 'out_of_scope')
ID_RE = re.compile(r'^[qn]-[a-z0-9]+(-[a-z0-9]+)*$')


def load(root=ROOT):
    path = os.path.join(root, 'questions.json')
    if not os.path.isfile(path):
        return {'statuses': {}, 'studies': {}, 'not_answered_yet': []}
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def _study(root, slug):
    with open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8') as f:
        return json.load(f)


def payload(root, S, REG):
    """The public JSON: published studies only, answers copied from study.json."""
    data = load(root)
    base = S['base_url']
    out = []
    for s in REG['studies']:
        slug = s['slug']
        e = data['studies'].get(slug)
        if not s.get('published') or not e:
            continue
        j = _study(root, slug)
        out.append({'id': e['id'], 'question': e['ask'], 'status': e['status'],
                    'shortAnswer': j.get('short_answer'), 'doesNotShow': j.get('does_not_show'),
                    'study': {'title': s['title'], 'url': f'{base}/research/{slug}/', 'version': j.get('version'), 'date': j.get('date')}})
    pending = [{'id': n['id'], 'question': n['ask'], 'state': n['state']} for n in data['not_answered_yet'] if n.get('public')]
    return {'name': f'{S["name"]}: questions', 'url': f'{base}/research/questions.json',
            'license': 'https://creativecommons.org/licenses/by/4.0/',
            'note': 'Plain questions with the answer each published study gives, an evidence status and what it does not show. '
                    'answered: the study answers it in the scope it states. partly: a pattern was found but the main open part (often why) is not settled. '
                    'null: we looked for an effect big enough to matter and found none. record_cannot_say: the public record shows something nearby but cannot settle it. '
                    'Answers are copied from each study and say no more than it does.',
            'statuses': data.get('statuses', {}), 'questions': out, 'notAnsweredYet': pending}


def missing(root, REG):
    """Published studies with no entry yet: listed as a notice (like glossary entries), not a failure, so a release branch
    that predates this file still builds; the release pull request adds the entry."""
    data = load(root)
    return [s['slug'] for s in REG['studies'] if s.get('published') and os.path.isdir(os.path.join(root, 'studies', s['slug'])) and s['slug'] not in data['studies']]


def errors(root, REG):
    data = load(root)
    bad, ids = [], set()
    published = [s['slug'] for s in REG['studies'] if s.get('published') and os.path.isdir(os.path.join(root, 'studies', s['slug']))]
    for slug, e in data['studies'].items():
        if slug not in published:
            bad.append(f'questions.json: {slug} is not a published study (add the entry in the release pull request)')
        if e.get('status') not in STATUSES:
            bad.append(f'questions.json: {slug} status must be one of {", ".join(STATUSES)}')
        if not (e.get('ask') or '').strip().endswith('?') or 'itcoin' not in e.get('ask', ''):
            bad.append(f'questions.json: {slug} "ask" must be a plain question that names Bitcoin and ends with ?')
        if not ID_RE.match(e.get('id', '')) or not e['id'].startswith('q-'):
            bad.append(f'questions.json: {slug} id must look like q-some-words')
        if e.get('id') in ids:
            bad.append(f'questions.json: duplicate id {e.get("id")}')
        ids.add(e.get('id'))
    for n in data['not_answered_yet']:
        if n.get('state') not in STATES:
            bad.append(f'questions.json: {n.get("id")} state must be one of {", ".join(STATES)}')
        if not ID_RE.match(n.get('id', '')) or not n['id'].startswith('n-'):
            bad.append(f'questions.json: {n.get("id")} id must look like n-some-words')
        if n.get('id') in ids:
            bad.append(f'questions.json: duplicate id {n.get("id")}')
        ids.add(n.get('id'))
        if not isinstance(n.get('public'), bool):
            bad.append(f'questions.json: {n.get("id")} needs public true or false')
    return bad


if __name__ == '__main__':
    sys.path.insert(0, ROOT)
    reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    problems = errors(ROOT, reg)
    print('\n'.join(problems) or 'questions.json OK')
    sys.exit(1 if problems else 0)
