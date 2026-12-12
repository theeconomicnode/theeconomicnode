"""
tts.py: reads a narration aloud with Phonon, a free, open-weight text-to-speech model, on the CPU (no paid service).

Model: Gradium Phonon 31M English (weights, tokenizer and voices Apache 2.0), run with the ptts runtime (MIT or
Apache 2.0). The model and the one voice used, at the Hugging Face commits pinned below, are fetched as one tarball from
our own GitHub release (MIRROR, made by .github/workflows/voice-model-mirror.yml), checked against MIRROR_SHA256 and
cached in $MEDIA_MODEL_DIR (default ~/.cache/theeconomicnode/voice). GitHub is reachable everywhere our tools run;
Hugging Face is not (agents' sandboxes). After changing REVISION, VOICES_REVISION or VOICE, run that workflow and pin
the new tarball's name and sha256 here. Text normalisation (numbers, currency) is ptts's own;
narration.speak handles our pronunciations first. The audio is ours to license (CC BY 4.0 like the text).

One voice for every episode, so listeners hear one consistent, plainly synthetic narrator. Changing VOICE or the model
changes every future episode, and makes every published episode stale, so the media workflow remakes them into new
releases (their episode.json records what made them).

History: Kokoro-82M v1.0 (kokoro-onnx 0.6.1), voice am_michael, December 10 to 12, 2026. Phonon, voice Miles, from
December 12, 2026 (founder's choice by ear between free voices; tools/media/voice_samples.py makes such comparisons).
"""
import hashlib, os, sys, tarfile, urllib.request

NAME, NAME_URL = 'Phonon', 'https://huggingface.co/gradium/phonon-31m-en'
ENGINE = 'ptts 0.8.5'
VOICE, LANG, SPEED = 'Miles', 'en', 1.0   # male narrator (founder choice by ear, December 12, 2026)
RATE = 24000
REVISION = '92741c5b07d085ff840e26fea8ce43110b87852f'          # gradium/phonon-31m-en
VOICES_REVISION = 'a0637bef1714e5a42545a52932fedd71ed9ed522'   # gradium/phonon-voices
MODEL_REF = f'hf://gradium/phonon-31m-en@{REVISION}'
VOICE_CATALOG = f'hf://gradium/phonon-voices@{VOICES_REVISION}'
MODEL = f'Phonon 31M English (gradium/phonon-31m-en@{REVISION[:12]}, q8)'
SEED = 0   # same text, same audio
MIRROR_NAME = f'phonon-{REVISION[:12]}-{VOICE.lower()}'
MIRROR = (f'https://github.com/theeconomicnode/theeconomicnode/releases/download/voice-model-{MIRROR_NAME}/'
          f'{MIRROR_NAME}.tar.gz')
MIRROR_SHA256 = 'ba0490d1489d25878c9aa44347a65d2c796f14eb976f5b4878c794d31cd4c8d7'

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
    """The unpacked mirror: <dir>/model (config.json, model.q8.gguf, tokenizer) and <dir>/voices/voices.jsonl."""
    base = os.environ.get('MEDIA_MODEL_DIR') or os.path.join(os.path.expanduser('~'), '.cache', 'theeconomicnode', 'voice')
    d = os.path.join(base, MIRROR_NAME)
    if os.path.isfile(os.path.join(d, 'model', 'config.json')):
        return d
    os.makedirs(base, exist_ok=True)
    tgz = d + '.tar.gz'
    if not (os.path.isfile(tgz) and sha256(tgz) == MIRROR_SHA256):
        print(f'downloading {MIRROR_NAME} ...', file=sys.stderr)
        urllib.request.urlretrieve(MIRROR, tgz + '.part')
        got = sha256(tgz + '.part')
        if got != MIRROR_SHA256:
            os.remove(tgz + '.part')
            sys.exit(f'{MIRROR_NAME}: sha256 {got} does not match the pinned {MIRROR_SHA256}; refusing to use it')
        os.replace(tgz + '.part', tgz)
    with tarfile.open(tgz) as t:
        t.extractall(base, filter='data')
    return d


def load():
    """The pinned model with the narrator's voice, and a say(text) -> float32 samples at RATE."""
    import numpy as np
    import ptts
    d = model_dir()
    t = ptts.TTS(os.path.join(d, 'model'), lang=LANG, quant='q8', voice_catalog=os.path.join(d, 'voices', 'voices.jsonl'))
    assert t.sample_rate == RATE, t.sample_rate
    return lambda text: np.asarray(t.synth(text, voice=VOICE, seed=SEED), dtype=np.float32).reshape(-1)


def synthesize(blocks):
    """Reads the narration blocks. Returns (samples: float32 numpy array at RATE Hz, cues, marks):
    cues  = [(start_s, end_s, written sentence)] for subtitles;
    marks = [(start_s, kind, written text)], one per block, for chapters and video slides."""
    import numpy as np
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from narration import speak, split_sentences
    say = load()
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
            audio = say(spoken)
            start = t
            out.append(audio); t += len(audio) / RATE
            cues.append((start, t, s))
            if j < len(sents) - 1:
                silence(SENTENCE_GAP)
        silence(PAUSE[b['kind']])
    silence(0.6)
    return np.concatenate(out), cues, marks
