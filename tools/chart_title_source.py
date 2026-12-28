#!/usr/bin/env python3
"""
chart_title_source.py: one place sets a chart's title (founder, December 28, 2026, triage pattern 4: a chart title was set in
rebuild.py and again in standalone.py, and the second overwrote the wording a review had fixed in the first).

The reviewed place is the study's code/standalone.py SPEC (tools/chart_standalone_template.py). This check reads it without
running it and compares each chart's title and subtitle there with the text drawn in outputs/<chart>.svg. They must agree.
It also warns when code/rebuild.py (or another script in code/) contains a title literal that differs from the SPEC's, which
is a second copy that can drift. Studies dated before 2026-12-28 warn; newer ones fail.

  python3 tools/chart_title_source.py [studies/<slug> ...]
"""
import ast, glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import standalone_check as sc

FROM = '2026-12-28'


def norm(t): return re.sub(r'\s+', ' ', html.unescape(t or '').replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')).strip()


def spec_of(path):
    """{file: (title, subtitle)} from the literal SPEC in standalone.py, or {} when it is not a literal."""
    try: tree = ast.parse(open(path, encoding='utf-8').read())
    except (OSError, SyntaxError): return {}
    for n in tree.body:
        targets = n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, ast.AnnAssign) and n.value else []
        if any(getattr(t, 'id', '') == 'SPEC' for t in targets):
            try: spec = ast.literal_eval(n.value)
            except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError): return {}
            out = {}
            for k, v in spec.items():
                if isinstance(v, (tuple, list)) and len(v) >= 2: out[k] = (v[0], v[1])
                elif isinstance(v, dict): out[k] = (v.get('title'), v.get('subtitle'))
            return out
    return {}


def check_study(d):
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return []
    lvl = 'FAIL' if str(sj.get('date') or '') >= FROM else 'WARN'
    spec_path = os.path.join(d, 'code', 'standalone.py')
    spec = spec_of(spec_path)
    out = []
    if os.path.exists(spec_path) and not spec:
        # an unreadable SPEC used to pass silently, so no title was ever compared
        out.append((lvl, 'code/standalone.py has no SPEC this check can read (it must be a plain literal dict of file: (title, subtitle, ...)); the drawn titles were not compared'))
    others = ''
    for p in glob.glob(os.path.join(d, 'code', '*.py')):
        if os.path.basename(p) != 'standalone.py': others += open(p, encoding='utf-8', errors='ignore').read()
    for name, (title, sub) in sorted(spec.items()):
        p = os.path.join(d, 'outputs', name)
        if not os.path.exists(p): continue
        svg = open(p, encoding='utf-8').read()
        t, s, _ = sc.chart_texts(svg)
        if norm(t) != norm(title):
            out.append((lvl, f'{name}: the drawn title "{norm(t)[:70]}" is not the title set in code/standalone.py "{norm(title)[:70]}"; one place sets it, and the image must be rebuilt from it'))
        if sub and norm(s) != norm(sub) and s:
            out.append((lvl, f'{name}: the drawn subtitle "{norm(s)[:70]}" is not the subtitle set in code/standalone.py "{norm(sub)[:70]}"'))
        if title and others:
            for lit in re.findall(r"""['"]([^'"\n]{20,140})['"]""", others):
                if norm(lit) != norm(title) and SequenceLike(norm(lit), norm(title)):
                    out.append(('WARN', f'{name}: another script in code/ holds a near copy of the title ("{lit[:60]}"); set it only in standalone.py'))
                    break
    return out


def SequenceLike(a, b):
    import difflib
    return 0.8 <= difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio() < 1.0


if __name__ == '__main__':
    bad = 0
    for d in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob('studies/*/study.json')):
        for lvl, msg in check_study(d):
            print(f'{lvl} {os.path.basename(d)}: {msg}'); bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)
