#!/usr/bin/env python3
"""
rebuild_check.py: every study's published tables and charts must be regenerated, byte for byte, from its own
deposited data and code. Run by CI on every pull request and push to main, before each deploy, and weekly
(to catch a published figure that no longer rebuilds). Read-only.

  python3 tools/rebuild_check.py                  check every studies/<slug>/ that has code/rebuild.py
  python3 tools/rebuild_check.py studies/<slug>   check one study
  python3 tools/rebuild_check.py --install ...    give each study its own virtual environment from code/requirements.txt

How it works: code/rebuild.py runs in an isolated interpreter (python -I), in a fresh temporary folder, with no
network or proxy variables and PYTHONHASHSEED=0, writing into that folder; the result is compared file by file with
outputs/. Any missing, extra or changed file fails the check, and the first differing line of a text file is shown.
A study that pins packages lists them, with exact versions, in code/requirements.txt (see tools/STUDY-PACKAGE.md).
"""
import difflib, filecmp, glob, hashlib, os, subprocess, sys, tempfile, venv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = ('.csv', '.json', '.md', '.txt', '.svg', '.tsv', '.html')


def _sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12]


def _files(top):
    out = set()
    for root, _, fs in os.walk(top):
        out.update(os.path.relpath(os.path.join(root, f), top) for f in fs)
    return out


def _python_for(d, install, tmp):
    req = os.path.join(d, 'code', 'requirements.txt')
    if not (install and os.path.exists(req)):
        return sys.executable
    env_dir = os.path.join(tmp, 'venv')
    venv.EnvBuilder(with_pip=True, clear=True).create(env_dir)
    py = os.path.join(env_dir, 'bin', 'python')
    r = subprocess.run([py, '-m', 'pip', 'install', '--quiet', '--disable-pip-version-check', '-r', req],
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('installing code/requirements.txt failed: ' + r.stderr.strip()[-300:])
    return py


def rebuild(d, install=False):
    """Returns (ok, message). ok is False on any difference or error."""
    d = os.path.abspath(d.rstrip('/'))
    script, outputs = os.path.join(d, 'code', 'rebuild.py'), os.path.join(d, 'outputs')
    if not (os.path.exists(script) and os.path.isdir(outputs)):
        return False, 'code/rebuild.py or outputs/ missing'
    with tempfile.TemporaryDirectory() as tmp:
        try:
            py = _python_for(d, install, tmp)
        except RuntimeError as e:
            return False, str(e)
        built = os.path.join(tmp, 'rebuilt')
        os.makedirs(built)
        env = {k: v for k, v in os.environ.items() if k in ('PATH', 'LANG', 'LC_ALL', 'HOME')}
        env.update(PYTHONHASHSEED='0', TZ='UTC', SOURCE_DATE_EPOCH='0', MPLBACKEND='Agg')
        try:
            r = subprocess.run([py, '-I', '-B', script, built], cwd=d, env=env, capture_output=True, text=True, timeout=1800)
        except subprocess.TimeoutExpired:
            return False, 'rebuild.py ran longer than 30 minutes'
        if r.returncode:
            return False, 'rebuild.py failed: ' + (r.stderr.strip() or r.stdout.strip())[-300:]
        want, got = _files(outputs), _files(built)
        problems = [f'missing from the rebuild: {f}' for f in sorted(want - got)]
        problems += [f'rebuild wrote a file not in outputs/: {f}' for f in sorted(got - want)]
        for f in sorted(want & got):
            a, b = os.path.join(outputs, f), os.path.join(built, f)
            if filecmp.cmp(a, b, shallow=False):
                continue
            msg = f'differs: {f} (published {_sha(a)}…, rebuilt {_sha(b)}…)'
            if f.endswith(TEXT):
                la = open(a, encoding='utf-8', errors='replace').read().splitlines()
                lb = open(b, encoding='utf-8', errors='replace').read().splitlines()
                diff = [l for l in difflib.unified_diff(la, lb, 'published', 'rebuilt', n=0, lineterm='')][2:5]
                msg += '\n      ' + '\n      '.join(x[:160] for x in diff)
            problems.append(msg)
        if problems:
            return False, f'{len(problems)} difference(s):\n    ' + '\n    '.join(problems[:20])
        return True, f'{len(want)} output file(s) rebuilt identically'


def studies():
    return sorted(os.path.dirname(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, 'studies', '*', 'code', 'rebuild.py')))


def main(argv):
    install = '--install' in argv
    targets = [a for a in argv if not a.startswith('--')] or studies()
    if not targets:
        print('No study packages with code/rebuild.py yet: nothing to rebuild.')
        return 0
    fails = 0
    for d in targets:
        ok, msg = rebuild(d, install)
        fails += not ok
        print(f'{"PASS" if ok else "FAIL"}  {os.path.relpath(os.path.abspath(d), ROOT)}: {msg}')
    print(f'\nREBUILD CHECK {"PASSED" if not fails else "FAILED"} ({len(targets)} study package(s), {fails} failure(s))')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
