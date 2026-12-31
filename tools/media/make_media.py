#!/usr/bin/env python3
"""
media.py: one narration script, every audio and video asset. Turns a published page into a podcast episode, a 16:9
narrated video for YouTube, subtitles and a transcript, all from the page's own text (tools/media/narration.py), so no
asset can say anything the approved page does not. The podcast reads the whole article; the video reads only the page
top (title, "The finding in one sentence", "In 30 seconds", "What it means"; about 3 minutes; founder, Dec 13, 2026).

  python3 tools/media/make_media.py list                       sources and the state of their media
  python3 tools/media/make_media.py make <source> [...]        make (or remake) the media for these sources
  python3 tools/media/make_media.py make --missing             make media for every source that has none, is stale,
                                                          or whose release is gone (needs GITHUB_TOKEN for that check)
  python3 tools/media/make_media.py pending               list those sources (exit 0 even when none)
  ... pending|make --missing --changed-since origin/main      only pages this branch changed (pull requests)
        --no-upload   keep the audio and video local (media/<id>/), skip the draft release
        --no-video    audio, transcript and subtitles only
  python3 tools/media/make_media.py ready <slug> [...]         release gate: narration current and in a release (needs GITHUB_TOKEN)
  python3 tools/media/make_media.py publish                    on main: publish the draft releases that merged episodes
                                                          point to, verify every asset, write media/live.json
  python3 tools/media/make_media.py check                      offline checks of every media/<id>/ folder
  python3 tools/media/make_media.py cover static/podcast/cover.jpg    the podcast cover (3000x3000)

Release timing (founder, Dec 21, 2026): a release pull request narrates its new page once the study is signed (the text is
final), so the audio and video are checked and waiting in a draft release before release day; the merge publishes them
in the same deploy as the page, with its Listen line. distribution/media-hold.json pauses a page's narration.

What it writes, per source, in media/<id>/ (committed with the publication's pull request; small text files only):
  episode.json   what was made, from which text (script sha256), with which model and voice; sizes, durations and
                 sha256 of the audio and video; chapter times; under "video", the video's own script sha256, duration
                 and chapters (it reads the page top only)
  transcript.txt the podcast narration in written form (the page's text plus the spoken disclosure)
  captions.vtt / captions.srt   subtitles timed to the podcast narration (the video's are burned in)
  chapters.json  Podcasting 2.0 chapters (one per section heading)
The audio (audio.mp3) and video (video.mp4) go to a DRAFT GitHub release, media-<id>, which nobody outside the
organisation can see. When the pull request is merged (the founder's publication decision), the site deploy runs
`publish`, which makes the release public after checking each file against episode.json; the podcast feed and the
page's Listen line then point to it. GitHub releases have no bandwidth or total-size limit (GitHub docs, "About
releases"), so hosting stays free at any audience size; the feed itself lives on our own domain, so it can move to
any other host without listeners resubscribing.

Requires: ffmpeg, and for `make` the packages in tools/media/requirements.txt (Phonon, free and open-weight, on the
CPU) and Chrome or Chromium for the video frames.
"""
import argparse, datetime as dt, hashlib, html, http.client, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import narration as N  # noqa: E402

ROOT, MEDIA, S = N.ROOT, N.MEDIA, N.S
W, H, FPS = 1920, 1080, 24
VIDEO_FPS = 10      # the long video is still slides under subtitles: 10 frames a second keeps cues sharp and the render small
MP3_KBPS = 64
LIVE = os.path.join(MEDIA, 'live.json')
TEXT_FILES = ('episode.json', 'transcript.txt', 'captions.vtt', 'captions.srt', 'chapters.json')
BINARIES = {'audio.mp3': 'audio/mpeg', 'video.mp4': 'video/mp4'}
CAPTION_CHARS = 84   # at most two lines of about 42 characters on screen


def repo():
    m = re.match(r'https://github\.com/([^/]+/[^/]+?)/?$', S['repo_url'])
    return m.group(1)


def tag(ep_id, script_sha, voice):
    """One release per narration: a page whose text or narrator changes gets a new release, never a replaced file."""
    import hashlib as _h
    return f'media-{ep_id}-{_h.sha256((script_sha + voice).encode()).hexdigest()[:8]}'


def asset_url(ep, name):
    return f'{S["repo_url"]}/releases/download/{ep["release"]}/{name}'


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


# ---- subtitles ---------------------------------------------------------------------------------------------------

def chunk_cues(cues):
    """Splits long sentences into on-screen chunks of at most CAPTION_CHARS, of similar length (no one-word tail),
    timed in proportion to their length."""
    import math
    out = []
    for start, end, text in cues:
        words = text.split()
        n = max(1, math.ceil(len(text) / CAPTION_CHARS))
        target = len(text) / n
        parts, cur = [], ''
        for w in words:
            nxt = f'{cur} {w}'.strip()
            if cur and (len(nxt) > CAPTION_CHARS or (len(cur) >= target and len(parts) < n - 1)):
                parts.append(cur); cur = w
            else:
                cur = nxt
        if cur: parts.append(cur)
        total = sum(len(p) for p in parts) or 1
        t = start
        for p in parts:
            d = (end - start) * len(p) / total
            out.append((round(t, 3), round(t + d, 3), p)); t += d
    return out


def ts(sec, sep='.'):
    ms = int(round(sec * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{s:02}{sep}{ms:03}'


def vtt(cues):
    return 'WEBVTT\n\n' + ''.join(f'{ts(a)} --> {ts(b)}\n{t}\n\n' for a, b, t in cues)


def srt(cues):
    return ''.join(f'{i}\n{ts(a, ",")} --> {ts(b, ",")}\n{t}\n\n' for i, (a, b, t) in enumerate(cues, 1))


def ass(cues):
    esc = lambda t: t.replace('\\', '\\\\').replace('{', '(').replace('}', ')')
    ass_ts = lambda s: f'{int(s // 3600)}:{int(s % 3600 // 60):02}:{s % 60:05.2f}'
    head = (f'[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n'
            '[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, '
            'Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
            'Style: Default,Inter,50,&H00191919,&H00191919,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,1,0,0,2,240,240,96,1\n\n'
            '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    return head + ''.join(f'Dialogue: 0,{ass_ts(a)},{ass_ts(b)},Default,,0,0,0,,{esc(t)}\n' for a, b, t in cues)


def chapters(marks, total):
    """One chapter for the opening and one per section heading (Podcasting 2.0 chapters, and YouTube's description
    chapters: first at 0:00, each at least 10 seconds)."""
    ch = [{'startTime': 0, 'title': 'Introduction'}]
    for t, kind, text in marks:
        if kind == 'heading' and t - ch[-1]['startTime'] >= 10:
            ch.append({'startTime': round(t, 2), 'title': text})
        elif kind == 'outro' and t - ch[-1]['startTime'] >= 10:
            ch.append({'startTime': round(t, 2), 'title': 'About this narration'})
    return ch if len(ch) >= 3 and total - ch[-1]['startTime'] >= 10 else ch[:1]


def clock(sec):
    sec = int(sec); h, r = divmod(sec, 3600); m, s = divmod(r, 60)
    return f'{h}:{m:02}:{s:02}' if h else f'{m}:{s:02}'


# ---- video frames ------------------------------------------------------------------------------------------------

def frames(src, marks, blocks, total, key_chart=False):
    """(start, html) slides: title card, one card per section, chart cards where the narration reaches a chart's
    published caption (studies), and an end card. Bottom 300 px stay clear for the burned-in subtitles. key_chart (the
    page-top video): when the narration reaches no caption, the study's first chart is shown from the first sentence
    after "In 30 seconds"."""
    from card import INK, INK2, INK3, LINE, SOFT, BTC_BRAND, SERIF, SANS, wordmark, shell
    label = N.KIND_LABEL[src['kind']]
    rule = f'<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>'
    top = f'<div style="position:absolute;left:120px;top:70px">{wordmark(38)}</div>'
    foot = (f'<div style="position:absolute;right:120px;top:80px;font:500 24px/1 {SANS};color:{INK3}">'
            f'AI-generated voice · {html.escape(S["domain"])}</div>')
    heads = [m for m in marks if m[1] == 'heading']
    charts = []
    if src.get('study_dir'):
        sj = json.load(open(os.path.join(ROOT, src['study_dir'], 'study.json'), encoding='utf-8'))
        charts = [c for c in sj.get('charts', []) if c.get('file') and c.get('caption') and not c.get('page_only')]
    title = next((t for _, k, t in marks if k == 'title'), src['title'])
    # A narration that opens on its hook (no title read first, audit Dec 20, 2026) shows that sentence in large words.
    lead = marks[0][2] if marks and marks[0][1] == 'para' and not any(k == 'title' for _, k, _ in marks) else ''

    def chart_card(img, caption='', small=''):
        # Founder, Dec 16, 2026: the chart filled a third of the frame. The study's chart (drawn for phones, near square)
        # now takes the full height above the subtitles, with its published caption (or the section) large beside it.
        cap = (f'<div style="position:absolute;left:1330px;right:100px;top:140px;bottom:250px;display:flex;flex-direction:column;'
               f'justify-content:center;border-left:8px solid {BTC_BRAND};padding-left:36px">'
               + (f'<div style="font:500 26px/1.2 {SANS};color:{INK3};margin-bottom:18px">{html.escape(small)}</div>' if small else '')
               + f'<div style="font:600 {54 if len(caption) <= 60 else 46}px/1.18 {SERIF};color:{INK};letter-spacing:-.01em;'
               f'text-wrap:balance">{html.escape(caption)}</div></div>') if caption else ''
        return shell(W, H, f'''{rule}{top}{foot}
<div style="position:absolute;left:100px;width:{1180 if caption else 1720}px;top:140px;bottom:250px;display:flex;align-items:center;justify-content:center">
<img src="file://{img}" style="display:block;max-width:100%;max-height:100%;height:100%;width:auto;object-fit:contain;border:1px solid {LINE};border-radius:12px;background:#fff"></div>{cap}''')

    # The page-top video keeps the study's key chart in view (founder, Dec 16, 2026): on the title card, and from the
    # first sentence after "In 30 seconds" on, beside each section heading.
    kc_img, kc_from = None, None
    if key_chart and charts:
        kfile = (sj.get('key_chart') or {}).get('file')
        kc = next((c for c in charts if c['file'] == kfile), charts[0])
        img = os.path.join(ROOT, src['study_dir'], 'outputs', kc['file'])
        if os.path.isfile(img):
            kc_img = img
            h30 = next((i for i, m in enumerate(marks) if m[1] == 'heading' and m[2].lower() == 'in 30 seconds'), None)
            kc_from = next((m[0] for m in marks[h30 + 1:] if m[1] == 'para'), None) if h30 is not None else None
    if kc_img:
        out = [(0.0, shell(W, H, f'''<div style="position:absolute;inset:0;background:#fff"></div>{rule}{top}
<div style="position:absolute;left:100px;width:760px;top:140px;bottom:250px;display:flex;flex-direction:column;justify-content:center">
 <div style="font:600 28px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(label)}</div>
 <div style="margin-top:26px;font:600 {64 if len(lead or title) <= 60 else 54 if len(lead or title) <= 110 else 44}px/1.1 {SERIF};color:{INK};letter-spacing:-.01em;text-wrap:balance">{html.escape(lead or title)}</div>
 <div style="margin-top:36px;font:400 28px/1.4 {SANS};color:{INK2}">Read by an AI-generated voice from the published text</div>
</div>
<div style="position:absolute;left:920px;right:100px;top:140px;bottom:250px;display:flex;align-items:center;justify-content:center">
<img src="file://{kc_img}" style="display:block;max-width:100%;max-height:100%;height:100%;width:auto;object-fit:contain;border:1px solid {LINE};border-radius:12px"></div>'''))]
    else:
        out = [(0.0, shell(W, H, f'''<div style="position:absolute;inset:0;background:{SOFT}"></div>{rule}{top}
<div style="position:absolute;left:120px;right:220px;top:300px">
 <div style="font:600 30px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(label)}</div>
 <div style="margin-top:30px;font:600 {84 if len(lead or title) <= 60 else 64 if len(lead or title) <= 110 else 52}px/1.1 {SERIF};color:{INK};letter-spacing:-.01em;text-wrap:balance">{html.escape(lead or title)}</div>
 <div style="margin-top:44px;font:400 32px/1.4 {SANS};color:{INK2}">Read by an AI-generated voice from the published text</div>
</div>'''))]
    for i, (t, _, text) in enumerate(heads, 1):
        if kc_img and kc_from is not None and t >= kc_from:
            out.append((t, chart_card(kc_img, text, f'Section {i} of {len(heads)}')))
            continue
        out.append((t, shell(W, H, f'''{rule}{top}{foot}
<div style="position:absolute;left:120px;right:220px;top:330px">
 <div style="font:500 28px/1 {SANS};color:{INK3}">Section {i} of {len(heads)}</div>
 <div style="margin-top:26px;font:600 76px/1.12 {SERIF};color:{INK};letter-spacing:-.01em;text-wrap:balance">{html.escape(text)}</div>
</div>''')))
    shown = 0
    for c in charts:
        hit = next((t for t, k, text in marks if k == 'para' and c['caption'] in text), None)
        img = os.path.join(ROOT, src['study_dir'], 'outputs', c['file'])
        if hit is None or not os.path.isfile(img):
            continue
        out.append((hit, chart_card(img, c['caption']))); shown += 1
    if kc_img and not shown and kc_from is not None:
        kc = next((c for c in charts if os.path.join(ROOT, src['study_dir'], 'outputs', c['file']) == kc_img), charts[0])
        out.append((kc_from, chart_card(kc_img, kc['caption'])))
    t_out = next(t for t, k, _ in marks if k == 'outro')
    url = (S['base_url'] + src['path']).replace('https://', '')
    out.append((t_out, shell(W, H, f'''<div style="position:absolute;inset:0;background:{SOFT}"></div>{rule}{top}
<div style="position:absolute;left:120px;right:220px;top:300px">
 <div style="font:600 72px/1.12 {SERIF};color:{INK}">Read the full {html.escape(label)}</div>
 <div style="margin-top:36px;font:600 40px/1.3 {SANS};color:#1f5fae;word-break:break-all">{html.escape(url)}</div>
 <div style="margin-top:40px;font:400 30px/1.45 {SANS};color:{INK2}">Narrated by an AI-generated voice. Research, not financial advice. Text and charts CC BY 4.0.</div>
</div>''')))
    out.sort(key=lambda x: x[0])
    return out


def make_video(src, marks, blocks, cues, mp3, total, out, key_chart=False):
    """Still slides with burned-in subtitles over the narration. One streamed input (ffmpeg's concat demuxer) at a low
    frame rate and a fast preset: an 18-minute study used to need one looped input per slide at 24 frames a second and
    outlived GitHub's runners (killed twice on study #1, Dec 10 and Dec 12, 2026)."""
    from card import render
    slides = frames(src, marks, blocks, total, key_chart=key_chart)
    with tempfile.TemporaryDirectory() as d:
        lst = []
        for i, (start, doc) in enumerate(slides):
            p = f's{i}.png'; render(doc, (W, H), os.path.join(d, p))
            end = slides[i + 1][0] if i + 1 < len(slides) else total
            lst += [f"file '{p}'", f'duration {max(0.5, end - start):.3f}']
        lst.append(f"file 's{len(slides) - 1}.png'")   # the concat demuxer needs the last file again for its duration
        open(os.path.join(d, 'slides.txt'), 'w', encoding='utf-8').write('\n'.join(lst) + '\n')
        open(os.path.join(d, 'subs.ass'), 'w', encoding='utf-8').write(ass(cues))
        fonts = os.path.join(ROOT, 'static', 'fonts')
        vf = f"fps={VIDEO_FPS},scale={W}:{H},format=yuv420p,setsar=1,subtitles=subs.ass:fontsdir='{fonts}'"
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'slides.txt', '-i', mp3,
               '-vf', vf, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage',
               '-crf', '28', '-r', str(VIDEO_FPS), '-g', str(VIDEO_FPS * 10), '-pix_fmt', 'yuv420p', '-threads', '2',
               '-c:a', 'aac', '-b:a', '96k', '-shortest', '-movflags', '+faststart', '-map_metadata', '-1',
               '-fflags', '+bitexact', os.path.abspath(out)]
        subprocess.run(cmd, check=True, cwd=d)


# ---- making an episode -------------------------------------------------------------------------------------------

def encode_mp3(samples, title, mp3):
    import numpy as np
    import tts
    pcm = np.clip(samples, -1, 1).astype('<f4').tobytes()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(tts.RATE), '-ac', '1', '-i', '-',
                    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', f'{MP3_KBPS}k',
                    '-map_metadata', '-1', '-fflags', '+bitexact', '-id3v2_version', '3',
                    '-metadata', f'title={title}', '-metadata', f'artist={S["name"]}', '-metadata', f'album={S["name"]}',
                    '-metadata', f'comment=Read by an AI-generated voice ({tts.NAME}) from the published text.',
                    '-metadata', f'copyright=CC BY 4.0, {S["name"]}', mp3], input=pcm, check=True)


def make(src, upload=True, video=True):
    import tts
    blocks = N.script(src)
    print(f'[{src["id"]}] narrating {N.words(blocks)} words with {tts.MODEL}, voice {tts.VOICE} ...', file=sys.stderr)
    samples, cues, marks = tts.synthesize(blocks)
    total = len(samples) / tts.RATE
    d = os.path.join(MEDIA, src['id']); os.makedirs(d, exist_ok=True)
    mp3 = os.path.join(d, 'audio.mp3')
    title = next(b['text'] for b in blocks if b['kind'] == 'title')   # a cold open (hook, finding) can come before it
    encode_mp3(samples, title, mp3)
    shown = chunk_cues(cues)
    open(os.path.join(d, 'transcript.txt'), 'w', encoding='utf-8').write(N.script_text(blocks))
    open(os.path.join(d, 'captions.vtt'), 'w', encoding='utf-8').write(vtt(shown))
    open(os.path.join(d, 'captions.srt'), 'w', encoding='utf-8').write(srt(shown))
    ch = chapters(marks, total)
    json.dump({'version': '1.2.0', 'chapters': ch}, open(os.path.join(d, 'chapters.json'), 'w', encoding='utf-8'), indent=1)
    assets = {'audio.mp3': {'bytes': os.path.getsize(mp3), 'sha256': sha256(mp3), 'type': BINARIES['audio.mp3']}}
    vinfo, vsha = None, ''
    if video:
        # The video reads only the page top (founder, Dec 13, 2026): its own, shorter narration of the same voice.
        vblocks = N.script(src, 'top')
        vsha = N.script_sha(vblocks)
        if vsha == N.script_sha(blocks):
            vsamples, vcues, vmarks, vtotal = samples, cues, marks, total
        else:
            print(f'[{src["id"]}] narrating the video\'s {N.words(vblocks)} words (page top) ...', file=sys.stderr)
            vsamples, vcues, vmarks = tts.synthesize(vblocks)
            vtotal = len(vsamples) / tts.RATE
        mp4 = os.path.join(d, 'video.mp4')
        print(f'[{src["id"]}] rendering the {vtotal / 60:.1f}-minute video ...', file=sys.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            vmp3 = mp3 if vsamples is samples else os.path.join(tmp, 'video-audio.mp3')
            if vmp3 != mp3: encode_mp3(vsamples, title, vmp3)
            make_video(src, vmarks, vblocks, chunk_cues(vcues), vmp3, vtotal, mp4, key_chart=vmp3 != mp3)
        vch = chapters(vmarks, vtotal)
        assets['video.mp4'] = {'bytes': os.path.getsize(mp4), 'sha256': sha256(mp4), 'type': BINARIES['video.mp4'],
                               'width': W, 'height': H}
        vinfo = {'cut': 'top' if vsamples is not samples else 'full', 'script_sha256': vsha,
                 'duration_s': round(vtotal, 2), 'words': N.words(vblocks),
                 'chapters': [[c['startTime'], c['title']] for c in vch]}
    ep = {'id': src['id'], 'kind': src['kind'], 'title': title, 'description': src['description'], 'source': src['path'],
          'source_file': src['file'], 'version': src.get('version'), 'date': src['date'],
          'duration_s': round(total, 2), 'words': N.words(blocks), 'script_sha256': N.script_sha(blocks),
          'voice': {'engine': tts.ENGINE, 'model': tts.MODEL, 'voice': tts.VOICE, 'lang': tts.LANG, 'speed': tts.SPEED,
                    'ai_generated': True, 'model_revision': tts.REVISION},
          'release': tag(src['id'], N.script_sha(blocks) + vsha, tts.VOICE), 'assets': assets,
          'chapters': [[c['startTime'], c['title']] for c in ch], **({'video': vinfo} if vinfo else {})}
    try:   # a feed text reworded after the newcomer read stays through a re-narration (Dec 28, 2026)
        keep = json.load(open(os.path.join(d, 'episode.json'), encoding='utf-8')).get('feed_description')
    except (OSError, ValueError):
        keep = None
    if keep:
        ep = {**{k: v for k, v in ep.items() if k != 'description'}, 'feed_description': keep, 'description': ep['description']}
    json.dump(ep, open(os.path.join(d, 'episode.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    open(os.path.join(d, 'episode.json'), 'a').write('\n')
    print(f'[{src["id"]}] podcast {clock(total)}, audio {assets["audio.mp3"]["bytes"] / 1e6:.1f} MB'
          + (f'; video {clock(vinfo["duration_s"])}, {assets["video.mp4"]["bytes"] / 1e6:.1f} MB' if video else ''), file=sys.stderr)
    if upload:
        upload_draft(ep, d)
    repoint_narrated_posts(ep)
    return ep


def package():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'distribute'))
    import package as P
    return P


def retime(text, ep, by_hand):
    """The post's length and chapter lines from the new video (outside audit R3-03, Dec 29, 2026). Nothing else in the text
    changes. A post edited by hand is left alone: check.py names what no longer fits."""
    if by_hand:
        return text
    v = ep.get('video') or {}
    text = re.sub(r'(?<=^alt = """Narrated video, )[\d:]+(?= long\.)', clock(v.get('duration_s', ep['duration_s'])), text, count=1, flags=re.M)
    P = package()
    chs = v.get('chapters', ep.get('chapters', []))
    block = P.toml_str('\n\nChapters\n' + '\n'.join(f'{clock(t)} {c}' for t, c in chs))[3:] if len(chs) >= 3 else '"""'      # as package.py
    text = re.sub(r'\n\nChapters\n(?:[\d:]+ [^\n]*\n?)+(?<=""")', lambda m: block, text, count=1)
    body, sep, _ = text.rpartition(P.GEN_MARK)
    return P.generated_text(body.splitlines()) if sep else text      # still a generated file: its mark follows its text


def keep_reading(old, new):
    """The newcomer reading is recorded per exact text. When only chapter times moved, the reading still holds: record it for the new text."""
    import tomllib
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'reader_sim'))
    import short_items as si
    path = os.path.join(ROOT, 'content', 'comprehension.json')
    texts = [(tomllib.loads(t).get('parts') or [{}])[0].get('text', '') for t in (old, new)]
    if texts[0] == texts[1] or not os.path.isfile(path):
        return
    untimed = [re.sub(r'(?m)^[\d:]+ ', '', t) for t in texts]
    was, now = (si.sha(si.post_text(t)) for t in texts)
    recs = json.load(open(path, encoding='utf-8'))
    if untimed[0] == untimed[1] and was in recs and now not in recs:
        recs[now] = {**recs[was], 'same_text_as': was}
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(recs, indent=1, ensure_ascii=False) + '\n')


def repoint_narrated_posts(ep):
    """A remade narration gets a new release name. Queued narrated YouTube posts for the same study still name the old
    release, which fails distribution/check.py on every branch (Dec 13, 2026, twice). Point them at the new one."""
    v = ep.get('assets', {}).get('video.mp4')
    m = re.match(r'(?:/research/|studies/)([^/]+)/', ep.get('source', '') or ep.get('source_file', ''))
    if not v or not m:
        return
    for post in sorted(os.path.join(ROOT, 'distribution', 'queue', q, 'post.toml')
                       for q in os.listdir(os.path.join(ROOT, 'distribution', 'queue')) if q.endswith(f'-{m.group(1)}-narrated')):
        if not os.path.exists(post):
            continue
        t = open(post, encoding='utf-8').read()
        u = re.sub(r'^release = "[^"]*"', f'release = "{ep["release"]}"', t, count=1, flags=re.M)
        u = re.sub(r'^sha256 = "[0-9a-f]{64}"', f'sha256 = "{v["sha256"]}"', u, count=1, flags=re.M)
        when = re.search(r'^scheduled = (\S+)', t, flags=re.M)
        if u != t and when and dt.datetime.fromisoformat(when[1].replace('Z', '+00:00')) > dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=7):
            u = retime(u, ep, by_hand=package().hand_edited(post))      # the same 7 days as postqueue.can_still_send
            keep_reading(t, u)
        if u != t:
            open(post, 'w', encoding='utf-8').write(u)
            print(f'repointed {os.path.relpath(post, ROOT)} to {ep["release"]}', file=sys.stderr)


# ---- GitHub releases ---------------------------------------------------------------------------------------------

RETRY_WAITS = (5, 20, 60)      # seconds


def gh(method, path, data=None, raw=None, ctype=None, host='api.github.com'):
    tok = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if not tok:
        try: tok = subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True).stdout.strip()
        except FileNotFoundError: tok = ''
    if not tok: sys.exit('GITHUB_TOKEN is needed to reach the release')
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    req = urllib.request.Request(f'https://{host}{path}', data=body, method=method, headers={
        'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28',
        **({'Content-Type': ctype or 'application/json'} if body is not None else {})})
    for wait in RETRY_WAITS + (None,):
        again = wait is not None and method in ('GET', 'PATCH')      # safe to repeat; a repeated POST could upload twice
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                txt = r.read()
                return json.loads(txt) if txt else {}
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            body_ = e.read()[:300]
            why = f'{e.code} {body_!r}'
            limited = e.code == 403 and (e.headers.get('Retry-After') or e.headers.get('x-ratelimit-remaining') == '0' or b'rate limit' in body_.lower())
            again = again and (e.code >= 500 or e.code == 429 or limited)      # GitHub also answers 403 to too many requests
        except (OSError, http.client.HTTPException, json.JSONDecodeError) as e:      # a dropped or cut-off answer
            why = f'{type(e).__name__}: {e}'
        if not again:
            raise SystemExit(f'GitHub API {method} {path}: {why}')
        print(f'GitHub API {method} {path}: {why}; trying again in {wait} s', file=sys.stderr)
        time.sleep(wait)


def find_release(t):
    """Drafts have no tag yet, so look them up by name in the release list."""
    for page in range(1, 11):
        rels = gh('GET', f'/repos/{repo()}/releases?per_page=100&page={page}') or []
        for r in rels:
            if r.get('tag_name') == t or r.get('name') == t:
                return r
        if len(rels) < 100: return None
    return None


def upload_draft(ep, d):
    t = ep['release']
    r = find_release(t)
    if r and not r['draft']:
        sys.exit(f'{t} is already published; its files are never replaced.')
    if not r:
        r = gh('POST', f'/repos/{repo()}/releases', {
            'tag_name': t, 'name': t, 'draft': True, 'target_commitish': 'main',
            'body': (f'Audio and video of "{ep["title"]}" ({S["base_url"]}{ep["source"]}). An AI-generated voice reads the published text aloud, '
                     f'word for word, and adds nothing to it. The voice is {ep["voice"]["model"]}, voice {ep["voice"]["voice"]}. '
                     f'The page, with its data and limits, is the record; this is a spoken copy of it.')})
    for a in r.get('assets', []):
        gh('DELETE', f'/repos/{repo()}/releases/assets/{a["id"]}')
    for name, meta in ep['assets'].items():
        with open(os.path.join(d, name), 'rb') as f:
            gh('POST', f'/repos/{repo()}/releases/{r["id"]}/assets?name={name}', raw=f.read(), ctype=meta['type'],
               host='uploads.github.com')
    print(f'[{ep["id"]}] uploaded to draft release {t}: {r.get("html_url", "")}', file=sys.stderr)


ZENODO_SWITCH = os.path.join(ROOT, 'distribution', 'zenodo-github.json')


def zenodo_archives_releases():
    """True while Zenodo's GitHub integration may still be switched On for this repository. Zenodo archives every
    published (non-draft) release of a repository switched On, pre-releases included (invenio-github receivers.py), so
    each media release would become a Zenodo record. Until distribution/zenodo-github.json says "off" (set by an agent
    once the founder confirms the switch is Off in Zenodo), new media releases stay drafts. Study DOIs never use
    this route: they are deposited through the Zenodo API (tools/distribute/zenodo_deposit.py)."""
    try:
        return json.load(open(ZENODO_SWITCH, encoding='utf-8')).get('repository_switch') != 'off'
    except FileNotFoundError:
        return True


def publish():
    """Run by the site deploy on main. For each merged episode: publish its draft release, check every asset's size
    and sha256 against episode.json, and list the episodes that passed in media/live.json, the only ones the feed
    and the pages use. An episode that fails is left out with a warning; it never blocks the site. While Zenodo may
    still archive this repository's releases (zenodo_archives_releases), drafts stay drafts and their episodes wait.
    When GitHub itself can't be read this fails, and the deploy stops with the last good site still up: an unread release
    is not a missing one (December 29, 2026: one dropped answer took the podcast page and feed down for seven minutes)."""
    live = []
    hold = zenodo_archives_releases()
    for ep in episodes():
        r = find_release(ep['release'])
        if not r:
            print(f'WARNING {ep["id"]}: no release {ep["release"]}; left out of the feed'); continue
        got = {a['name']: a for a in r.get('assets', [])}
        bad = [n for n, m in ep['assets'].items() if n not in got or got[n]['size'] != m['bytes']
               or (got[n].get('digest') and got[n]['digest'] != 'sha256:' + m['sha256'])]
        if bad:
            print(f'WARNING {ep["id"]}: release assets {bad} missing or not matching episode.json; left out'); continue
        if r['draft'] and hold:
            print(f'WARNING {ep["id"]}: release {ep["release"]} stays a draft until Zenodo\'s GitHub switch is Off '
                  f'(distribution/zenodo-github.json); left out of the feed'); continue
        if r['draft']:
            try:
                gh('PATCH', f'/repos/{repo()}/releases/{r["id"]}', {'draft': False, 'tag_name': ep['release'],
                                                                    'target_commitish': os.environ.get('GITHUB_SHA', 'main'),
                                                                    'make_latest': 'false'})
            except SystemExit as e:      # a new episode only: the ones already out are unaffected
                print(f'WARNING {ep["id"]}: could not publish release {ep["release"]} ({e}); left out until the next deploy'); continue
            print(f'{ep["id"]}: published release {ep["release"]}')
        live.append(ep['id'])
    os.makedirs(MEDIA, exist_ok=True)
    json.dump(sorted(live), open(LIVE, 'w'), indent=1)
    print(f'{len(live)} episode(s) live')


# ---- reading episodes (used by build.py) -------------------------------------------------------------------------

def episodes():
    """Every committed episode.json, newest first."""
    out = []
    if os.path.isdir(MEDIA):
        for name in sorted(os.listdir(MEDIA)):
            f = os.path.join(MEDIA, name, 'episode.json')
            if os.path.isfile(f):
                out.append(json.load(open(f, encoding='utf-8')))
    return sorted(out, key=lambda e: (e['date'], e['id']), reverse=True)


def live_episodes():
    """Episodes the site shows. On the deploy, only those `publish` verified; elsewhere (local builds, checks) all."""
    eps = episodes()
    if os.path.isfile(LIVE):
        ok = set(json.load(open(LIVE)))
        eps = [e for e in eps if e['id'] in ok]
    return eps


def check():
    bad, warn = [], []
    srcs = {s['id']: s for s in N.sources()}
    for ep in episodes():
        d = os.path.join(MEDIA, ep['id'])
        for f in TEXT_FILES:
            if not os.path.isfile(os.path.join(d, f)): bad.append(f'{ep["id"]}: missing {f}')
        if 'audio.mp3' not in ep.get('assets', {}): bad.append(f'{ep["id"]}: no audio.mp3 in episode.json')
        if 'video.mp4' in ep.get('assets', {}) and not (ep.get('video') or {}).get('script_sha256'):
            warn.append(f'{ep["id"]}: video made before the page-top cut (Dec 13, 2026); run make_media.py make --missing')
        if not ep.get('voice', {}).get('ai_generated'): bad.append(f'{ep["id"]}: voice must be marked ai_generated')
        src = srcs.get(ep['id'])
        if not src:
            bad.append(f'{ep["id"]}: its page is not a published study or methods note'); continue
        if N.state(src) == 'stale':
            warn.append(f'{ep["id"]}: the page text (or the video page-top cut) changed since this narration was made; run make_media.py make --missing')
        for w in N.audio_warnings(N.script(src)): warn.append(f'{ep["id"]}: spoken form: {w}')   # audit Dec 20, 2026 (WARN)
        tr = open(os.path.join(d, 'transcript.txt'), encoding='utf-8').read()
        if 'AI-generated voice' not in tr: bad.append(f'{ep["id"]}: transcript lacks the spoken AI-voice disclosure')
    for s in srcs.values():
        if not os.path.isfile(os.path.join(MEDIA, s['id'], 'episode.json')):
            warn.append(f'{s["id"]}: no narration yet (make_media.py make {s["id"]})')
    for w in warn: print('note:', w)
    print('Media check passed' if not bad else 'Media check FAILED:\n  ' + '\n  '.join(bad))
    return not bad


def cover(out):
    """Podcast cover: 3000x3000, RGB (Apple Podcasts: 1400 to 3000 px square, JPEG or PNG). Same type and colours as the
    site card; orange only in the wordmark and the thin top rule."""
    from card import INK, INK2, LINE, SOFT, BTC_BRAND, SERIF, SANS, wordmark, shell, render
    s = 3000
    blocks = ''.join(f'<rect x="{i * 150}" y="0" width="110" height="110" rx="14" fill="{LINE}"/>'
                     + (f'<line x1="{i * 150 + 110}" y1="55" x2="{i * 150 + 150}" y2="55" stroke="{LINE}" stroke-width="6"/>' if i < 4 else '')
                     for i in range(5))
    doc = shell(s, s, f'''<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;right:0;height:36px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:260px;top:420px">{wordmark(196)}</div>
<div style="position:absolute;left:260px;right:300px;top:900px;font:600 230px/1.08 {SERIF};color:{INK};letter-spacing:-.012em">
Research on Bitcoin as an economic system, read aloud</div>
<div style="position:absolute;left:260px;bottom:330px;font:500 96px/1.2 {SANS};color:{INK2}">Narrated by an AI voice</div>
<svg style="position:absolute;left:260px;bottom:540px" width="710" height="110" viewBox="0 0 710 110" aria-hidden="true">{blocks}</svg>''')
    with tempfile.TemporaryDirectory() as d:
        png = os.path.join(d, 'cover.png'); render(doc, (s, s), png)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', png, '-q:v', '3', '-pix_fmt', 'yuvj444p',
                        '-map_metadata', '-1', os.path.abspath(out)], check=True)
    print(f'wrote {out} ({os.path.getsize(out) / 1e3:.0f} KB)')


HOLD = os.path.join(ROOT, 'distribution', 'media-hold.json')


def held():
    """Slugs whose narration is paused, with the reason: {"slug": "why"} in distribution/media-hold.json. A held page is
    never narrated (no compute spent on text that is about to change); remove the entry to release it."""
    try:
        return json.load(open(HOLD, encoding='utf-8')).get('slugs', {})
    except FileNotFoundError:
        return {}


def pending():
    """Sources whose media are missing or stale, or whose committed episode.json names a release that doesn't exist
    (checked only when a GitHub token is available). Held pages (distribution/media-hold.json) are left out."""
    out, online = [], bool(os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN'))
    hold = held()
    for s in N.sources():
        if s['slug'] in hold:
            continue
        st = N.state(s)
        if st == 'current' and online and not find_release(N.episode(s)['release']):
            st = 'unreleased'
        if st != 'current':
            out.append((st, s))
    return out


def changed_only(items, ref):
    """Keeps the sources whose page or study folder differs between `ref` and HEAD: a pull request narrates only what it
    changes, so another page's stale narration never holds it up (the main-branch run catches up on those)."""
    files = subprocess.run(['git', 'diff', '--name-only', f'{ref}...HEAD'], cwd=ROOT, capture_output=True, text=True,
                           check=True).stdout.split()
    def touched(s):
        dirs = [s.get('study_dir')] if s.get('study_dir') else []
        return any(f == s['file'] or any(f.startswith(x.rstrip('/') + '/') for x in dirs) for f in files)
    def on_base(s):
        return subprocess.run(['git', 'cat-file', '-e', f'{ref}:{s["file"]}'], cwd=ROOT, capture_output=True).returncode == 0
    def frozen_release(s):
        # Founder, Dec 21, 2026: a study's podcast and narrated video are ready when its page goes live. A release pull
        # request therefore narrates its new page once the study package is SIGNED, because signing is the last step
        # and fixes the text (Dec 16 rule: nothing is narrated before the text is final, so nothing is paid for twice).
        # The audio and video wait in a draft release; the merge publishes them in the same deploy as the page.
        return os.path.isfile(os.path.join(ROOT, s.get('study_dir') or '.', 'SHA256SUMS.sig'))
    return [(st, s) for st, s in items if touched(s) and (on_base(s) or frozen_release(s))]


def ready(slugs):
    """Release gate: True when every named study has current narration whose draft (or public) release holds the files.
    Needs GITHUB_TOKEN for the release lookup. Used by the release-day run before it merges a release pull request."""
    ok, hold = True, held()
    by = {s['slug']: s for s in N.sources()}
    for slug in slugs:
        s = by.get(slug)
        if not s: print(f'{slug}: not a published page on this branch'); ok = False; continue
        if slug in hold: print(f'{slug}: narration is on hold ({hold[slug]})'); ok = False; continue
        st = N.state(s)
        if st != 'current': print(f'{slug}: narration {st}'); ok = False; continue
        ep = N.episode(s)
        r = find_release(ep['release'])
        if not r: print(f'{slug}: release {ep["release"]} not found'); ok = False; continue
        got = {a['name']: a['size'] for a in r.get('assets', [])}
        bad = [n for n, m in ep['assets'].items() if got.get(n) != m['bytes']]
        if bad: print(f'{slug}: release assets {bad} missing or not matching episode.json'); ok = False; continue
        print(f'{slug}: narration current, release {ep["release"]} ({"draft" if r["draft"] else "public"})')
    return ok


def main(argv):
    ap = argparse.ArgumentParser(description='One narration, every audio and video asset.')
    ap.add_argument('cmd', choices=['list', 'make', 'pending', 'ready', 'publish', 'check', 'cover'])
    ap.add_argument('args', nargs='*')
    ap.add_argument('--missing', action='store_true')
    ap.add_argument('--no-upload', action='store_true')
    ap.add_argument('--no-video', action='store_true')
    ap.add_argument('--changed-since', metavar='REF', help='with pending or make --missing: only pages changed since REF')
    a = ap.parse_args(argv)
    todo = lambda: changed_only(pending(), a.changed_since) if a.changed_since else pending()
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'cards'))
    if a.cmd == 'list':
        N.main(['list'])
    elif a.cmd == 'make':
        srcs = [s for _, s in todo()] if a.missing else [N.find(x) for x in a.args]
        if not srcs: print('Nothing to make: every published page has current media.')
        for s in srcs:
            make(s, upload=not a.no_upload, video=not a.no_video)
    elif a.cmd == 'pending':
        for st, s in todo():
            print(f'{st:10} {s["id"]}')
    elif a.cmd == 'ready':
        return 0 if ready(a.args) else 1
    elif a.cmd == 'publish':
        publish()
    elif a.cmd == 'check':
        return 0 if check() else 1
    elif a.cmd == 'cover':
        cover(a.args[0] if a.args else os.path.join(ROOT, 'static', 'podcast', 'cover.jpg'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
