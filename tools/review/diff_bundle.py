#!/usr/bin/env python3
"""
diff_bundle.py: the review bundle for a correction or edit is the diff, never the whole package (founder, Dec 28, 2026: "always just diffs").

  python3 tools/review/diff_bundle.py <base-ref> <path> [<path> ...] > bundle.diff

Writes, for each path, the unified diff against <base-ref> with 3 lines of context (one before and one after for each changed
line, plus the changelog entry that explains the change), skipping generated files (signatures, notebooks, Zenodo and
citation files, SVG images, translation data). Send bundle.diff with tools/review/brief-results.md through review.py submit.
Standard library only.
"""
import subprocess, sys

SKIP = ('SHA256SUMS', 'SHA256SUMS.sig', 'zenodo.json', 'CITATION.cff', '.svg', '.ipynb', '.ots', 'comprehension.json', 'comprehension-log.json')


def main(argv):
    if len(argv) < 2: sys.exit(__doc__)
    base, paths = argv[0], argv[1:]
    files = subprocess.run(['git', 'diff', '--name-only', base, '--'] + paths, capture_output=True, text=True, check=True).stdout.split()
    out = [f'# Review bundle: diffs only, against {base}. One hunk per changed file; unchanged text is not included.\n']
    for f in files:
        if f.endswith(SKIP) or f.startswith('translations/'): continue
        d = subprocess.run(['git', 'diff', '-U3', base, '--', f], capture_output=True, text=True, check=True).stdout
        out.append(f'\n===== CHANGED FILE: {f} =====\n{d}')
    sys.stdout.write(''.join(out))


if __name__ == '__main__':
    main(sys.argv[1:])
