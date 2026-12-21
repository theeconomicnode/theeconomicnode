#!/usr/bin/env python3
"""
chartbook.py: the monthly chartbook and the public release calendar (founder approval, December 16, 2026).

Both are built by build.py from the published record only; nothing is written by hand for them.

Monthly chartbook (/chartbook/ and /chartbook/<YYYY-MM>/, with a PDF of each edition made by tools/study_pdf.py):
  the key chart of every published study (study.json key_chart, the chart that best shows what the study found), one
  page, grouped by research territory. The first edition (December 2026) was issued on December 16, 2026 and stays
  live to December 31: each study's key chart is added as it publishes (founder, December 19). Every later edition is issued on
  the 1st of the month after the one it covers (January's on February 1) and covers the studies published in or before that month. Each chart is shown as its study published it, in the version that was current on the edition's
  cut-off day (a later version never changes an earlier edition), stamped with its publication date, version and data
  period. Charts never update themselves (freshness rule, December 10, 2026): an edition shows no number that is
  newer than its studies.

Release calendar (/releases/, /releases/calendar.ics, /releases/feed.xml):
  the approved publications booked in distribution/releases.toml (release_slot.py writes an entry only when the
  founder approves a publication) that are still "scheduled" for today or later. Each shows its title, date and a
  one-line reader question: the entry's `question` (release_slot.py assign --question), else the study's
  reader_question once its package is in the repository. Never anything that is not booked there.

  python3 tools/chartbook.py editions      list the chartbook editions that exist today
  python3 tools/chartbook.py releases      list what the release calendar shows today
  python3 tools/chartbook.py bookings OUT  write the bookings held in open release pull requests (Pages build)
Standard library only. TEN_TODAY=YYYY-MM-DD overrides today's date (tests).
"""
import datetime as dt, json, os, re, sys, tomllib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIRST = ('2026-12', dt.date(2026, 12, 16), dt.date(2026, 12, 31))   # the first edition: month, issue day, last cut-off day
# (a live edition: issued Dec 16, then each new study's chart is added as it publishes, to Dec 31; founder, Dec 19)
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
TZ_NOTE = '9 to 10 AM Eastern Time (ET)'


def today():
    v = os.environ.get('TEN_TODAY')
    return dt.date.fromisoformat(v) if v else dt.datetime.now(dt.timezone.utc).date()


def long_date(d):
    d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
    return f'{MONTHS[d.month - 1]} {d.day}, {d.year}'  # US date style, as on every other page


def month_label(mid):
    y, m = mid.split('-')
    return f'{MONTHS[int(m) - 1]} {y}'


def _vkey(v):
    return [int(x) if x.isdigit() else x for x in re.split(r'[.]', str(v))]


def first_clause(s):
    """The study's period up to its first top-level semicolon: the main span, without the sub-window detail."""
    depth = 0
    for n, ch in enumerate(s or ''):
        depth += ch == '('; depth -= ch == ')'
        if ch == ';' and depth == 0:
            return s[:n].strip()
    return (s or '').strip()


def _json(path):
    return json.load(open(path, encoding='utf-8')) if os.path.isfile(path) else {}


def version_at(root, slug, cutoff, current):
    """(version, study.json, folder) of the version that was current on `cutoff`: a version kept in versions/<slug>/
    was replaced on its snapshot_date, so the earliest one replaced after the cut-off is the one readers saw then."""
    base = os.path.join(root, 'versions', slug)
    later = []
    for v in (os.listdir(base) if os.path.isdir(base) else []):
        snap = _json(os.path.join(base, v, 'SNAPSHOT.json'))
        if snap.get('snapshot_date') and dt.date.fromisoformat(snap['snapshot_date']) > cutoff:
            later.append(v)
    if later:
        v = min(later, key=_vkey)
        return v, _json(os.path.join(base, v, 'study.json')), os.path.join(base, v)
    return current, None, None


def edition_ids(now=None):
    """[(id, issue day, cut-off day)] for every edition issued on or before today, newest first.
    The rule (founder, Dec 19, 2026): an edition is final only once its month has ended, and every edition holds the key
    chart of every study published on or before its cut-off, so no published study is ever left out of the newest
    edition except one published in the current month (from January 2027), which joins its month's edition on the 1st
    of the next month. December 2026, the first edition, was issued mid-month (Dec 16) and is live: it takes in each
    study's key chart as it publishes, to the end of the month. test_chartbook checks the rule day by day."""
    now = now or today()
    out = []
    if now >= FIRST[1]:
        out.append((FIRST[0], FIRST[1], min(FIRST[2], now)))
    y, m = FIRST[1].year, FIRST[1].month
    while True:
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)          # the month this edition covers
        issue = dt.date(y + 1, 1, 1) if m == 12 else dt.date(y, m + 1, 1)
        if issue > now: break
        out.append((f'{y:04d}-{m:02d}', issue, issue - dt.timedelta(days=1)))
    return out[::-1]


def edition(root, reg, eid, issue, cutoff, prev_cutoff=None):
    """One edition: the key chart of every study published on or before the cut-off, in its version of that day."""
    items = []
    for st in reg['studies']:
        if not st.get('published') or (st.get('kind') or 'study') != 'study' or not st.get('date'): continue
        if dt.date.fromisoformat(st['date']) > cutoff: continue
        cur = _json(os.path.join(root, 'studies', st['slug'], 'study.json'))
        v, old, folder = version_at(root, st['slug'], cutoff, str(cur.get('version') or st.get('version') or ''))
        sj = old or cur
        kc = sj.get('key_chart') or {}
        if not kc.get('file'): continue
        stem = os.path.splitext(kc['file'])[0]
        if old:   # an earlier version: its own frozen chart, served with the version at /research/<slug>/v<version>/
            if not os.path.isfile(os.path.join(folder, 'outputs', kc['file'])): continue
            img, chart_page, generated = f'/research/{st["slug"]}/v{v}/outputs/{kc["file"]}', f'/research/{st["slug"]}/v{v}/', False
        else:     # the current version: the image of its chart page (credit drawn in), as /charts/ shows it
            card = os.path.join(root, 'studies', st['slug'], 'cards', stem + '.png')
            ext = 'png' if os.path.isfile(card) else 'svg'
            img, chart_page, generated = f'/charts/img/{st["slug"]}-{stem}-chart.{ext}', f'/charts/{st["slug"]}-{stem}/', ext == 'svg'
        new = prev_cutoff is None or dt.date.fromisoformat(st['date']) > prev_cutoff
        items.append({'slug': st['slug'], 'title': sj.get('title') or st['title'], 'territory': st.get('territory') or '',
                      'question': sj.get('reader_question') or '', 'caption': kc.get('caption') or '', 'finding': sj.get('finding_sentence') or '',
                      'alt': kc.get('alt') or kc.get('caption') or '', 'limits': sj.get('does_not_show') or '',
                      'period': first_clause(sj.get('period')), 'version': v, 'published': st['date'], 'new': new,
                      'superseded': bool(old), 'img': img, 'chart_page': chart_page, 'generated': generated,
                      'url': f'/research/{st["slug"]}/' + (f'v{v}/' if old else '')})
    items.sort(key=lambda i: i['published'], reverse=True)
    return {'id': eid, 'label': month_label(eid), 'issued': issue, 'cutoff': cutoff, 'items': items}


def editions(root, reg, now=None):
    ids = edition_ids(now)
    out = []
    for n, (eid, issue, cutoff) in enumerate(ids):
        prev = ids[n + 1][2] if n + 1 < len(ids) else None
        out.append(edition(root, reg, eid, issue, cutoff, prev))
    return [e for e in out if e['items']]


def pdf_name(eid):
    return f'the-economic-node-chartbook-{eid}.pdf'


# ---------- release calendar ----------

def releases(root, now=None, extra=None):
    """Booked, approved releases still to come: [{slug, title, date, question}] oldest first. `extra` adds bookings
    that are not on main yet (the release pull requests' own releases.toml entries, from `bookings`; the file named by
    BOOKINGS_FILE in the Pages build); an entry on main wins over one from a pull request."""
    now = now or today()
    path = os.path.join(root, 'distribution', 'releases.toml')
    rel = tomllib.load(open(path, 'rb')).get('release', []) if os.path.isfile(path) else []
    if extra is None and os.environ.get('BOOKINGS_FILE') and os.path.isfile(os.environ['BOOKINGS_FILE']):
        extra = json.load(open(os.environ['BOOKINGS_FILE'], encoding='utf-8'))
    on_main = {r.get('slug') for r in rel}
    rel = rel + [r for r in (extra or []) if r.get('slug') not in on_main]
    out = []
    for r in rel:
        d = r.get('date'); d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
        if r.get('status', 'scheduled') != 'scheduled' or d < now or not r.get('title'): continue
        q = ((r.get('question') or '').strip() or _json(os.path.join(root, 'studies', r['slug'], 'study.json')).get('reader_question')
             or r.get('reader_question') or '')
        out.append({'slug': r['slug'], 'title': r['title'], 'date': d, 'question': q, 'guess': r.get('guess') or []})
    return sorted(out, key=lambda r: r['date'])


def bookings(repo, token=None):
    """Release bookings that exist only in open release pull requests. Each approved study's release pull request books
    its day in its own copy of distribution/releases.toml (release_slot.py assign, run only after the founder's
    approve), so main does not see it until the release morning. Reads, for every open, non-draft pull request from
    this repository, its releases.toml and the booked study's reader_question. Read-only GitHub API calls."""
    import base64, urllib.request

    def get(path):
        req = urllib.request.Request(f'https://api.github.com/repos/{repo}/{path}', headers={'Accept': 'application/vnd.github+json',
                                     'User-Agent': 'release-calendar', **({'Authorization': f'Bearer {token}'} if token else {})})
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)

    def file(path, ref):
        try:
            return base64.b64decode(get(f'contents/{path}?ref={ref}')['content']).decode('utf-8')
        except Exception:
            return None

    main = {r.get('slug') for r in tomllib.loads(file('distribution/releases.toml', 'main') or '').get('release', [])}
    out, seen = [], set()
    for pr in get('pulls?state=open&per_page=100'):
        if pr.get('draft') or (pr.get('head') or {}).get('repo', {}).get('full_name') != repo: continue
        sha = pr['head']['sha']
        text = file('distribution/releases.toml', sha)
        if not text: continue
        for r in tomllib.loads(text).get('release', []):
            if r.get('status', 'scheduled') != 'scheduled' or r.get('slug') in main or r.get('slug') in seen: continue
            sj = json.loads(file(f'studies/{r["slug"]}/study.json', sha) or '{}')
            if not sj: continue   # only a pull request that carries the booked study itself counts
            seen.add(r['slug'])
            out.append({'slug': r['slug'], 'title': r.get('title') or sj.get('title') or '', 'date': str(r['date']),
                        'status': 'scheduled', 'question': r.get('question') or '', 'reader_question': sj.get('reader_question') or '',
                        'guess': r.get('guess') or []})
    return out


def _ics_text(s):
    return str(s).replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')


def _fold(line):
    out, b = [], line.encode('utf-8')
    while len(b) > 74:
        cut = 74
        while (b[cut] & 0xC0) == 0x80: cut -= 1
        out.append(b[:cut].decode('utf-8')); b = b' ' + b[cut:]
    out.append(b.decode('utf-8'))
    return '\r\n'.join(out)


def ics(rel, base, domain, name, stamp):
    """iCalendar of the booked releases: 9 to 10 AM New York on the release day (America/New_York, with its rules)."""
    L = ['BEGIN:VCALENDAR', 'VERSION:2.0', f'PRODID:-//{name}//Release calendar//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
         f'X-WR-CALNAME:{_ics_text(name + ": upcoming releases")}', 'X-WR-TIMEZONE:America/New_York',
         'BEGIN:VTIMEZONE', 'TZID:America/New_York',
         'BEGIN:DAYLIGHT', 'TZOFFSETFROM:-0500', 'TZOFFSETTO:-0400', 'TZNAME:EDT', 'DTSTART:19700308T020000', 'RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU', 'END:DAYLIGHT',
         'BEGIN:STANDARD', 'TZOFFSETFROM:-0400', 'TZOFFSETTO:-0500', 'TZNAME:EST', 'DTSTART:19701101T020000', 'RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU', 'END:STANDARD',
         'END:VTIMEZONE']
    for r in rel:
        d = r['date'].strftime('%Y%m%d')
        desc = (r['question'] + '\n\n' if r['question'] else '') + f'New study from {name}. It will be at {base}/research/{r["slug"]}/'
        L += ['BEGIN:VEVENT', f'UID:release-{r["slug"]}@{domain}', f'DTSTAMP:{stamp}', f'DTSTART;TZID=America/New_York:{d}T090000',
              f'DTEND;TZID=America/New_York:{d}T100000', f'SUMMARY:{_ics_text("New study: " + r["title"])}',
              f'DESCRIPTION:{_ics_text(desc)}', f'URL:{base}/releases/', 'TRANSP:TRANSPARENT', 'END:VEVENT']
    L.append('END:VCALENDAR')
    return '\r\n'.join(_fold(l) for l in L) + '\r\n'


def rss(rel, base, name, now):
    from html import escape as e
    from email.utils import format_datetime
    pub = format_datetime(dt.datetime(now.year, now.month, now.day, tzinfo=dt.timezone.utc))
    items = ''.join(
        f'<item><title>{e(long_date(r["date"]) + ": " + r["title"])}</title><link>{base}/releases/</link>'
        f'<guid isPermaLink="false">release-{e(r["slug"])}-{r["date"].isoformat()}</guid>'
        f'<description>{e(r["question"] or ("New study, " + long_date(r["date"])))}</description></item>\n' for r in rel)
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f'<title>{e(name)}: upcoming releases</title><link>{base}/releases/</link>'
            f'<atom:link href="{base}/releases/feed.xml" rel="self" type="application/rss+xml"/>'
            f'<description>Approved studies booked for release, with their dates. Released studies are in {base}/feed.xml.</description>'
            f'<language>en</language><lastBuildDate>{pub}</lastBuildDate>\n{items}</channel></rss>\n')


def main(argv):
    reg = _json(os.path.join(ROOT, 'studies.json'))
    if argv[:1] == ['editions']:
        for ed in editions(ROOT, reg):
            print(f'{ed["id"]}: issued {ed["issued"]}, cut-off {ed["cutoff"]}, {len(ed["items"])} chart(s)')
            for i in ed['items']:
                print(f'  {i["published"]} v{i["version"]} {i["title"]}' + (' (new)' if i['new'] else ''))
        return 0
    if argv[:1] == ['bookings']:
        # python3 tools/chartbook.py bookings OUT.json  (Pages build; never fails it: an error writes an empty list)
        try:
            found = bookings(os.environ.get('GITHUB_REPOSITORY', 'theeconomicnode/theeconomicnode'), os.environ.get('GITHUB_TOKEN'))
        except Exception as e:
            print(f'bookings: could not read open release pull requests ({type(e).__name__}: {e}); main only'); found = []
        json.dump(found, open(argv[1], 'w', encoding='utf-8'), indent=1)
        print(f'bookings: {len(found)} booked release(s) from open pull requests')
        return 0
    if argv[:1] == ['releases']:
        for r in releases(ROOT):
            print(f'{r["date"]} {r["title"]}' + ('' if r['question'] else '  (no question: add one with release_slot.py assign --question)'))
        return 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
