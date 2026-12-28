import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chart_title_source as cts

SVG = ('<svg viewBox="0 0 600 300"><text x="20" y="30" font-size="22">{t}</text><text x="20" y="52" font-size="14">Share of coins, 2025, Bitcoin</text>'
       '<text x="20" y="290" font-size="11">Source: The Economic Node.</text></svg>')


def study(spec_title, drawn, date='2026-12-28'):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'code')); os.makedirs(os.path.join(d, 'outputs'))
    json.dump({'date': date}, open(os.path.join(d, 'study.json'), 'w'))
    open(os.path.join(d, 'code', 'standalone.py'), 'w').write(f"SPEC = {{'a.svg': ({spec_title!r}, 'Share of coins, 2025, Bitcoin', 'Source: The Economic Node.', [])}}\n")
    open(os.path.join(d, 'outputs', 'a.svg'), 'w').write(SVG.format(t=drawn))
    return d


class Titles(unittest.TestCase):
    def test_match_passes(self):
        self.assertEqual(cts.check_study(study('Small amounts were round in dollars', 'Small amounts were round in dollars')), [])

    def test_overwritten_title_fails_for_new_study_and_warns_for_old(self):
        self.assertEqual([l for l, _ in cts.check_study(study('Small amounts were round in dollars', 'Small payments were round in dollars'))], ['FAIL'])
        self.assertEqual([l for l, _ in cts.check_study(study('Small amounts were round in dollars', 'Small payments were round in dollars', '2026-12-10'))], ['WARN'])

    def test_unreadable_spec_is_reported(self):
        d = study('A', 'A')
        open(os.path.join(d, 'code', 'standalone.py'), 'w').write("SPEC = dict(a=('A', 'B'))\n")
        self.assertEqual([l for l, _ in cts.check_study(d)], ['FAIL'])

    def test_annotated_spec_is_read(self):
        d = study('A', 'B')
        open(os.path.join(d, 'code', 'standalone.py'), 'w').write("SPEC: dict = {'a.svg': ('A', 'Share of coins, 2025, Bitcoin')}\n")
        self.assertEqual([l for l, _ in cts.check_study(d)], ['FAIL'])


if __name__ == '__main__':
    unittest.main()
