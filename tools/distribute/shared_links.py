#!/usr/bin/env python3
"""
shared_links.py: lists where each publication was posted, for the "Watch" line (narrated video) on its page.

  python3 tools/distribute/shared_links.py <distribution-log checkout> --out shared.json

Reads the publishing Action's sent records (posts/<post id>/<platform>.json on the distribution-log branch) and keeps
only posts that went out ("posted"), with their first URL (a thread's first post). Output: {post id: {platform: url}}, plus
"youtube_at" (the day a YouTube video went out) beside a "youtube" link.
The deploy runs it before build.py (SHARED_FILE); never fails: a missing log gives an empty file and no line.

A YouTube link is kept only when YouTube itself says the video is public (its oEmbed address answers 200 for a public
video and 401, 403 or 404 for a private, removed or blocked one), so a study page never sends a reader to a video they
cannot watch. A video that cannot be checked (no network, a timeout) is left out for this deploy and tried again on the
next one. `--no-check` skips the check (tests, offline runs).
"""
import argparse, json, os, sys, urllib.error, urllib.parse, urllib.request

OEMBED = 'https://www.youtube.com/oembed?format=json&url='


def youtube_public(url, timeout=10):
    """True only when YouTube's oEmbed address answers 200 for this video."""
    try:
        req = urllib.request.Request(OEMBED + urllib.parse.quote(url, safe=''), headers={'User-Agent': 'shared-links-check'})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status == 200
    except (urllib.error.URLError, OSError, ValueError):
        return False


def keep_public(res, is_public=youtube_public):
    """Drops each YouTube link whose video is not public. Returns (kept, number dropped)."""
    out, dropped = {}, 0
    for pid, links in res.items():
        ok = 'youtube' not in links or is_public(links['youtube'])
        kept = links if ok else {k: v for k, v in links.items() if k not in ('youtube', 'youtube_at')}
        dropped += 0 if ok else 1
        if kept:
            out[pid] = kept
    return out, dropped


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
                if fn == 'youtube.json':
                    # The day it went out, for build.shared_line. recorded_at can move when a record is written again
                    # (publish.py), so the earliest of the dates the record carries is used.
                    days = [str(rec[k])[:10] for k in ('sent_at', 'scheduled', 'recorded_at') if rec.get(k)]
                    if days:
                        out[pid]['youtube_at'] = min(days)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('state')
    ap.add_argument('--out', required=True)
    ap.add_argument('--no-check', action='store_true', help='keep YouTube links without asking YouTube if they are public')
    a = ap.parse_args(argv)
    res = collect(a.state)
    if not a.no_check:
        res, dropped = keep_public(res)
        if dropped:
            print(f'{dropped} YouTube link(s) left out: video not public or not checkable')
    json.dump(res, open(a.out, 'w', encoding='utf-8'), indent=2)
    print(f'{len(res)} posts with links')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
