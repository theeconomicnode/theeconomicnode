#!/usr/bin/env python3
"""Pass marks for the newcomer voice read (tools/reader_sim/README.md, "Voice read").

    python3 tools/reader_sim/voice_marks.py --voice out_voice_a.json [out_voice_b.json ...]
                                            --new out_new_a.json [out_new_b.json ...]
                                            --old out_old_a.json [out_old_b.json ...]

--voice: what the readers wrote for brief_voice.txt (every file of the version, so all twelve readers).
--new, --old: what they wrote for brief.txt on the new version and on the version it replaces. Without both, the
wrong-belief mark is shown as NOT CHECKED and the article has not passed.
Exit code 0 when all four marks pass, 1 when one misses, 2 when the run is incomplete (a reader missing, doubled or without a valid answer,
or old and new read by different readers). An incomplete run is run again; it is never a pass and never a reason to rewrite.
"""
import argparse, json, re, sys

SAYBACK_MIN = 10 / 12      # say the finding back correctly
READERS = 12               # the twelve fixed newcomers
SOUNDS = {'a curious person', 'a textbook', 'a company', 'a lawyer', 'a news site'}
HALF = 0.5                 # hear "a curious person"; would read another article


def _norm(v):
    return ' '.join(str(v).lower().split()) if v is not None else ''


def _need(readers, key, what):
    if not readers: raise ValueError(f'no readers in the {what}')
    missing = [r.get('reader', '?') for r in readers if key not in r]
    if missing: raise ValueError(f'the {what} has no "{key}" for reader(s) {", ".join(map(str, missing))}: wrong file?')


def _label(r):
    m = re.match(r'\s*(R\d+)\b', str(r.get('reader', '')))   # "R3" or "R3: 47-year-old ..."
    return m.group(1) if m else None


def _twelve(readers, what):
    """The labels of the read's readers; the run counts only with twelve different ones."""
    ids = [_label(r) for r in readers]
    if None in ids: raise ValueError(f'the {what} has an answer without a reader label')
    if len(set(ids)) != len(ids): raise ValueError(f'the {what} has the same reader twice: {", ".join(sorted({i for i in ids if ids.count(i) > 1}))}')
    if len(ids) != READERS: raise ValueError(f'the {what} has {len(ids)} readers, not {READERS}')
    return set(ids)


def _valid(readers, key, ok, what):
    bad = [str(r.get('reader')) for r in readers if not ok(r[key])]
    if bad: raise ValueError(f'the {what} has no valid "{key}" for reader(s) {", ".join(bad)}')


def marks(voice, new_read=None, old_read=None):
    """[(name, passed, detail)]: passed is True, False, or None when the mark could not be checked."""
    for k in ('sayback_correct', 'sounds_like', 'would_read_another'): _need(voice, k, 'voice read')
    _twelve(voice, 'voice read')
    for k in ('sayback_correct', 'would_read_another'): _valid(voice, k, lambda v: isinstance(v, bool), 'voice read')
    _valid(voice, 'sounds_like', lambda v: _norm(v) in SOUNDS, 'voice read')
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
    for rs, what in ((new_read, 'new stop-point read'), (old_read, 'old stop-point read')): _valid(rs, 'wrong_belief', lambda v: isinstance(v, bool) or _norm(v) in ('yes', 'no', 'unsure'), what)
    if _twelve(new_read, 'new stop-point read') != _twelve(old_read, 'old stop-point read'): raise ValueError('the old and the new version were read by different readers')
    wrong = lambda rs: sum(r['wrong_belief'] is True or _norm(r['wrong_belief']) == 'yes' for r in rs)
    w_new, w_old = wrong(new_read), wrong(old_read)
    out.append(('wrong beliefs no higher than before', w_new / len(new_read) <= w_old / len(old_read),
                f'{w_new} of {len(new_read)} now, {w_old} of {len(old_read)} before'))
    return out


def load(files):
    readers = []
    for f in files or []:
        with open(f, encoding='utf-8') as fh: rows = json.load(fh)
        if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows): raise ValueError(f'{f} is not a list of answers')
        readers += rows
    return readers


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--voice', nargs='+', required=True)
    ap.add_argument('--new', nargs='+'); ap.add_argument('--old', nargs='+')
    a = ap.parse_args(argv)
    if bool(a.new) != bool(a.old): ap.error('give both --new and --old, or neither')
    try:
        voice = load(a.voice)
        res = marks(voice, load(a.new) if a.new else None, load(a.old) if a.old else None)
    except (ValueError, OSError) as e:   # a broken file is a ValueError too
        print(f'INCOMPLETE RUN, run it again (not a miss, no rewrite): {e}'); return 2
    for name, passed, detail in res:
        print({True: 'PASS', False: 'MISS', None: 'NOT CHECKED'}[passed], name + ':', detail)
    nums = lambda k: [r[k] for r in voice if isinstance(r.get(k), (int, float)) and not isinstance(r.get(k), bool)]
    mean = lambda k: (f'{sum(nums(k)) / len(nums(k)):.1f} of 5' if nums(k) else 'not given')
    print(f'reported, no mark: warmth {mean("warmth")}, trust {mean("trust")}, '
          f'would subscribe {sum(r.get("would_subscribe") is True for r in voice)} of {len(voice)}')
    return 0 if all(p is True for _, p, _ in res) else 1


if __name__ == '__main__':
    sys.exit(main())
