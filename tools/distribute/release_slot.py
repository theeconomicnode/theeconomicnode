#!/usr/bin/env python3
"""
release_slot.py: the release queue for approved publications (founder decision, December 11, 2026).

Publications go out on fixed release days, Monday, Thursday and Saturday, launch thread at 9 to 10 AM
New York (PLAYBOOK.md
section 10). When the founder approves a study or note, the agent does not pick a date by hand: it runs `assign`,
which reserves the next free release day in distribution/releases.toml. The publication pull request then uses that
date (study.json date, package.py) and is merged on the morning of that day, before the launch window, so no social
post can go out before the page is live (publish.py also refuses posts whose study is not published).

  python3 tools/distribute/release_slot.py next [--after YYYY-MM-DD]          print the next free release day
  python3 tools/distribute/release_slot.py assign <slug> --title "<title>" --question "<reader question>"
                                                                              reserve it (prints the date)
  python3 tools/distribute/release_slot.py done <slug>                        mark a release live after the merge
  python3 tools/distribute/release_slot.py list                               upcoming releases
  python3 tools/distribute/release_slot.py check                              validate releases.toml (also in check.py)

The public release calendar (/releases/, built by build.py with tools/chartbook.py; founder approval, December 16,
2026) shows every "scheduled" entry from its date's morning back: its title, date and `question`, the one-line reader
question in plain words (study.json reader_question once written; never an internal study number). Only approved
publications are ever assigned, so nothing unapproved can appear there.

Smaller posts (bank posts, follow-ups, updates) are placed by package.py and bank.py on the days between releases.
Standard library only.
"""
import argparse, datetime as dt, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q

HEADER = ('# Release queue (tools/distribute/release_slot.py). Fixed release days: Mon, Thu, Sat from Jan 4 2027 (before: Mon, Tue, Thu, Sat), launch at 9 to 10 AM\n'
          '# New York. One release a day, at most three a week. Written by release_slot.py; status "scheduled" until the\n'
          '# page is live, then "released". Founder decision, December 11, 2026 (PLAYBOOK.md section 10).\n')


def _date(v):
    return v if isinstance(v, dt.date) else dt.date.fromisoformat(str(v))


def _esc(s):
    return str(s).replace('\\', '\\\\').replace('"', '\\"')


def save(releases, path=None):
    path = path or q.RELEASES
    out = [HEADER.rstrip('\n')]
    for r in sorted(releases, key=lambda r: _date(r['date'])):
        out += ['', '[[release]]', f'slug = "{_esc(r["slug"])}"', f'title = "{_esc(r.get("title", ""))}"',
                f'date = {_date(r["date"]).isoformat()}', f'status = "{r.get("status", "scheduled")}"']
        if r.get('question'):
            out.append(f'question = "{_esc(r["question"])}"')
        g = [str(x).strip() for x in (r.get('guess') or []) if str(x).strip()]
        if g:   # two short answers a reader can guess between (no page shows guess buttons since Dec 26, 2026); kept when the queue is rewritten
            out.append('guess = [' + ', '.join(f'"{_esc(x)}"' for x in g) + ']')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')


def next_day(after=None, path=None, exclude_slugs=()):
    posts, _ = q.load_all()
    after = after or (dt.date.today() + dt.timedelta(days=1))
    return q.next_release_day(posts, after, q.load_releases(path), exclude_slugs)


def assign(slug, title, after=None, path=None, question=''):
    old = {r.get('slug'): r for r in q.load_releases(path)}.get(slug) or {}
    rel = [r for r in q.load_releases(path) if r.get('slug') != slug]
    d = next_day(after, path, exclude_slugs={slug})
    rel.append({'slug': slug, 'title': title, 'date': d, 'status': 'scheduled', 'question': question or old.get('question', ''),
                # guess answers belong to one question: a new question drops them
                'guess': (old.get('guess') or []) if not question or question == old.get('question') else []})
    save(rel, path)
    # a smaller post already on that day moves to the next free day (the release takes precedence)
    import package
    posts, _ = q.load_all()
    for pid, old, new in package.reschedule_for_launch(posts, d, set(), dt.datetime.now(dt.timezone.utc)):
        print(f'moved {pid} from {old} to {new}: {slug} releases on {d}', file=sys.stderr)
    return d


def done(slug, path=None):
    rel = q.load_releases(path)
    hit = [r for r in rel if r.get('slug') == slug]
    if not hit:
        sys.exit(f'{slug} is not in releases.toml')
    for r in hit:
        r['status'] = 'released'
    save(rel, path)


def sync(path=None):
    """Write status "released" for every entry whose study is live; returns the slugs changed."""
    import tomllib
    with open(path or q.RELEASES, 'rb') as f:
        raw = tomllib.load(f).get('release', [])
    was = {r['slug'] for r in raw if r.get('status', 'scheduled') == 'scheduled'}
    rel = q.load_releases(path)          # already marks live studies as released
    changed = [r['slug'] for r in rel if r['slug'] in was and r['status'] == 'released']
    if changed:
        save(rel, path)
    return changed


def main(argv):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('next'); n.add_argument('--after')
    a = sub.add_parser('assign'); a.add_argument('slug'); a.add_argument('--title', default=''); a.add_argument('--after')
    a.add_argument('--question', default='', help='one-line reader question for the public release calendar')
    d = sub.add_parser('done'); d.add_argument('slug')
    sub.add_parser('list'); sub.add_parser('check'); sub.add_parser('sync')
    x = ap.parse_args(argv)
    after = dt.date.fromisoformat(x.after) if getattr(x, 'after', None) else None
    if x.cmd == 'next':
        print(next_day(after))
    elif x.cmd == 'assign':
        print(assign(x.slug, x.title, after, question=x.question))
    elif x.cmd == 'done':
        done(x.slug)
    elif x.cmd == 'sync':
        print('marked released: ' + (', '.join(sync()) or 'none'))
    elif x.cmd == 'list':
        for r in sorted(q.load_releases(), key=lambda r: _date(r['date'])):
            print(f'{_date(r["date"])} {_date(r["date"]):%a}  {r.get("status", "scheduled"):<9}  {r["slug"]}  {r.get("title", "")}')
    elif x.cmd == 'check':
        E = q.check_releases()
        for e in E:
            print(f'ERROR {e}')
        print('releases.toml: ' + ('FAILED' if E else 'passed'))
        return 1 if E else 0
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
