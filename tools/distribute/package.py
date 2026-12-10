#!/usr/bin/env python3
"""
package.py: turns one published study into its complete distribution package, queued for the publishing Action.

  python3 tools/distribute/package.py studies/<slug> [--date 2027-01-14] [--no-video]

Run it in the same pull request that publishes the study. That merge is the founder's research publication decision,
and it approves the package with it: there is no separate distribution approval (founder decision, December 9, 2026;
PLAYBOOK.md section 0).

It writes, under distribution/queue/:
  <date>-<slug>-thread   the announcement thread for Bluesky, Nostr and X (X without the link), the Nostr long-form
                         summary, and the same summary emailed to newsletter subscribers
  <date>-<slug>-chart-N  up to three chart cards over the next two weeks (Bluesky and Nostr), one published chart and
                         one published sentence each
  <date>-<slug>-video    a 30-60 second captioned video of those charts for Bluesky, X and YouTube (sent only when
                         VIDEO_ENABLED is true)
  <date>-<slug>-narrated the long-form YouTube video: the whole study read by the disclosed AI voice over its section
                         and chart cards, with burned-in subtitles and chapters (sent only when VIDEO_ENABLED is true)

and, through tools/media/make_media.py, the study's one narration: media/<id>/ (episode.json, transcript, subtitles,
chapters) plus the podcast audio and the long video in a draft GitHub release that the merge publishes. The podcast
episode, the Listen line on the study page and the long video all come from that same narration of the page's text.

Everything is built from the published package only: studies.json (title, summary), studies/<slug>/study.json (question,
short_answer, finding_type, unit, population, period, limitations, charts) and the chart files in outputs/. Nothing is
reworded beyond joining published sentences, so every claim's support is the field it was copied from. Then run
check.py --preview, which applies the playbook's rules, as for any post.
"""
import argparse, datetime as dt, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q  # noqa: E402

SITE = q.SITE
RESULT = {'confirmed': 'Confirmed', 'confirmed-narrower': 'Confirmed, narrower than first stated', 'null': 'Null result',
          'inconclusive': 'Inconclusive'}


def toml_str(s):
    return '"""' + str(s).replace('\\', '\\\\').replace('"""', '\\"""') + '"""'


def load(study_dir):
    with open(os.path.join(study_dir, 'study.json'), encoding='utf-8') as f:
        st = json.load(f)
    with open(os.path.join(q.ROOT, 'studies.json'), encoding='utf-8') as f:
        reg = {s['slug']: s for s in json.load(f)['studies']}
    entry = reg.get(st['slug'])
    if not entry or not entry.get('published'):
        sys.exit(f'{st["slug"]} is not marked published in studies.json; a package is made only for published work')
    return st, entry


def fit(text, platform, limit=None):
    """Keeps a published sentence whole; refuses rather than cut it, so a too-long field is fixed by hand in the PR."""
    lim = limit or q.LIMITS[platform]
    if q.text_length(platform, text) > lim:
        raise SystemExit(f'{platform}: "{text[:60]}..." is {q.text_length(platform, text)} characters (limit {lim}). '
                         'Shorten the published sentence on the page and in study.json first, or split it.')
    return text


def thread_parts(st, entry, url, with_link=True):
    parts = [
        f'New research: {entry["title"]}\n\n{st["question"]}',
        f'Short answer: {st["short_answer"]}\n\nResult: {RESULT.get(st["finding_type"], st["finding_type"])}.',
        f'What we counted: {st["unit"]}. Population: {st["population"]}. Period: {st["period"]}.',
        f'What this evidence cannot tell us: {st["limitations"][0]}',
    ]
    if with_link:
        parts.append(f'The study, its frozen protocol, data, code and reviews:\n{url}')
    return parts


def claims(st, entry):
    return [('question', st['question'], f'study.json question: \'{st["question"]}\''),
            ('short answer', st['short_answer'], f'study.json short_answer: \'{st["short_answer"]}\''),
            ('result', st['finding_type'], f'study.json finding_type: \'{st["finding_type"]}\''),
            ('measure', f'{st["unit"]}; {st["population"]}; {st["period"]}',
             f'study.json unit/population/period: \'{st["unit"]}\' / \'{st["population"]}\' / \'{st["period"]}\''),
            ('limitation', st['limitations'][0], f'study.json limitations[0]: \'{st["limitations"][0]}\'')]


def article(st, entry, url):
    lims = '\n'.join(f'- {x}' for x in st['limitations'])
    body = (f'**Question.** {st["question"]}\n\n**Short answer.** {st["short_answer"]}\n\n'
            f'**Result.** {RESULT.get(st["finding_type"], st["finding_type"])} (version {st["version"]}, {st["date"]}).\n\n'
            f'**What we counted.** {st["unit"]}. Population: {st["population"]}. Period: {st["period"]}.\n\n'
            f'**What this evidence cannot tell us.**\n\n{lims}\n\n'
            f'The full study, with its frozen, timestamped protocol, aggregate data, code, reviews and our '
            f'responses: {url}\n\nText and charts: CC BY 4.0. Not financial advice.')
    return {'title': entry['title'], 'summary': entry.get('summary') or st['short_answer'], 'body': body}


def write(qdir, pid, lines):
    d = os.path.join(qdir, pid)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'post.toml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    return d


def claim_lines(cl):
    out = []
    for _, claim, support in cl:
        out += ['', '[[claims]]', f'claim = {toml_str(claim)}', f'support = {toml_str(support)}']
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('study_dir')
    ap.add_argument('--date', help='publication day (default: study.json date)')
    ap.add_argument('--queue', default=q.QUEUE)
    ap.add_argument('--no-video', action='store_true')
    ap.add_argument('--no-media', action='store_true', help='skip the narration (podcast episode and long video)')
    ap.add_argument('--no-upload', action='store_true', help='make the narration but keep audio and video local')
    a = ap.parse_args(argv)
    st, entry = load(a.study_dir)
    slug = st['slug']
    url = f'{SITE}/research/{slug}/'
    day = dt.date.fromisoformat(a.date or st['date'])
    at = lambda d, hh, mm: dt.datetime.combine(day + dt.timedelta(days=d), dt.time(hh, mm)).strftime('%Y-%m-%dT%H:%M:00Z')
    made = []

    # 1. Announcement thread + Nostr long-form summary + email to subscribers.
    parts = [fit(p, 'bluesky') for p in thread_parts(st, entry, url)]
    xparts = [fit(p, 'x') for p in thread_parts(st, entry, url, with_link=False)]
    art = article(st, entry, url)
    pid = f'{day}-{slug}-thread'
    L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). Approved by the study\'s publication merge.',
         f'id = "{pid}"', 'kind = "study"', f'scheduled = {at(0, 14, 45)}',
         'platforms = ["bluesky", "nostr", "x", "email"]', f'source = "{url}"', '',
         '[labels]', 'format = "thread"', 'hook = "finding"', 'link_position = "last"']
    L += claim_lines(claims(st, entry))
    for p in parts:
        L += ['', '[[parts]]', f'text = {toml_str(p)}']
    for p in xparts:
        L += ['', '[[variants.x.parts]]', f'text = {toml_str(p)}']
    L += ['', '[article]', f'title = {toml_str(art["title"])}', f'summary = {toml_str(art["summary"])}', f'body = {toml_str(art["body"])}']
    made.append(write(a.queue, pid, L))

    # 2. Up to three chart cards on days 3, 7 and 11, inside the posting windows.
    charts = [c for c in st.get('charts', []) if c.get('file') and c.get('caption') and c.get('alt')][:3]
    slides = []
    for i, (c, (d, hh, mm)) in enumerate(zip(charts, [(3, 14, 30), (7, 15, 10), (11, 14, 50)]), 1):
        src = os.path.join(a.study_dir, 'outputs', c['file'])
        if not os.path.isfile(src):
            sys.exit(f'chart {c["file"]} is listed in study.json but not in outputs/')
        text = fit(f'{c["caption"]}\n\n{url}', 'bluesky')
        pid = f'{day}-{slug}-chart-{i}'
        L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published).',
             f'id = "{pid}"', 'kind = "study"', f'scheduled = {at(d, hh, mm)}', 'platforms = ["bluesky", "nostr"]',
             f'source = "{url}"', '', '[labels]', 'format = "chart-card"', 'hook = "finding"', 'visual = "chart"',
             'link_position = "last"', '', '[[claims]]', f'claim = {toml_str(c["caption"])}',
             f'support = {toml_str("study.json charts[" + str(i - 1) + "].caption: " + chr(39) + c["caption"] + chr(39))}',
             '', '[[parts]]', f'text = {toml_str(text)}', '[[parts.images]]', f'file = "{c["file"]}"',
             f'alt = {toml_str(c["alt"])}', f'url = "{url}outputs/{c["file"]}"']
        made.append(write(a.queue, pid, L))
        shutil.copy(src, os.path.join(made[-1], c['file']))
        slides.append({'image': src, 'caption': c['caption']})

    # 3. Captioned video of the same charts (Bluesky, X, YouTube), the day after the thread.
    if slides and not a.no_video:
        pid = f'{day}-{slug}-video'
        d = os.path.join(a.queue, pid)
        os.makedirs(d, exist_ok=True)
        spec = os.path.join(d, 'video.json')
        with open(spec, 'w', encoding='utf-8') as f:
            json.dump({'title': entry['title'], 'kicker': 'Research', 'slides': [
                {'image': os.path.relpath(s['image'], q.ROOT), 'caption': s['caption']} for s in slides], 'url': url}, f, indent=2)
        subprocess.run([sys.executable, os.path.join(HERE, 'video.py'), spec, os.path.join(d, 'video.mp4')], check=True, cwd=q.ROOT)
        title = entry['title'] if len(entry['title']) <= 100 else entry['title'][:97] + '...'
        alt = ('Captioned video, no sound. Title card "' + entry['title'] + '", then ' + str(len(slides)) +
               ' charts from the study, each with its published caption: ' + ' '.join(c['alt'] for c in charts))[:1000]
        desc = (f'{st["short_answer"]}\n\nThe full study, with its frozen protocol, data, code and reviews: {url}\n\n'
                'The Economic Node: independent research into Bitcoin as an economic system. Not financial advice. CC BY 4.0.')
        L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). Sent only when VIDEO_ENABLED is true.',
             f'id = "{pid}"', 'kind = "video"', f'scheduled = {at(1, 15, 0)}', 'platforms = ["bluesky", "x", "youtube"]',
             f'source = "{url}"', '', '[labels]', 'format = "video"', 'hook = "finding"', 'visual = "chart"', '',
             '[video]', 'file = "video.mp4"', f'title = {toml_str(title)}', f'alt = {toml_str(alt)}']
        L += claim_lines([claims(st, entry)[1]] + [(None, c['caption'], f'study.json charts caption: \'{c["caption"]}\'') for c in charts])
        L += ['', '[[parts]]', f'text = {toml_str(fit(st["short_answer"] + chr(10) + chr(10) + url, "bluesky"))}',
              '', '[[variants.x.parts]]', f'text = {toml_str(fit(st["short_answer"], "x"))}',
              '', '[[variants.youtube.parts]]', f'text = {toml_str(desc)}']
        made.append(write(a.queue, pid, L))

    # 4. The narration: podcast episode + long-form video for YouTube, two days after the thread.
    if not a.no_media:
        sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
        import make_media as M
        src = M.N.find(a.study_dir)
        ep = M.N.episode(src) if M.N.state(src) == 'current' else None
        if not ep:
            try:
                ep = M.make(src, upload=not a.no_upload, video=True)
            except ImportError:
                sys.exit('The narration needs the text-to-speech packages: pip install -r tools/media/requirements.txt '
                         '(or pass --no-media and let the media workflow make it on the pull request).')
        v = ep['assets'].get('video.mp4')
        if v:
            pid = f'{day}-{slug}-narrated'
            chap = '\n'.join(f'{M.clock(t)} {c}' for t, c in ep.get('chapters', []))
            desc = (f'{st["short_answer"]}\n\nThe full study, read by an AI-generated voice from its published text '
                    f'(Kokoro, an open-source text-to-speech model). Apart from the opening and closing that say so, every word is the '
                    f'published text, approved by a human editor. Tables and code are left out; the page is the authoritative version.\n\n'
                    f'The study, its frozen protocol, data, code and reviews: {url}\n\n'
                    + (f'Chapters\n{chap}\n\n' if len(ep.get('chapters', [])) >= 3 else '')
                    + 'The Economic Node: independent research into Bitcoin as an economic system. Not financial advice. CC BY 4.0.')
            title = f'{entry["title"]} (narrated study)'
            title = title if len(title) <= 100 else entry['title'][:100]
            alt = (f'Narrated video, {M.clock(ep["duration_s"])} long. An AI-generated voice reads the study "{entry["title"]}" over '
                   'a title card, one card per section heading and the study\'s charts, with subtitles of every sentence.')[:1000]
            d = os.path.join(a.queue, pid); os.makedirs(d, exist_ok=True)
            L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). The video is fetched from the',
                 '# GitHub release named below and checked against its sha256 before upload. Sent only when VIDEO_ENABLED is true.',
                 f'id = "{pid}"', 'kind = "video"', f'scheduled = {at(2, 15, 0)}', 'platforms = ["youtube"]',
                 f'source = "{url}"', '', '[labels]', 'format = "video"', 'hook = "finding"', 'visual = "chart"', '',
                 '[video]', 'file = "video.mp4"', f'release = "{ep["release"]}"', f'sha256 = "{v["sha256"]}"', 'synthetic = true',
                 f'title = {toml_str(title)}', f'alt = {toml_str(alt)}']
            L += claim_lines([claims(st, entry)[1]])
            L += ['', '[[parts]]', f'text = {toml_str(desc)}']
            made.append(write(a.queue, pid, L))
        made.append(os.path.join(M.MEDIA, src['id']))

    for m in made:
        print('wrote', os.path.relpath(m, q.ROOT))
    print('Next: python3 tools/distribute/check.py --preview')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
