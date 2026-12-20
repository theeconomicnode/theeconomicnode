#!/usr/bin/env python3
"""Pass marks for the newcomer voice read (tools/reader_sim/README.md, "Voice read").

    python3 tools/reader_sim/voice_marks.py --voice out_voice_a.json [out_voice_b.json ...]
                                            --new out_new_a.json [out_new_b.json ...]
                                            --old out_old_a.json [out_old_b.json ...]

--voice: what the readers wrote for brief_voice.txt (every file of the version, so all twelve readers).
--new, --old: what they wrote for brief.txt on the new version and on the version it replaces. Without both, the
wrong-belief mark is shown as NOT CHECKED and the article has not passed.
Exit code 0 when all four marks pass, 1 otherwise.
"""
import argparse, json, sys

SAYBACK_MIN = 10 / 12      # say the finding back correctly
HALF = 0.5                 # hear "a curious person"; would read another article


def _norm(v):
    return ' '.join(str(v).lower().split()) if v is not None else ''


def _need(readers, key, what):
    if not readers: raise ValueError(f'no readers in the {what}')
    missing = [r.get('reader', '?') for r in readers if key not in r]
    if missing: raise ValueError(f'the {what} has no "{key}" for reader(s) {", ".join(map(str, missing))}: wrong file?')


def marks(voice, new_read=None, old_read=None):
    """[(name, passed, detail)]: passed is True, False, or None when the mark could not be checked."""
    for k in ('sayback_correct', 'sounds_like', 'would_read_another'): _need(voice, k, 'voice read')
    n = len(voice)
    ok = sum(r['sayback_correct'] is True for r in voice)
    curious = sum(_norm(r['sounds_like']) == 'a curious person' for r in voice)
    another = sum(r['would_read_another'] is True for r in voice)
    out = [('says the finding back', ok / n >= SAYBACK_MIN, f'{ok} of {n}'),
           ('hears a curious person', curious / n >= HALF, f'{curious} of {n}'),
           ('would read another', another / n >= HALF, f'{another} of {n}')]
    if new_read is None or old_read is None:
        return out + [('wrong beliefs no higher than before', None, 'give --new and --old stop-point reads')]
    _need(new_read, 'wrong_belief', 'new stop-point read'); _need(old_read, 'wrong_belief', 'old stop-point read')
    wrong = lambda rs: sum(r['wrong_belief'] is True or _norm(r['wrong_belief']) == 'yes' for r in rs)
    w_new, w_old = wrong(new_read), wrong(old_read)
    out.append(('wrong beliefs no higher than before', w_new / len(new_read) <= w_old / len(old_read),
                f'{w_new} of {len(new_read)} now, {w_old} of {len(old_read)} before'))
    return out


def load(files):
    readers = []
    for f in files or []:
        with open(f, encoding='utf-8') as fh: readers += json.load(fh)
    return readers


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--voice', nargs='+', required=True)
    ap.add_argument('--new', nargs='+'); ap.add_argument('--old', nargs='+')
    a = ap.parse_args(argv)
    if bool(a.new) != bool(a.old): ap.error('give both --new and --old, or neither')
    voice = load(a.voice)
    res = marks(voice, load(a.new) if a.new else None, load(a.old) if a.old else None)
    for name, passed, detail in res:
        print({True: 'PASS', False: 'MISS', None: 'NOT CHECKED'}[passed], name + ':', detail)
    nums = lambda k: [r[k] for r in voice if isinstance(r.get(k), (int, float)) and not isinstance(r.get(k), bool)]
    mean = lambda k: (f'{sum(nums(k)) / len(nums(k)):.1f} of 5' if nums(k) else 'not given')
    print(f'reported, no mark: warmth {mean("warmth")}, trust {mean("trust")}, '
          f'would subscribe {sum(r.get("would_subscribe") is True for r in voice)} of {len(voice)}')
    return 0 if all(p is True for _, p, _ in res) else 1


if __name__ == '__main__':
    sys.exit(main())
