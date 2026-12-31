#!/usr/bin/env python3
"""rerun_seed_f96.py: authorised rerun of the frozen F96 analysis with the protocol's exact bootstrap seed.

Why: protocols/pf96/PF96-protocol.md section 3 names ONE seed, 20261219. The frozen code (study_f96.py, unchanged and
checked against protocols/MANIFEST-PF95-PF96-RUN.txt) seeds each era's generator with 20261219 + k (k = era position
0..3). The founder asked on Dec 20, 2026 (12:42Z) for the bootstrap to be rerun with the exact frozen seed, every
decisive H1 and H2 interval and label compared, the deviation and correction recorded, and both outputs kept.

What it does: imports the frozen study_f96 from its own folder, replaces only the seed passed to era_tests with
study_f96.SEED (20261219) for every era and every family, and runs the frozen main() unchanged otherwise. Point
estimates cannot change (they do not use the generator). Then it writes a comparison of every H1/H2 label and interval
(primary and sensitivities, all eras) against the original results file.

Usage: python3 -I rerun_seed_f96.py --parts DIR --original results_f96.json --out results_f96_seed_exact.json \
           --compare seed_comparison_f96.json
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import study_f96 as sf  # noqa: E402  (the frozen module, unchanged)


def walk(orig, new, path=''):
    """yields (path, original, rerun) for every label, ratio interval and pp interval in the two results trees."""
    if isinstance(orig, dict):
        for k in sorted(set(orig) | set(new)):
            if k in orig and k in new:
                yield from walk(orig[k], new[k], f'{path}/{k}')
            else:
                yield f'{path}/{k} (key in one tree only)', orig.get(k), new.get(k) if isinstance(new, dict) else None
    elif isinstance(orig, list) and isinstance(new, list) and orig and isinstance(orig[0], (dict, list)):
        for i, (a, b) in enumerate(zip(orig, new)):
            yield from walk(a, b, f'{path}/{i}')
    elif path.endswith(('/label', '/ratio_ci95', '/pp_ci95', '/simultaneous_ci', '/study_level/H1', '/study_level/H2',
                        '/direction', '/ratio', '/pp_difference', '/unstable')):
        yield path, orig, new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--parts', required=True); ap.add_argument('--original', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--compare', required=True)
    o = ap.parse_args()
    if os.path.realpath(o.out) == os.path.realpath(o.original) or os.path.exists(o.out):
        sys.exit('refusing: --out must be a new file, never the original results (both outputs are kept)')
    orig = json.load(open(o.original))
    frozen_era_tests = sf.era_tests

    def exact_seed(num, den, seed, bands):  # the frozen call site is era_tests(num, den, SEED + k, bands)
        return frozen_era_tests(num, den, sf.SEED, bands)
    sf.era_tests = exact_seed
    sys.argv = ['study_f96.py', '--parts', o.parts, '--out', o.out]
    sf.main()
    new = json.load(open(o.out))
    new['seed_note'] = ('Rerun with the protocol seed 20261219 for every era (the original run used 20261219 + era '
                        'position). Frozen code unchanged; only the seed passed to era_tests differs.')
    json.dump(new, open(o.out, 'w'), indent=1)
    rows = []
    for p, a, b in walk({'primary': orig['primary'], 'sensitivities': orig['sensitivities']},
                        {'primary': new['primary'], 'sensitivities': new['sensitivities']}):
        rows.append({'path': p, 'original': a, 'rerun': b, 'same': a == b})
    labels = [r for r in rows if r['path'].endswith(('/label', '/study_level/H1', '/study_level/H2', '/direction', 'one tree only)'))]
    points = [r for r in rows if r['path'].endswith(('/ratio', '/pp_difference'))]
    out = {'labels_compared': len(labels), 'labels_changed': [r for r in labels if not r['same']],
           'point_estimates_changed': [r for r in points if not r['same']],
           'primary_decisive': {e: {'H1': new['primary']['eras'][e]['H1'], 'H2': new['primary']['eras'][e]['H2']}
                                for e in sf.DECISIVE},
           'rows': rows}
    json.dump(out, open(o.compare, 'w'), indent=1)
    print('labels compared:', len(labels), 'changed:', len(out['labels_changed']),
          'point estimates changed:', len(out['point_estimates_changed']))


if __name__ == '__main__':
    main()
