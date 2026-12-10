"""
tts.py: reads a narration aloud with Kokoro, a free, open-weight text-to-speech model, on the CPU (no paid service).

Model: Kokoro-82M v1.0 (weights Apache 2.0, hexgrad), as the ONNX export published with kokoro-onnx (MIT). The files
are downloaded once from that project's GitHub release, checked against the sha256 sums below, and cached in
$MEDIA_MODEL_DIR (default ~/.cache/theeconomicnode/kokoro). kokoro-onnx turns text into phonemes with espeak-ng (GPL),
run as a separate tool; the audio it helps produce is ours to license (CC BY 4.0 like the text).

One voice for every episode, so listeners hear one consistent, plainly synthetic narrator. Changing VOICE or the model
changes every future episode, not published ones (their episode.json records what made them).
"""
import hashlib, os, sys, urllib.request

ENGINE = 'kokoro-onnx 0.6.1'
VOICE, LANG, SPEED = 'am_michael', 'en-us', 1.0   # male narrator (founder choice, December 10, 2026)
RATE = 24000
RELEASE = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
FILES = {'kokoro-v1.0.onnx': '7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5',
         'voices-v1.0.bin': 'bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d'}
MODEL = 'Kokoro-82M v1.0 (kokoro-v1.0.onnx)'

# Silence, in seconds, after each kind of block, and between sentences inside a block.
PAUSE = {'intro': 0.9, 'title': 1.1, 'heading': 0.8, 'para': 0.65, 'outro': 0.5}
BEFORE_HEADING = 0.5
SENTENCE_GAP = 0.32


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def model_dir():
    d = os.environ.get('MEDIA_MODEL_DIR') or os.path.join(os.path.expanduser('~'), '.cache', 'theeconomicnode', 'kokoro')
    os.makedirs(d, exist_ok=True)
    for name, want in FILES.items():
        p = os.path.join(d, name)
        if os.path.isfile(p) and sha256(p) == want:
            continue
        print(f'downloading {name} ...', file=sys.stderr)
        urllib.request.urlretrieve(RELEASE + name, p + '.part')
        got = sha256(p + '.part')
        if got != want:
            os.remove(p + '.part')
            sys.exit(f'{name}: sha256 {got} does not match the pinned {want}; refusing to use it')
        os.replace(p + '.part', p)
    return d


def synthesize(blocks):
    """Reads the narration blocks. Returns (samples: float32 numpy array at RATE Hz, cues, marks):
    cues  = [(start_s, end_s, written sentence)] for subtitles;
    marks = [(start_s, kind, written text)], one per block, for chapters and video slides."""
    import numpy as np
    from kokoro_onnx import Kokoro
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from narration import speak, split_sentences
    d = model_dir()
    k = Kokoro(os.path.join(d, 'kokoro-v1.0.onnx'), os.path.join(d, 'voices-v1.0.bin'))
    out, cues, marks, t = [], [], [], 0.0

    def silence(sec):
        nonlocal t
        n = int(round(sec * RATE)); out.append(np.zeros(n, dtype=np.float32)); t += n / RATE

    silence(0.4)
    for i, b in enumerate(blocks):
        if b['kind'] == 'heading':
            silence(BEFORE_HEADING)
        marks.append((t, b['kind'], b['text']))
        sents = [b['text']] if b['kind'] in ('title', 'heading') else split_sentences(b['text'])
        for j, s in enumerate(sents):
            spoken = speak(s)
            if b['kind'] in ('title', 'heading') and not spoken.endswith(('.', '?', '!')):
                spoken += '.'
            audio, rate = k.create(spoken, voice=VOICE, speed=SPEED, lang=LANG)
            assert rate == RATE, rate
            start = t
            out.append(audio.astype(np.float32)); t += len(audio) / RATE
            cues.append((start, t, s))
            if j < len(sents) - 1:
                silence(SENTENCE_GAP)
        silence(PAUSE[b['kind']])
    silence(0.6)
    return np.concatenate(out), cues, marks
