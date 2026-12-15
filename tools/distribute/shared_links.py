#!/usr/bin/env python3
"""
shared_links.py: lists where each publication was posted, for the "Watch" line (narrated video) on its page.

  python3 tools/distribute/shared_links.py <distribution-log checkout> --out shared.json

Reads the publishing Action's sent records (posts/<post id>/<platform>.json on the distribution-log branch) and keeps
only posts that went out ("posted"), with their first URL (a thread's first post). Output: {post id: {platform: url}}.
The deploy runs it before build.py (SHARED_FILE); never fails: a missing log gives an empty file and no line.
"""
import argparse, json, os, sys


def collect(state):
    out = {}
    root = os.path.join(state, 'posts')
    for pid in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        d = os.path.join(root, pid)
        for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if not fn.endswith('.json'):
                continue
            try:
                rec = json.load(open(os.path.join(d, fn), encoding='utf-8'))
            except (OSError, ValueError):
                continue
            urls = rec.get('urls') or []
            if rec.get('status') == 'posted' and urls and str(urls[0]).startswith('https://'):
                out.setdefault(pid, {})[fn[:-5]] = urls[0]
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('state')
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    res = collect(a.state)
    json.dump(res, open(a.out, 'w', encoding='utf-8'), indent=2)
    print(f'{len(res)} posts with links')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
