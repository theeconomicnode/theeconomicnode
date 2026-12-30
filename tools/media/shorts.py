#!/usr/bin/env python3
"""
shorts.py: narrated vertical YouTube Shorts of a published study, each one complete idea, from the canonical package.

  python3 tools/media/shorts.py plan studies/<slug>             print the study's script or scripts and their estimated length
  python3 tools/media/shorts.py make studies/<slug> OUT_DIR     render OUT_DIR/short-<angle>.mp4 (+ .json) for each Short the study has

The two angles (founder decision, December 10, 2026). package.py queues the finding; the limits Short is opt-in since
December 30, 2026 (limits_short = true in distribution/media/<slug>.toml):
  finding   the study's plain line (studies.json `plain`) in large words, the finding sentence and what it doesn't show,
            over the study's key chart (Dec 20, 2026; before a study has a plain line: question, short answer, result type)
  limits    "The limits": the study's own limitations, in its own words, and its strongest
            alternative explanation (study.json counterargument) when it fits

Every spoken and written line is a published sentence: a study.json field that the page mirrors (question,
short_answer, finding_type, limitations, does_not_show), the study's plain line as shown on the Research page, or, for a study that sets [[shorts]] in distribution/media/<slug>.toml (study.json "shorts" in older packages), sentences that appear word for
word in the published page (narration.py's extract). Nothing is summarised or reworded, so a Short can't claim more than
the study. The voice is the podcast's (Phonon, tools/media/tts.py): AI-generated, disclosed on screen for the whole Short,
in the spoken closing line, in the description, and to YouTube (containsSyntheticMedia).

Optional study.json override, to pick the published sentences that carry a finding or a surprise best:
  "shorts": [{"angle": "finding", "lines": ["<sentence from the page>", ...]},
             {"angle": "limits",  "lines": ["<sentence from the page>", ...]}]

The picture changes with every spoken line (founder, December 29, 2026; before that one still frame was held for
the whole narration, and test viewers swiped away from it): the large words become the line being spoken, a row of
step marks moves on, and the chart stays in place underneath. A Short with no chart sets the words larger, mid-screen.
Optional, for the finding Short, in the same [[shorts]] block:
  focus = [[], [0.0, 0.22, 1.0, 0.56], []]
one entry per spoken line, [] for none or [left, top, right, bottom] as shares of the chart picture. While that line
is spoken the rest of the chart is dimmed and the named part is framed, so the eye goes where the words are. It adds
no words and changes no figure; the chart is the published one.

Shorts are YouTube only (package.py queues them), so they never count against the social posting caps. A script whose
estimated reading time is over TARGET_S is refused, not cut: pick shorter published sentences in "shorts".
"""
import html, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import narration as N  # noqa: E402

ROOT, S = N.ROOT, N.S
W, H, FPS = 1080, 1920, 30
# Vertical layout bands, in pixels from the top of the 1920 frame. Words and chart end at CONTENT_BOTTOM; the burned-in
# captions sit in the band below it (two lines of 58 px, bottom edge at H - CAPTION_MARGIN_V), so a caption never covers
# a chart's notes or source line. Below the caption band the apps draw their own title and buttons.
CONTENT_BOTTOM = 1320
CAPTION_MARGIN_V = 400
TARGET_S = 58          # estimated from words; YouTube treats vertical videos up to 3 minutes as Shorts
TARGET_S_HOOK = 40     # studies with a published hook (study.json `hook`): video/audio audit Dec 20, 2026
HARD_MAX_S = 90        # measured after synthesis
MAX_STATIC_S = 10      # pacing check (founder, Dec 28, 2026): no picture on screen unchanged for more than about 10 s. Captions changing do not count.
WPS = 2.6              # about 155 words a minute, the narration's pace
RESULT = {'confirmed': 'Confirmed', 'confirmed-narrower': 'Confirmed, narrower than first stated', 'null': 'Null result',
          'inconclusive': 'Inconclusive'}
# 'The limits', not 'What this study does not establish' (Dec 28, 2026): before a question title the old heading read as
# if the study had found no answer (critical in the outside post review).
ANGLES = {'finding': 'The finding', 'limits': 'The limits'}
OUTRO = 'Read by an AI-generated voice from the published study. The full study, its data and its limitations are at theeconomicnode.com.'
OUTRO_HOOK = 'Read by an AI-generated voice from the published study. The full study is at theeconomicnode.com.'
BUT_WHAT = "But what don't we know?"   # fixed connector of the limits Short for a study with a hook; the disclosure is the label and the end line, never the opening


def load(study_dir):
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'distribute'))
    import postqueue as Q   # the shorts block lives in distribution/media/<slug>.toml since Dec 19, 2026
    with open(os.path.join(study_dir, 'study.json'), encoding='utf-8') as fh:
        sj = Q.with_media(json.load(fh))
    page = os.path.join(study_dir, 'index.html')
    text = ' '.join(t for _, t in N.extract(open(page, encoding='utf-8').read())) if os.path.isfile(page) else ''
    return sj, text


plain_line = N.plain_line   # kept as a module name: tests patch it


def seconds(lines, outro=OUTRO):
    return sum(len(l.split()) for l in lines + [outro]) / WPS + 1.5 + 0.6 * len(lines)


def static_spans(lines, outro):
    """Pacing check: seconds each unchanged picture stays on screen, estimated from the words. Since December 29, 2026
    (founder, "Build all three YouTube fixes") the picture changes with every spoken line: the large words become that
    line, a step marker moves on, and the chart can light up the part the line is about (frame(step=...)). So each
    line is its own span; burned-in captions change too but are not counted as a visual change. Returns [(label, seconds)]."""
    spans = [(f'line {i + 1}', round(len(l.split()) / WPS + 0.6 + (1.5 if i == 0 else 0), 1)) for i, l in enumerate(lines)]
    return spans + [('end card', round(len(outro.split()) / WPS + 0.6, 1))]


def pacing_warnings(sc):
    return [f'{lbl}: about {s:.0f} s with no visual change (over {MAX_STATIC_S} s)'
            for lbl, s in static_spans([x for x, _ in sc['lines']], sc.get('outro', OUTRO)) if s > MAX_STATIC_S]


def angles_of(slug):
    """The Shorts this study has: the finding, and the limits only when its media file asks (postqueue.limits_short)."""
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'distribute'))
    import postqueue as Q
    return ('finding', 'limits') if Q.limits_short(slug) else ('finding',)


def scripts(sj, page_text, angles=tuple(ANGLES)):
    """{angle: {'heading', 'lines': [(text, support)], 'chart'}} for the angles asked for (both by default). Raises SystemExit with the reason
    when a line is not published text or a script runs too long."""
    out = {}
    custom = {c.get('angle'): c for c in sj.get('shorts') or []}
    unknown = set(custom) - set(ANGLES)
    if unknown:
        sys.exit(f'shorts (distribution/media/<slug>.toml): unknown angle(s) {", ".join(sorted(unknown))}; use {", ".join(ANGLES)}')
    chart = sj.get('key_chart') or next((c for c in sj.get('charts', []) if c.get('file') and not c.get('page_only')), None)
    hook = (sj.get('hook') or '').strip()
    v2 = bool(hook and page_text and hook in page_text)   # video/audio audit Dec 20, 2026 (rules 1 to 4); other studies keep the older Shorts
    outro, target = (OUTRO_HOOK, TARGET_S_HOOK) if v2 else (OUTRO, TARGET_S)
    for angle in angles:
        if angle in custom:
            lines = []
            for i, l in enumerate(custom[angle].get('lines') or []):
                if l not in page_text:
                    sys.exit(f'study.json shorts[{angle}] line {i + 1} is not word for word on the published page: "{l[:70]}..."')
                lines.append((l, f'published page: \'{l}\''))
            if not lines:
                sys.exit(f'study.json shorts[{angle}]: no lines')
        elif angle == 'finding':
            ans = sj.get('finding_sentence') or sj['short_answer']
            if sj.get('finding_sentence') and page_text and ans not in page_text:
                sys.exit(f'study.json finding_sentence is not word for word on the published page: "{ans[:70]}..."')
            # Founder, Dec 20, 2026 (social voice audit, PLAYBOOK 12b "Shorts"): the first three seconds decide. Simulated
            # viewers left a Short that opened on the formal research question (4 of 36 still watching after second 3) and
            # stayed when it opened on a plain sentence in large words (32 of 36). So: the study's plain line first (studies.json
            # `plain`, shown on the Research page), then the finding sentence, then what it doesn't show.
            fs = f'study.json {"finding_sentence" if sj.get("finding_sentence") else "short_answer"}: \'{ans}\''
            plain, dns = plain_line(sj.get('slug')), (sj.get('does_not_show') or '').strip()
            if v2:   # comparison first (3 s: 43 of 48 newcomers still watching, against 18 for the plain line), then the finding and the limit
                lines = [(hook, f'study.json hook (on the page): \'{hook}\''), (ans, fs)]
                if dns and dns in page_text:
                    lines.append((f"What it doesn't show: {dns}", f'study.json does_not_show (on the page): \'{dns}\''))
                else:   # one limit always rides along: the study's first limitation, when it fits the length
                    l0 = next(iter(sj.get('limitations') or []), '')
                    if l0 and l0 in page_text and seconds([x for x, _ in lines] + [l0], outro) <= target:
                        lines.append((f"What it doesn't show: {l0}", f'study.json limitations[0]: \'{l0}\''))
            elif plain:
                lines = [(plain, f'studies.json plain: \'{plain}\''), (ans, fs)]
            else:   # no plain line yet: the older opening
                lines = [(sj['question'], f'study.json question: \'{sj["question"]}\''), (f'Short answer: {ans}', fs)]
            if v2:
                pass   # the limit is already in (never a "Result:" line: named as fine print or a trip by 15 readers)
            elif dns and (not page_text or dns in page_text):
                lines.append((f"What it doesn't show: {dns}", f'study.json does_not_show (on the page): \'{dns}\''))
            else:
                lines.append((f'Result: {RESULT.get(sj["finding_type"], sj["finding_type"])}.', f'study.json finding_type: \'{sj["finding_type"]}\''))
        elif v2:   # comparison, "But what don't we know?", ONE limit (21 of 24 stayed, against 3 for the verbatim list)
            dns = (sj.get('does_not_show') or '').strip()
            one = dns if dns and dns in page_text else next((l for l in sj.get('limitations') or [] if l in page_text), '')
            if not one:
                sys.exit('study.json has no does_not_show or published limitation: the "limits" Short needs one')
            lines = [(hook, f'study.json hook (on the page): \'{hook}\''), (BUT_WHAT, 'fixed connector'),
                     (one, "study.json does_not_show (on the page)" if one == dns else 'study.json limitations[0]')]
        else:
            lims = sj.get('limitations') or []
            if not lims:
                sys.exit('study.json has no limitations: the "limits" Short needs them')
            lines = []
            for i, l in enumerate(lims):    # as many of the study's limitations, in order, as fit the length
                if lines and seconds([x for x, _ in lines] + [l]) > TARGET_S:
                    break
                lines.append((l, f'study.json limitations[{i}]: \'{l}\''))
            ca = sj.get('counterargument')
            if ca and (not page_text or ca in page_text) and seconds([x for x, _ in lines] + [ca]) <= TARGET_S:
                lines.append((f'The strongest alternative explanation: {ca}', f'study.json counterargument (on the page): \'{ca}\''))
        est = seconds([x for x, _ in lines], outro)
        if est > target:
            sys.exit(f'{angle} Short: about {est:.0f} s, over {target} s. Choose shorter published sentences in distribution/media/<slug>.toml [[shorts]].')
        bad = N.forbidden(' '.join(x for x, _ in lines))
        if bad:
            sys.exit(f'{angle} Short refused: ' + '; '.join(bad))
        shown = chart
        want = (custom.get(angle) or {}).get('chart')   # [[shorts]] chart = "<file>": another of the study's published charts, when the chosen lines are about that one
        if want:
            shown = next((c for c in sj.get('charts', []) if c.get('file') == want and not c.get('page_only')), None)
            if not shown:
                sys.exit(f'{angle} Short: chart "{want}" is not one of the study\'s shareable charts (study.json charts).')
        focus = (custom.get(angle) or {}).get('focus') or []
        # [[shorts]] focus = one entry per line: [] for none, or [left, top, right, bottom] as shares (0 to 1) of the
        # chart picture. While that line is spoken the rest of the chart is dimmed, so the eye goes where the words are.
        if focus:
            if len(focus) != len(lines):
                sys.exit(f'{angle} Short: focus needs one entry per spoken line ({len(lines)}), got {len(focus)}; use [] for a line with no highlight.')
            for i, b in enumerate(focus):
                if b and not (len(b) == 4 and all(isinstance(v, (int, float)) for v in b) and 0 <= b[0] < b[2] <= 1 and 0 <= b[1] < b[3] <= 1):
                    sys.exit(f'{angle} Short: focus {i + 1} must be [] or [left, top, right, bottom] with shares from 0 to 1, left < right and top < bottom.')
        out[angle] = {'heading': ANGLES[angle], 'lines': lines, 'chart': shown,   # both Shorts show the study's chart since Dec 28, 2026 (no text-only frames)
                      'focus': [list(b) for b in focus],
                      'estimate_s': round(est, 1), 'outro': outro,
                      'opens_plain': (angle == 'finding' and angle not in custom and lines[0][1].startswith('studies.json plain')) or (v2 and angle not in custom)
                                     or (v2 and angle in custom and lines[0][0] == hook)}   # chosen lines that open on the page's comparison get the same large first words
    return out


def picture_ratio(path):
    """Width over height of a chart file (SVG viewBox or width/height, PNG header), or None when it cannot be read."""
    try:
        head = open(path, 'rb').read(4096)
        if head[:8] == b'\x89PNG\r\n\x1a\n':
            w, h = int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
        else:
            t = head.decode('utf-8', 'ignore')
            m = re.search(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', t)
            if not m:
                mw, mh = re.search(r'<svg[^>]*\swidth="([\d.]+)', t), re.search(r'<svg[^>]*\sheight="([\d.]+)', t)
                m = None if not (mw and mh) else type('M', (), {'group': lambda self, i: (mw.group(1), mh.group(1))[i - 1]})()
            w, h = (float(m.group(1)), float(m.group(2))) if m else (0, 0)
        return w / h if w > 0 and h > 0 else None
    except (OSError, ValueError):
        return None


def frame(sj, study_dir, sc, end=False, step=None):
    """One picture of the Short. step=None is the single older frame; step=i is the picture shown while line i is
    spoken (render_short draws one per line), so the screen changes when the voice moves to the next point."""
    from card import INK, INK2, INK3, LINE, SOFT, BTC_BRAND, SERIF, SANS, wordmark, shell
    rule = f'<div style="position:absolute;left:0;top:0;right:0;height:12px;background:{BTC_BRAND}"></div>'
    top = (f'<div style="position:absolute;left:72px;top:96px">{wordmark(40)}</div>'
           f'<div style="position:absolute;left:72px;top:160px;font:500 26px/1 {SANS};color:{INK3}">AI-generated voice · published text</div>')
    if end:
        url = f'{S["domain"]}/research/{sj["slug"]}/'
        return shell(W, H, f'''<div style="position:absolute;inset:0;background:{SOFT}"></div>{rule}{top}
<div style="position:absolute;left:72px;right:72px;top:640px">
 <div style="font:600 70px/1.12 {SERIF};color:{INK}">Read the study, its data and its limitations</div>
 <div style="margin-top:44px;font:600 40px/1.3 {SANS};color:#1f5fae;word-break:break-all">{html.escape(url)}</div>
 <div style="margin-top:44px;font:400 30px/1.4 {SANS};color:{INK2}">Research, not financial advice. Text and charts CC BY 4.0.</div>
</div>''')
    chart = ''
    if sc['chart']:
        img = os.path.join(study_dir, 'outputs', sc['chart']['file'])
        if os.path.isfile(img):
            # The chart sits right under the words and ends above the caption band (founder, Dec 26, 2026: a caption
            # covered the chart's source line, and a fixed chart position left an empty gap under a short headline).
            box = (sc.get('focus') or [None] * (step + 1))[step] if step is not None else None
            if any(sc.get('focus') or []) and step is not None and picture_ratio(img):
                chart = 'FOCUS'   # drawn below, once the height the words take is known
            else:
                chart = (f'<div style="flex:1;min-height:0;margin-top:44px;display:flex;justify-content:center;align-items:flex-start">'
                         f'<img src="file://{os.path.abspath(img)}" style="width:100%;max-height:100%;'
                         f'object-fit:contain;object-position:top center"></div>')
    # The big words are the first spoken line when the Short opens on the plain line (Dec 20, 2026), else the title.
    first = sc['lines'][0][0] if sc.get('opens_plain') else ''
    big = first or sj['title']
    pick = lambda t: 58 if len(t) <= 90 else 50 if len(t) <= 140 else 44
    size, hold, dots = pick(big), '', ''
    plain_open = bool(first)
    if step is not None:
        texts = [x for x, _ in sc['lines']]
        big = texts[step]                              # the line being spoken, in the large words
        # One size and one height for every step (set by the longest line), so the chart under the words never jumps.
        # With no chart the words are the picture, so they are set larger.
        longest = max(texts, key=len)
        size = pick(longest) if chart else (84 if len(longest) <= 90 else 70 if len(longest) <= 150 else 60)
        rows = -(-len(longest) * size * 0.5 // (W - 144))
        hold = f'min-height:{int(rows * size * 1.12)}px;'
        dots = ('<div style="margin-top:26px;display:flex;gap:12px">' + ''.join(
            f'<div style="width:{56 if i == step else 20}px;height:10px;border-radius:5px;background:{BTC_BRAND if i <= step else LINE}"></div>'
            for i in range(len(texts))) + '</div>')
        first = big if plain_open else ''              # a Short that opens on the title's heading keeps that small heading on every step
    if chart == 'FOCUS':
        # The same chart box on every step, sized from the picture's own shape so that it fills the width or the
        # room left above the caption band, whichever is smaller (a tall chart never runs into the captions), and
        # so the shares of the focus box land on the chart itself. Four dim panels leave the box clear.
        img = os.path.join(study_dir, 'outputs', sc['chart']['file'])
        ratio = picture_ratio(img)
        room = CONTENT_BOTTOM - 260 - (0 if first else 36) - 22 - int(rows * size * 1.12) - 36 - 44 - 42   # 42: the article link under the chart
        cw = int(min(W - 80, room * ratio))
        box = sc['focus'][step]
        over = ''
        if box:
            l, t, r, b = (f'{v * 100:.2f}%' for v in box)
            dim = 'position:absolute;background:rgba(255,255,255,.72)'
            over = (f'<div style="{dim};left:0;top:0;right:0;height:{t}"></div><div style="{dim};left:0;top:{b};right:0;bottom:0"></div>'
                    f'<div style="{dim};left:0;top:{t};width:{l};height:calc({b} - {t})"></div>'
                    f'<div style="{dim};left:{r};top:{t};right:0;height:calc({b} - {t})"></div>'
                    f'<div style="position:absolute;left:{l};top:{t};width:calc({r} - {l});height:calc({b} - {t});'
                    f'box-sizing:border-box;border:5px solid {BTC_BRAND};border-radius:10px"></div>')
        chart = (f'<div style="flex:1;min-height:0;margin-top:44px;display:flex;justify-content:center;align-items:flex-start">'
                 f'<div style="position:relative;width:{cw}px;height:{int(cw / ratio)}px;line-height:0">'
                 f'<img src="file://{os.path.abspath(img)}" style="display:block;width:100%;height:100%">{over}</div></div>')
    # Article address bottom left of every frame that carries the chart (founder, Dec 24, 2026: the grey line is a link)
    link = ''
    if chart and not end:
        import card as _card
        link = (f'<div style="flex:none;padding:14px 32px 0;font:500 28px/1 {SANS};color:{INK3}">'
                f'{html.escape(_card.article_link(S["domain"] + "/research/" + sj["slug"] + "/"))}</div>')
    mid = ';justify-content:center' if step is not None and not chart else ''   # no chart: the words sit mid-screen, not over a blank page
    head = '' if first else (f'<div style="font:600 30px/1.2 {SANS};letter-spacing:.06em;text-transform:uppercase;color:{INK2}">'
                             f'{html.escape(sc["heading"])}</div>')
    return shell(W, H, f'''<div style="position:absolute;inset:0;background:#fff"></div>{rule}{top}
<div style="position:absolute;left:40px;right:40px;top:{240 if first else 260}px;bottom:{H - CONTENT_BOTTOM}px;display:flex;flex-direction:column{mid}">
 <div style="padding:0 32px">{head}
 <div style="margin-top:22px;{hold}font:600 {size}px/1.12 {SERIF};color:{INK};letter-spacing:-.01em;text-wrap:balance">{html.escape(big)}</div>{dots}</div>
{chart}{link}</div>''')


def ass(cues):
    esc = lambda t: t.replace('\\', '\\\\').replace('{', '(').replace('}', ')')
    t = lambda s: f'{int(s // 3600)}:{int(s % 3600 // 60):02}:{s % 60:05.2f}'
    head = (f'[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n'
            '[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, '
            'Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
            f'Style: Default,Inter,58,&H00191919,&H00191919,&H00F2F5F6,&H00F2F5F6,1,0,0,0,100,100,0,0,3,18,0,2,80,150,{CAPTION_MARGIN_V},1\n\n'
            '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    return head + ''.join(f'Dialogue: 0,{t(a)},{t(b)},Default,,0,0,0,,{esc(x)}\n' for a, b, x in cues)


def render_short(sj, study_dir, angle, sc, out):
    import numpy as np
    import tts
    from card import render
    import make_media
    make_media.CAPTION_CHARS = 56   # two short lines on a vertical screen
    blocks = ([{'kind': 'para', 'text': x} for x, _ in sc['lines']] + [{'kind': 'outro', 'text': sc.get('outro', OUTRO)}])
    samples, cues, marks = tts.synthesize(blocks)
    total = len(samples) / tts.RATE
    if total > HARD_MAX_S:
        sys.exit(f'{angle} Short: {total:.0f} s after narration, over {HARD_MAX_S} s')
    t_out = next(t for t, k, _ in marks if k == 'outro')
    with tempfile.TemporaryDirectory() as d:
        # One picture per spoken line (founder, Dec 29, 2026): test viewers swiped away from a screen that stayed the
        # same while the voice read. Each picture holds from its line's first word to the next line's first word.
        starts = [t for t, k, _ in marks if k == 'para'] + [t_out]
        if len(starts) != len(sc['lines']) + 1:
            sys.exit(f'{angle} Short: {len(starts) - 1} spoken blocks for {len(sc["lines"])} lines; the pictures cannot be timed to the voice')
        stills = []
        for i in range(len(sc['lines'])):
            png = os.path.join(d, f's{i}.png')
            render(frame(sj, study_dir, sc, step=i), (W, H), png)
            stills.append((png, (starts[i + 1] - starts[i]) if i else starts[1]))
        end_png = os.path.join(d, 'b.png')
        render(frame(sj, study_dir, sc, end=True), (W, H), end_png)
        stills.append((end_png, max(1.0, total - t_out)))
        open(os.path.join(d, 'subs.ass'), 'w', encoding='utf-8').write(ass(make_media.chunk_cues(cues[:-1])))  # the outro shows as the end card
        wav = os.path.join(d, 'a.wav')
        pcm = np.clip(samples, -1, 1).astype('<f4').tobytes()
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(tts.RATE), '-ac', '1', '-i', '-',
                        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', wav], input=pcm, check=True)
        fonts = os.path.join(ROOT, 'static', 'fonts')
        n = len(stills)
        filt = (''.join(f'[{i}:v]scale={W}:{H},format=yuv420p,setsar=1[s{i}];' for i in range(n))
                + ''.join(f'[s{i}]' for i in range(n)) + f"concat=n={n}:v=1:a=0[cat];[cat]subtitles=subs.ass:fontsdir='{fonts}'[v]")
        ins = [a for png, dur in stills for a in ('-loop', '1', '-framerate', str(FPS), '-t', f'{dur:.3f}', '-i', png)]
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins,
                        '-i', wav, '-filter_complex', filt, '-map', '[v]', '-map', f'{n}:a', '-c:v', 'libx264', '-preset', 'medium',
                        '-tune', 'stillimage', '-crf', '26', '-r', str(FPS), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k',
                        '-shortest', '-movflags', '+faststart', '-map_metadata', '-1', '-fflags', '+bitexact', os.path.abspath(out)],
                       check=True, cwd=d)
    meta = {'angle': angle, 'heading': sc['heading'], 'lines': [x for x, _ in sc['lines']],
            'claims': [{'claim': x, 'support': s} for x, s in sc['lines']], 'duration_s': round(total, 2),
            'pictures': len(stills),
            'voice': {'engine': tts.ENGINE, 'model': tts.MODEL, 'voice': tts.VOICE, 'ai_generated': True}}
    json.dump(meta, open(out[:-4] + '.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(f'[{sj["slug"]}] {angle} Short: {total:.0f} s, {os.path.getsize(out) / 1e6:.1f} MB', file=sys.stderr)
    return meta


def make(study_dir, out_dir):
    """Renders the finding Short, and the limits Short when the study asks for it (limits_short). Returns {angle: (mp4 path, meta)}."""
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'cards'))
    sj, page = load(study_dir)
    os.makedirs(out_dir, exist_ok=True)
    return {a: (os.path.join(out_dir, f'short-{a}.mp4'), render_short(sj, study_dir, a, sc, os.path.join(out_dir, f'short-{a}.mp4')))
            for a, sc in scripts(sj, page, angles_of(sj['slug'])).items()}


def main(argv):
    if len(argv) < 2 or argv[0] not in ('plan', 'make') or (argv[0] == 'make' and len(argv) != 3):
        sys.exit(__doc__)
    sj, page = load(argv[1])
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'cards'))
    if argv[0] == 'plan':
        for a, sc in scripts(sj, page, angles_of(sj['slug'])).items():
            print(f'## {sc["heading"]} (about {sc["estimate_s"]:.0f} s)')
            for x, s in sc['lines']:
                print(f'- {x}\n    support: {s}')
            print(f'- {sc.get("outro", OUTRO)}')
            for w in pacing_warnings(sc):
                print(f'  WARN pacing: {w}')
            print()
        return 0
    make(argv[1], argv[2])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
