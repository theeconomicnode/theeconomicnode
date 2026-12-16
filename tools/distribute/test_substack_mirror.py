"""Tests for the Substack copy of the weekly digest (tools/distribute/substack_mirror.py)."""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import substack_mirror as M  # noqa: E402

DIGEST = ('Subject: The Economic Node this week: 1 new publication\n\nIntro.\n\n'
          '![A chart](https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/trend.svg)\n\n'
          '![No card](https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/nope.svg)\n\nEnd.')


class FakeApi:
    def __init__(self): self.posts = []
    def create_draft_from_markdown(self, **kw):
        self.posts.append(kw); return {'draft': {'id': 1}, 'publish': {'canonical_url': 'https://x.substack.com/p/a'}}


class Mirror(unittest.TestCase):
    def test_prepare_swaps_svg_for_png_card_and_keeps_text(self):
        title, md = M.prepare(DIGEST)
        self.assertEqual(title, 'The Economic Node this week: 1 new publication')
        self.assertIn('/research/does-anyone-price-in-bitcoin/cards/trend.png', md)
        self.assertNotIn('.svg', md)
        self.assertIn('Intro.', md); self.assertIn('End.', md)

    def test_only_new_digests_from_switch_on_day_once(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'digest'))
            for day in ('2026-12-14', '2026-12-21'):
                open(os.path.join(d, 'digest', f'{day}.md'), 'w').write(DIGEST)
            env = {'SUBSTACK_ENABLED': 'true', 'SUBSTACK_COOKIE': 'abc', 'SUBSTACK_PUBLICATION_URL': 'https://x.substack.com'}
            old = {k: os.environ.get(k) for k in env}; os.environ.update(env)
            try:
                api = FakeApi()
                M.main(['--state', d], api=api, today=dt.date(2026, 12, 21))
                self.assertEqual(len(api.posts), 1)                  # 2026-12-14 predates the switch-on day
                M.main(['--state', d], api=api, today=dt.date(2026, 12, 22))
                self.assertEqual(len(api.posts), 1)                  # never twice
                rec = json.load(open(os.path.join(d, 'digest', 'substack.json')))
                self.assertEqual(rec['_start'], '2026-12-21')
            finally:
                for k, v in old.items():
                    os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def test_off_by_default(self):
        os.environ.pop('SUBSTACK_ENABLED', None)
        self.assertEqual(M.main(['--state', tempfile.gettempdir()]), 0)


if __name__ == '__main__':
    unittest.main()
