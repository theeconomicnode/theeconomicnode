#!/usr/bin/env python3
"""Privacy check for the PUBLIC repository (founder rule, December 13, 2026).

This repository is public. Private business and research material lives only in the private repository
theeconomicnode/research. This check fails if a tracked file looks like it belongs there, or if any file contains
machine details, personal contact details, secrets or links into the private repository.

What must always be saved in the private research repository, never here:
  - prices, the pricing and services guide, monetisation plans, client or inquiry records;
  - the idea intake, Research ROI rankings, challenge notes, dossiers, gate files and unpublished study plans or drafts
    (a study's package arrives here only in the pull request that publishes it, after the founder's "approve");
  - plain-language explainers and briefs written for the founder;
  - outreach, podcast and follow lists, and anything else that names a person or an account;
  - anything about the node's location, IP, holdings or machine, or anything that identifies the founder.

Usage: python3 tools/privacy_check.py [--all-files PATH ...]
With no arguments it checks every file git tracks. Exit status 1 when something is found.
"""
import re
import subprocess
import sys

# Directories and file names that only belong in the private research repository. Code under tools/ and .github/
# may carry these words in its own name (for example tools/discovery/, which writes only to the private repo).
PRIVATE_DIRS = re.compile(
    r'(^|/)(gates|challenge-notes|dossiers?|ranking|intake|idea-intake|follows|outreach|enquiries|inquiries|clients|business|'
    r'monetisation|monetization|pricing|explainers?|briefs?|ledger)/', re.I)
PRIVATE_NAMES = re.compile(
    r'(explainer|plain-brief|idea-intake|RANKING|monetis|monetiz|pricing|price-list|services-guide|rate-card|'
    r'enquir|inquir|client-|challenge-note|dossier|outreach-list|podcast-list|pipeline-plan)[^/]*$', re.I)
CODE_DIRS = re.compile(r'^(tools|\.github)/')

CONTENT = [
    (re.compile(r'\b[A-Za-z0-9._%+-]+@(gmail|googlemail|proton|protonmail|pm|yahoo|outlook|hotmail|live|icloud|me|'
                r'gmx|aol|yandex|mail)\.(com|me|ch|net|org)\b', re.I), 'personal email address'),
    (re.compile(r'\b[a-z_][a-z0-9_-]*@[A-Za-z0-9-]+:~'), 'shell prompt (username@machine)'),
    (re.compile(r'/home/[a-z]|/Users/[A-Za-z]|[Cc]:\\+Users\\+'), 'home directory path'),
    (re.compile(r'\bosuser\b'), 'machine username'),
    (re.compile(r'\b(10\.\d{1,3}|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b'), 'private IP address'),
    (re.compile(r'rpcpassword\s*=\s*\S|rpcauth\s*=\s*\S|\.bitcoin/\.cookie'), 'node RPC credential'),
    (re.compile(r'\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|\bsk-[A-Za-z0-9_-]{30,}|'
                r'\bAKIA[0-9A-Z]{16}\b|\bxox[abprs]-[A-Za-z0-9-]{10,}|\bnsec1[02-9ac-hj-np-z]{50,}|'
                r'\b(sk|rk)_live_[A-Za-z0-9]{10,}|\bAIza[0-9A-Za-z_-]{35}\b'), 'secret token'),
    (re.compile(r'github\.com/theeconomicnode/research/(blob|tree|raw|commit|pull|issues)\b|'
                r'raw\.githubusercontent\.com/theeconomicnode/research\b', re.I), 'link into the private repository'),
]
PRIVATE_KEY = re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----\s*[A-Za-z0-9+/=]{40}')
# Files that hold these patterns on purpose (the checks themselves and their tests).
CONTENT_EXEMPT = re.compile(
    r'^(tools/privacy_check\.py|tools/test_privacy_check\.py|tools/release_check\.py|tools/freshness/check\.py|'
    r'build\.py|(.*/)?test_[^/]*\.py)$')


def tracked_files():
    out = subprocess.run(['git', 'ls-files', '-z'], capture_output=True, check=True).stdout
    return [p for p in out.decode('utf-8', 'replace').split('\0') if p]


def links(paths):
    """Tracked symbolic links: one could make a build publish, or a reviewer read, a file outside the repository (security audit SEC-01)."""
    out = subprocess.run(['git', 'ls-files', '-s', '-z'], capture_output=True).stdout.decode('utf-8', 'replace')
    found = {e.split('\t', 1)[1] for e in out.split('\0') if e.startswith('120000 ')}
    return [f'{p}: symbolic link (commit the file itself)' for p in paths if p in found]


def check_path(path):
    if CODE_DIRS.match(path):
        return []
    found = []
    if PRIVATE_DIRS.search(path):
        found.append('folder that belongs in the private research repo')
    elif PRIVATE_NAMES.search(path):
        found.append('file name that belongs in the private research repo')
    return found


def check_text(path, text):
    if CONTENT_EXEMPT.match(path):
        return []
    found = ['private key block'] if PRIVATE_KEY.search(text) else []
    for n, line in enumerate(text.splitlines(), 1):
        for pat, what in CONTENT:
            if pat.search(line):
                found.append(f'line {n}: {what}')
    return found


def check(paths, read=None):
    problems = []
    for p in paths:
        for what in check_path(p):
            problems.append(f'{p}: {what}')
        try:
            data = read(p) if read else open(p, 'rb').read()
        except OSError:
            continue
        if b'\0' in data[:8192] or len(data) > 5_000_000:
            continue
        for what in check_text(p, data.decode('utf-8', 'ignore')):
            problems.append(f'{p}: {what}')
    return problems


def main(argv):
    paths = argv[1:] or tracked_files()
    problems = links(paths) + check(paths)
    if problems:
        print('Privacy check FAILED. This repository is public; move this material to the private research repo '
              '(theeconomicnode/research) or remove it:')
        for p in problems:
            print('  ' + p)
        return 1
    print(f'Privacy check passed ({len(paths)} files).')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
