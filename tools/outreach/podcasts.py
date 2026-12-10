#!/usr/bin/env python3
"""
podcasts.py: checks and schedules a podcast outreach campaign. DORMANT until 8 studies or research notes are published.

  python3 tools/outreach/podcasts.py check    <dir> --campaign <name>                 check shows and one campaign
  python3 tools/outreach/podcasts.py schedule <dir> --campaign <name> --start <date>  spread its sends over weeks

Founder decision, December 10, 2026 (CHANNELS.md, "Podcast outreach"): a recurring, low-frequency campaign that offers
podcasts an audio-only interview with The Economic Node about one specific published study. First campaign after 8
published studies or research notes, then twice a year; between campaigns, a short list of priority shows may be
pitched when a genuinely strong finding appears. Every batch of pitches is approved by the founder before anything is
sent (one pull request in the private research repository), and sends are drip-fed so replies do not all land in the
same week. No mass email, ever.

The database lives in the PRIVATE research repository (theeconomicnode/research, outreach/podcasts/), never in this
public repository, because it holds contact details:

  shows.toml                         [[show]] id, name, url, category, format, contact, contact_source, past_topics,
                                     audience_fit (1 to 3), priority (true/false), status, last_pitched (date or absent)
  campaigns/<name>/campaign.toml     kind = "scheduled" | "priority", study_published_count (for the record)
  campaigns/<name>/<show-id>.toml    show, study (published slug), angle, subject, body, send_on (set by `schedule`)

This file holds only the rules; it never sends anything.
"""
import argparse, datetime as dt, json, math, os, re, sys, tomllib

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'distribute'))
import postqueue as q

MIN_PUBLISHED = 8              # same gate as directory submissions and reading paths
CAMPAIGNS_PER_YEAR = 2         # the weekly monitor raises the next campaign 182 days after the last one
MAX_PER_CAMPAIGN = 20          # a campaign is a short, chosen list, not a mailing
MAX_PRIORITY_BATCH = 5         # off-cycle pitches to priority shows after a genuinely strong finding
MAX_PER_WEEK = 3               # replies must not all land in one week
MIN_WEEKS = 5                  # a scheduled campaign is spread over at least five weeks
REPITCH_DAYS = 365             # a show is pitched again only after a year (priority shows: 120 days)
PRIORITY_REPITCH_DAYS = 120
SEND_WEEKDAYS = (1, 2, 3)      # Tuesday to Thursday
CATEGORIES = ('bitcoin', 'economics', 'money', 'technology', 'personal-finance', 'general')
STATUSES = ('active', 'declined', 'do-not-contact')
SIGNATURE = 'The Economic Node research team'
# Pitches speak for the project. The founder stays anonymous: no personal names, no first-person singular.
FIRST_PERSON = re.compile(r"\bI(?:'m|'ve|'d|'ll)?\b|(?i:\b(?:me|my|mine|myself)\b)")
PERSONAL_INTRO = re.compile(r'\bmy name is\b|\bfounder\b', re.I)


def published(root=q.ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    return {s['slug'] for s in reg['studies']
            if s.get('published') and (s.get('kind') or 'study') in ('study', 'research-note') and s.get('slug')}


def load(path):
    with open(path, 'rb') as f:
        return tomllib.load(f)


def load_campaign(d, name):
    cdir = os.path.join(d, 'campaigns', name)
    meta = load(os.path.join(cdir, 'campaign.toml'))
    pitches = []
    for fn in sorted(os.listdir(cdir)):
        if fn.endswith('.toml') and fn != 'campaign.toml':
            p = load(os.path.join(cdir, fn))
            p['_file'] = os.path.join(cdir, fn)
            p['_name'] = fn[:-5]
            pitches.append(p)
    return meta, pitches


def check_shows(shows):
    E, seen = [], set()
    for s in shows:
        sid = s.get('id', '?')
        for k in ('id', 'name', 'url', 'category', 'format', 'contact', 'contact_source', 'status', 'audience_fit'):
            if k not in s:
                E.append(f'show {sid}: missing {k}')
        if sid in seen:
            E.append(f'show {sid}: duplicate id')
        seen.add(sid)
        if s.get('category') not in CATEGORIES:
            E.append(f'show {sid}: category must be one of {", ".join(CATEGORIES)}')
        if s.get('status') not in STATUSES:
            E.append(f'show {sid}: status must be one of {", ".join(STATUSES)}')
        if s.get('audience_fit') not in (1, 2, 3):
            E.append(f'show {sid}: audience_fit is 1 (weak) to 3 (listeners likely to become readers)')
        if not str(s.get('contact_source', '')).startswith('https://'):
            E.append(f'show {sid}: contact_source must be the public page where the show lists this contact')
    return E


def check_campaign(meta, pitches, shows, pub, today):
    E = []
    kind = meta.get('kind')
    if len(pub) < MIN_PUBLISHED:
        E.append(f'dormant: {len(pub)} of {MIN_PUBLISHED} studies or research notes are published')
    if kind not in ('scheduled', 'priority'):
        E.append('campaign kind must be "scheduled" or "priority"')
    cap = MAX_PRIORITY_BATCH if kind == 'priority' else MAX_PER_CAMPAIGN
    if len(pitches) > cap:
        E.append(f'{len(pitches)} pitches; a {kind} campaign has at most {cap}')
    by_id = {s.get('id'): s for s in shows}
    used = set()
    for p in pitches:
        n = p['_name']
        for k in ('show', 'study', 'angle', 'subject', 'body'):
            if k not in p:
                E.append(f'{n}: missing {k}')
        if E and any(e.startswith(f'{n}: missing') for e in E):
            continue
        if p['show'] != n:
            E.append(f'{n}: the file name must be the show id')
        s = by_id.get(p['show'])
        if not s:
            E.append(f'{n}: show is not in shows.toml')
            continue
        if p['show'] in used:
            E.append(f'{n}: one pitch per show per campaign')
        used.add(p['show'])
        if s.get('status') != 'active':
            E.append(f'{n}: show status is {s.get("status")}; a decline is final')
        if kind == 'priority' and not s.get('priority'):
            E.append(f'{n}: off-cycle pitches go only to shows marked priority')
        last = s.get('last_pitched')
        gap = PRIORITY_REPITCH_DAYS if kind == 'priority' else REPITCH_DAYS
        if isinstance(last, dt.date) and (today - last).days < gap:
            E.append(f'{n}: pitched {last}; wait {gap} days between pitches to the same show')
        if p['study'] not in pub:
            E.append(f'{n}: study "{p["study"]}" is not published; pitches only point to published work')
        link = f'{q.SITE}/research/{p["study"]}/'
        body, subject = p['body'], p['subject']
        if link not in body:
            E.append(f'{n}: the body must link the study page {link}')
        if 'audio' not in body.lower():
            E.append(f'{n}: say plainly that the offer is an audio-only interview')
        if SIGNATURE not in body:
            E.append(f'{n}: sign as "{SIGNATURE}"')
        if len(body) > 1800:
            E.append(f'{n}: body over 1,800 characters; a pitch is short')
        for text in (subject, body):
            if FIRST_PERSON.search(text) or PERSONAL_INTRO.search(text):
                E.append(f'{n}: write as "we"; no personal names, no "I", never mention a founder')
            stripped = q.URL_RE.sub(' ', text)
            for pat, why in q.FORBIDDEN:
                if re.search(pat, stripped, re.I):
                    E.append(f'{n}: wording: {why}')
            for rx in (q.ADDRESS_RE, q.XPUB_RE, q.IPV4_RE, q.HEX64_RE):
                if rx.search(stripped):
                    E.append(f'{n}: looks like an address, key, IP or transaction id')
    return sorted(set(E))


def schedule(pitches, shows, start, kind='scheduled'):
    """Returns {show id: send date}. Priority shows and better audience fit go first; at most MAX_PER_WEEK a week,
    one a day, Tuesday to Thursday, and a scheduled campaign is spread over at least MIN_WEEKS weeks."""
    fit = {s['id']: (not s.get('priority', False), -s.get('audience_fit', 1), s['id']) for s in shows}
    order = sorted((p['show'] for p in pitches), key=lambda sid: fit.get(sid, (True, 0, sid)))
    per_week = MAX_PER_WEEK if kind == 'priority' else max(1, min(MAX_PER_WEEK, math.ceil(len(order) / MIN_WEEKS)))
    days, d, week, in_week = {}, start, None, 0
    for sid in order:
        while True:
            wk = d.isocalendar()[:2]
            if wk != week:
                week, in_week = wk, 0
            if d.weekday() in SEND_WEEKDAYS and in_week < per_week:
                break
            d += dt.timedelta(days=1)
        days[sid] = d
        in_week += 1
        d += dt.timedelta(days=1)
    return days


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('check', 'schedule'))
    ap.add_argument('dir', help='outreach/podcasts in the private research repository')
    ap.add_argument('--campaign', required=True)
    ap.add_argument('--start', type=dt.date.fromisoformat)
    ap.add_argument('--root', default=q.ROOT, help='public repository (for studies.json)')
    a = ap.parse_args(argv)
    shows = load(os.path.join(a.dir, 'shows.toml')).get('show', [])
    meta, pitches = load_campaign(a.dir, a.campaign)
    today = dt.date.today()
    E = check_shows(shows) + check_campaign(meta, pitches, shows, published(a.root), today)
    for e in E:
        print('ERROR', e)
    if E:
        return 1
    if a.cmd == 'schedule':
        if not a.start:
            ap.error('schedule needs --start')
        for sid, day in schedule(pitches, shows, a.start, meta.get('kind', 'scheduled')).items():
            path = os.path.join(a.dir, 'campaigns', a.campaign, f'{sid}.toml')
            text = open(path, encoding='utf-8').read()
            text = re.sub(r'(?m)^send_on = .*\n', '', text).rstrip('\n') + f'\nsend_on = {day.isoformat()}\n'
            open(path, 'w', encoding='utf-8').write(text)
            print(f'{day.isoformat()}  {sid}')
    else:
        print(f'OK: {len(shows)} shows, {len(pitches)} pitches in {a.campaign}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
