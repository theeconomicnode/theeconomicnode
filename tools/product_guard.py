#!/usr/bin/env python3
"""Product guard (founder rule, December 31, 2026): no public product or tool page without the founder's approved preview.

A product or tool path is any file under content/products/, content/tools/, static/products/ or static/tools/, or a content page
carrying <meta name="ten-kind" content="product"> or "tool". Each such file must belong to an entry in product-approvals.json:
{"id": "...", "paths": ["content/products/x/"], "approved_utc": "...", "founder_message": "cmsg_..."}.
Usage: python3 tools/product_guard.py        (checks every tracked file; exit 1 on a path with no approval)
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATHS = re.compile(r'^(content|static)/(products|tools)/')
META = re.compile(r'<meta\s+name=["\']ten-kind["\']\s+content=["\'](product|tool)["\']', re.I)


def tracked(root):
    return subprocess.run(['git', '-C', root, 'ls-files'], capture_output=True, text=True, check=True).stdout.splitlines()


def product_files(root, files):
    out = []
    for f in files:
        if PATHS.match(f): out.append(f)
        elif f.startswith('content/') and f.endswith('.html'):
            try:
                if META.search(open(os.path.join(root, f), encoding='utf-8', errors='ignore').read()): out.append(f)
            except OSError: pass
    return out


def check(root=ROOT, files=None):
    files = tracked(root) if files is None else files
    data = json.load(open(os.path.join(root, 'product-approvals.json')))
    problems, covered = [], []
    for a in data.get('approved', []):
        if not (a.get('approved_utc') and str(a.get('founder_message', '')).startswith('cmsg_') and a.get('paths')):
            problems.append(f'approval entry {a.get("id", "?")} needs approved_utc, founder_message (cmsg_...) and paths')
        covered += a.get('paths', [])
    for f in product_files(root, files):
        if not any(f == c or f.startswith(c if c.endswith('/') else c + '/') for c in covered):
            problems.append(f'{f}: product or tool page with no founder approval in product-approvals.json (preview HTML goes to the founder first)')
    return problems


if __name__ == '__main__':
    p = check()
    for x in p: print('FAIL', x)
    print('product guard:', 'FAILED' if p else 'ok')
    sys.exit(1 if p else 0)
