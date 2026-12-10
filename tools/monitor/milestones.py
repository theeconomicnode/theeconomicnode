#!/usr/bin/env python3
"""
milestones.py: weekly check for work the founder deferred until the archive is big enough. Standard library only.

  python3 tools/monitor/milestones.py [--dry-run]

When a milestone is reached it opens one GitHub issue on this repository, once (an issue with the milestone's label,
open or closed, means it was already raised). The issue is the task for the next agent; nothing is built here.

Milestones:
  reading-paths   8 published studies or research notes (the same gate as directory submissions, submit.py): build
                  reader "reading paths" that group related studies by the reader's question, shown on study pages and
                  the research register (founder decision, December 10, 2026). The cross-linking rule (study.json
                  related) is the groundwork.
Needs GITHUB_TOKEN with issues: write and GITHUB_REPOSITORY (both supplied by the Action).
"""
import argparse, json, os, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MILESTONES = [{
    'label': 'reading-paths', 'min_published': 8,
    'title': 'Build reading paths: 8 studies or research notes are published',
    'body': ('{n} studies and research notes are now published, which reaches the threshold the founder set on December 10, '
             '2026 for reading paths.\n\nTask: group related published studies by the reader\'s question (for example "Is '
             'bitcoin used as money?"), using study.json `related` links and the research catalogue '
             '(/research/catalogue.json). Show each path on the study pages it contains and on the research register. '
             'Paths only link published work and add no claims. The build goes in an ordinary pull request.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}]


def published_count(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    return sum(1 for s in reg['studies'] if s.get('published') and (s.get('kind') or 'study') in ('study', 'research-note'))


def gh(method, path, token, body=None):
    req = urllib.request.Request(f'https://api.github.com{path}', method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                                          'Content-Type': 'application/json', 'User-Agent': 'TheEconomicNode-milestones'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def run(n, env=os.environ, call=gh, dry=False):
    """Returns the list of (label, action) taken."""
    repo, token = env.get('GITHUB_REPOSITORY', 'theeconomicnode/theeconomicnode'), env.get('GITHUB_TOKEN', '')
    out = []
    for m in MILESTONES:
        if n < m['min_published']:
            out.append((m['label'], f'not yet: {n} of {m["min_published"]} published'))
            continue
        if dry or not token:
            out.append((m['label'], 'reached; would open the issue' + ('' if token else ' (no GITHUB_TOKEN)')))
            continue
        q = urllib.parse.quote(m['label'])
        if call('GET', f'/repos/{repo}/issues?labels={q}&state=all&per_page=1', token):
            out.append((m['label'], 'reached; issue already open or done'))
            continue
        issue = call('POST', f'/repos/{repo}/issues', token,
                     {'title': m['title'], 'body': m['body'].format(n=n), 'labels': [m['label']]})
        out.append((m['label'], f'reached; opened {issue.get("html_url")}'))
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    n = published_count()
    for label, what in run(n, dry=a.dry_run):
        print(f'{label}: {what}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
