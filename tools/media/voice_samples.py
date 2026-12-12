"""
voice_samples.py: A/B samples of candidate free, open-weight voices against the current narrator (tts.py), so the
founder can choose by ear. Reads the opening of a published page with each engine and voice, with the same pauses and
the same spoken text as a real episode (narration.speak), and reports how fast each one runs on the CPU.

  python3 tools/media/voice_samples.py OUT_DIR [--page ID] [--blocks N] [--only ENGINE[,ENGINE]] [--voices NAME,...]

Writes OUT_DIR/<engine>-<voice>.mp3 and OUT_DIR/report.md (seconds of audio, seconds of compute, real-time factor).
An engine that fails to install or load is reported and skipped; the others still run. Used by voice-samples.yml.

Only engines whose weights allow commercial use are listed. Samples are never published: they go to a draft release.
"""
import os, re, subprocess, sys, time, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import narration as N
import tts as T

DEFAULT_PAGE = 'does-anyone-price-in-bitcoin-v1.0'


def current(voices):
    # The narrator in use now (tts.py), always file 1 of a comparison.
    say = T.load()
    yield f'{T.NAME}-{T.VOICE}', (lambda s: (say(s), T.RATE))


KOKORO = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'


def kokoro(voices):
    # Kokoro-82M v1.0 (Apache 2.0) via kokoro-onnx: the narrator until December 12, 2026. Needs: pip install kokoro-onnx
    import urllib.request
    from kokoro_onnx import Kokoro
    d = os.path.join(os.path.expanduser('~'), '.cache', 'theeconomicnode', 'kokoro')
    os.makedirs(d, exist_ok=True)
    for f in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'):
        if not os.path.isfile(os.path.join(d, f)):
            urllib.request.urlretrieve(KOKORO + f, os.path.join(d, f))
    k = Kokoro(os.path.join(d, 'kokoro-v1.0.onnx'), os.path.join(d, 'voices-v1.0.bin'))
    for v in voices or ['am_michael']:
        yield v, (lambda s, v=v: k.create(s, voice=v, speed=1.0, lang='en-us'))


def phonon(voices):
    # Gradium Phonon 31M English: weights, tokenizer and voices Apache 2.0; runtime MIT or Apache 2.0.
    import ptts
    t = ptts.TTS('hf://gradium/phonon-31m-en', lang='en', quant='q8')
    if not voices:   # the catalog's English voices, male ones first when the catalog says so
        cat = [c for c in ptts.catalog_voices() if str(c.get('language') or 'en').lower().startswith('en')]
        for c in cat:
            print('phonon catalog:', c, file=sys.stderr)
        male = [c['name'] for c in cat if re.search(r'\bmale\b|\bman\b|\bmasculine\b', str(c.get('description')), re.I)]
        voices = male or [c['name'] for c in cat]
    for v in voices:
        yield v, (lambda s, v=v: (t.synth(s, voice=v, seed=0), t.sample_rate))


def pocket(voices):
    # Kyutai Pocket TTS (100M, CPU). Built-in English voices; male ones by default.
    from pocket_tts import TTSModel
    m = TTSModel.load_model()
    for v in voices or ['marius', 'javert', 'jean', 'charles', 'paul', 'george', 'michael',
                        'bill_boerst', 'peter_yearsley', 'stuart_bell']:
        state = m.get_state_for_audio_prompt(v)
        yield v, (lambda s, st=state: (m.generate_audio(st, s).numpy(), m.sample_rate))


def qwen(voices):
    # Qwen3-TTS 0.6B CustomVoice (Apache 2.0). Measured Dec 12 2026: 0.2x real time on 4 GitHub CPUs, too slow for
    # full episodes; kept so a later check can re-measure it.
    import torch
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice', device_map='cpu', dtype=torch.float32)
    for v in voices or ['Ryan', 'Aiden']:
        def say(s, v=v):
            wavs, sr = m.generate_custom_voice(text=s, language='English', speaker=v)
            return wavs[0], sr
        yield v, say


ENGINES = {'current': current, 'kokoro': kokoro, 'phonon': phonon, 'pocket': pocket, 'qwen': qwen}


def render(say, blocks):
    import numpy as np
    out, rate, compute = [], None, 0.0

    def silence(sec):
        out.append(np.zeros(int(round(sec * (rate or 24000))), dtype=np.float32))

    for b in blocks:
        if b['kind'] == 'heading':
            silence(T.BEFORE_HEADING)
        sents = [b['text']] if b['kind'] in ('title', 'heading') else N.split_sentences(b['text'])
        for j, s in enumerate(sents):
            spoken = N.speak(s)
            if b['kind'] in ('title', 'heading') and not spoken.endswith(('.', '?', '!')):
                spoken += '.'
            t0 = time.time()
            audio, r = say(spoken)
            compute += time.time() - t0
            rate = rate or r
            assert r == rate, (r, rate)
            out.append(np.asarray(audio, dtype=np.float32).reshape(-1))
            if j < len(sents) - 1:
                silence(T.SENTENCE_GAP)
        silence(T.PAUSE[b['kind']])
    a = np.concatenate(out)
    return a, rate, compute


def write_mp3(path, audio, rate):
    import numpy as np
    pcm = (np.clip(audio, -1, 1) * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-',
                    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '44100', '-b:a', '96k', path],
                   input=pcm, check=True)


def main(a):
    if not a or a[0].startswith('-'):
        sys.exit(__doc__)
    out_dir, opts = a[0], dict(zip(a[1::2], a[2::2]))
    os.makedirs(out_dir, exist_ok=True)
    blocks = N.script(N.find(opts.get('--page', DEFAULT_PAGE)))[:int(opts.get('--blocks', 8))]
    only = opts.get('--only', ','.join(ENGINES)).split(',')
    voices = [v for v in opts.get('--voices', '').split(',') if v]
    rows = ['| sample | audio (s) | compute (s) | times faster than real time |', '|---|---:|---:|---:|']
    for name in only:
        try:
            for v, say in ENGINES[name](voices or None):
                try:
                    audio, rate, compute = render(say, blocks)
                    f = f'{name}-{v}.mp3'.replace(' ', '_')
                    write_mp3(os.path.join(out_dir, f), audio, rate)
                    dur = len(audio) / rate
                    rows.append(f'| {f} | {dur:.0f} | {compute:.0f} | {dur / compute:.1f} |')
                    print(rows[-1], flush=True)
                except Exception:
                    rows.append(f'| {name}-{v} | failed | | |'); traceback.print_exc()
        except Exception:
            rows.append(f'| {name} | could not load | | |'); traceback.print_exc()
    with open(os.path.join(out_dir, 'report.md'), 'w') as f:
        f.write(f'Voice samples: the first {len(blocks)} blocks of {opts.get("--page", DEFAULT_PAGE)}, '
                f'{os.cpu_count()} CPUs.\n\n' + '\n'.join(rows) + '\n')


if __name__ == '__main__':
    main(sys.argv[1:])
