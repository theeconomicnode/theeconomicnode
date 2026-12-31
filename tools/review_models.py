#!/usr/bin/env python3
"""
review_models.py: which OpenAI model each outside-review job uses, and the guard that keeps a model swap or a
reviewer-prompt change from landing without an eval (founder, Dec 17, 2026).

Rule: easy, repetitive checks may run on a cheaper model; research and writing stay on the strongest one. A model swap,
an effort change or a reviewer-prompt change is kept only if the fixed eval set of real past cases (private research
repository, evals/reviewers/) scores at least as well as the current setup. The eval runs in .github/workflows/review-evals.yml
(tools/review_evals.py), which writes its verdict into tools/review_models.json under the job's "eval".

  python3 tools/review_models.py show     the routing and each job's prompt hash
  python3 tools/review_models.py check    CI: fails if a job has no passing eval, or its model, effort,
                                          prompt or eval set differs from that eval (a pass scored under an
                                          older SCORING stands, with a note: both arms were scored alike)

Prompt of a job (what the hash covers): posts = tools/distribute/brief-posts.md + distribution/VOICE.md + distribution/WRITING-STANDARD.md (the system
prompt review_posts.py sends); translations = tools/translate/brief-translation.md + distribution/WRITING-STANDARD.md (both since Dec 19, 2026). The translation glossary is left
out on purpose: it is reference data that translation runs extend daily, not reviewer instructions.
"""
import hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, 'tools', 'review_models.json')
PROMPTS = {'posts': ['tools/distribute/brief-posts.md', 'distribution/VOICE.md', 'distribution/WRITING-STANDARD.md'],
           'translations': ['tools/translate/brief-translation.md', 'distribution/WRITING-STANDARD.md']}
SCORING = 1   # version of the eval's requests and scoring (tools/review_evals.py)
# Batch API USD per 1M tokens (input, output); synchronous calls cost about twice. Check openai.com/api/pricing
# (developers.openai.com/api/docs/pricing, read Dec 17, 2026).
PRICES = {'gpt-6.2-sol': (1.00, 5.00), 'gpt-6.1-terra': (0.50, 2.50), 'gpt-6-luna': (0.05, 0.25),
          'gpt-6.2-astra': (4.00, 20.00), 'gpt-5.4-mini': (0.375, 2.25), 'gpt-5.4-nano': (0.10, 0.625)}


def load():
    with open(FILE, encoding='utf-8') as f:
        return json.load(f)


def route(job):
    """{'model': ..., 'effort': ...} for a job."""
    return load()['jobs'][job]


def price(model):
    return PRICES.get(model, PRICES['gpt-6.2-sol'])


def prompt_sha(job, root=ROOT):
    h = hashlib.sha256()
    for rel in PROMPTS[job]:
        p = os.path.join(root, rel)
        h.update(rel.encode() + b'\0' + (open(p, 'rb').read() if os.path.isfile(p) else b'') + b'\0')
    return h.hexdigest()


# The rule texts a reviewer's brief must follow (founder, Dec 21, 2026: the posts reviewer graded on old rules for a day
# after the social voice rules changed; a rule change is not done until the reviewer's brief and eval follow it).
# (file, start marker, end marker): the text from the first to the second marker is hashed.
RULES = {'posts': [('distribution/PLAYBOOK.md', '## 7b. ', '\n## '), ('distribution/PLAYBOOK.md', '## 7f. ', '\n## '),
                   ('distribution/PLAYBOOK.md', '## 8. ', '\n## '), ('distribution/READING-ORDER.md', '**Social posts**', '\n**Coming back'),
                   ('tools/plain_words.py', 'POST_FIRST_TRIPS = [', ']')]}


def rules_sha(job, root=ROOT):
    h = hashlib.sha256()
    for rel, start, end in RULES.get(job, []):
        p = os.path.join(root, rel)
        t = open(p, encoding='utf-8').read() if os.path.isfile(p) else ''
        i = t.find(start)
        j = t.find(end, i + len(start)) if i >= 0 else -1
        h.update(rel.encode() + b'\0' + (t[i:j if j >= 0 else len(t)] if i >= 0 else '').encode() + b'\0')
    return h.hexdigest()


def problems():
    out = []
    for job in RULES:
        ack = (load().get('rules') or {}).get(job) or {}
        if ack.get('rules_sha256') != rules_sha(job):
            out.append(f'{job}: the writing rules this reviewer grades by changed since its brief was last matched to them '
                       f'({ack.get("date", "never")}): {", ".join(r[0] for r in RULES[job])}. Bring the brief '
                       f'({PROMPTS[job][0]}) and the eval set in line with the new rule, run the eval if the brief changed, '
                       f'then record it: python3 tools/review_models.py rules-ack {job}')
    jobs = load()['jobs']
    for job in PROMPTS:
        r = jobs.get(job) or {}
        ev, es = r.get('eval'), r.get('eval_set') or {}
        if not ev or not ev.get('scoring') or not es.get('name') or not es.get('sha256'):
            out.append(f'{job}: no {"eval_set or scoring version" if ev else "recorded eval"} in tools/review_models.json. A job without test evidence never passes.')
            continue
        if r['model'] not in PRICES:
            out.append(f'{job}: model {r["model"]} has no price in tools/review_models.py PRICES')
        diff = [k for k, now in (('model', r['model']), ('effort', r.get('effort')), ('prompt_sha256', prompt_sha(job)),
                                ('set', es['name']), ('set_sha256', es['sha256']))
                if ev.get(k) != now]
        if diff:
            out.append(f'{job}: {", ".join(diff)} changed since its last passing eval ({ev.get("date")}, {ev.get("result")}). '
                       f'Run the eval: dispatch review-evals.yml on main with job={job} and ref=<this branch>; it records '
                       f'the result here if the score holds or rises. If it fails, undo the change.')
        elif ev.get('verdict') != 'PASS':
            out.append(f'{job}: last eval verdict is {ev.get("verdict")}, not PASS')
    return out


def main(argv):
    cmd = argv[0] if argv else 'show'
    if cmd == 'show':
        for job, r in load()['jobs'].items():
            ev = r.get('eval') or {}
            print(f'{job}: {r["model"]} (effort {r.get("effort")}), prompt {prompt_sha(job)[:12]}, '
                  f'last eval {ev.get("verdict", "none")} {ev.get("date", "")}')
        return 0
    if cmd == 'rules-ack':
        data = load()
        for job in argv[1:] or list(RULES):
            data.setdefault('rules', {})[job] = {'rules_sha256': rules_sha(job), 'brief_sha256': hashlib.sha256(
                open(os.path.join(ROOT, PROMPTS[job][0]), 'rb').read()).hexdigest(), 'date': __import__('datetime').date.today().isoformat()}
        with open(FILE, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
        return 0
    if cmd == 'check':
        p = problems()
        for x in p:
            print('::error::' + x if os.environ.get('GITHUB_ACTIONS') else x)
        for job, r in load()['jobs'].items():
            if (r.get('eval') or {}).get('scoring') not in (None, SCORING):
                print(f'note: {job}: its pass was scored under an older version; the next run sends its baseline again')
            if not (r.get('eval') or {}).get('catches'):
                print(f'note: {job}: nobody has checked that each catch names the known fault (tools/review_catches.py)')
        print('Review routing: OK' if not p else f'Review routing: {len(p)} problem(s)')
        return 1 if p else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
