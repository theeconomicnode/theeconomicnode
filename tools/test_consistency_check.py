"""Tests for the cross-study consistency check (synthetic studies, no network)."""
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import consistency_check as cc


class ConsistencyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = cc.ROOT
        cc.ROOT = self.tmp.name
        self.study('alpha', 1, '<p>About 3.1% of outputs were round; the range was 0.68 to 0.99. In 2025 it was 54%.</p>')
        self.study('beta', 2, '<p>Beta found 12.5 days.</p>')

    def tearDown(self):
        cc.ROOT = self.saved
        self.tmp.cleanup()

    def write(self, rel, text):
        p = os.path.join(cc.ROOT, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(text)

    def study(self, slug, sid, page, **meta):
        self.write(f'studies/{slug}/index.html', page)
        self.write(f'studies/{slug}/study.json', json.dumps({'id': sid, 'slug': slug, **meta}))

    def test_correct_reuse_passes(self):
        self.write('content/about.html', '<p>In <a href="/research/alpha/">alpha</a>, 3.1% were round (68%–99%). Since the 1950s.</p>')
        self.assertEqual(cc.check(), [])

    def test_wrong_number_on_a_site_page_fails(self):
        self.write('content/about.html', '<p>In <a href="/research/alpha/">alpha</a>, 3.4% were round.</p>')
        P = cc.check()
        self.assertEqual(len(P), 1)
        self.assertIn('3.4%', P[0])

    def test_rounding_allowed_but_not_other_values(self):
        self.study('gamma', 3, '<p>See <a href="/research/alpha/">alpha</a>: about 3% and 0.7 to 1.0.</p>')
        self.assertEqual(cc.check(), [])
        self.study('gamma', 3, '<p>See <a href="/research/alpha/">alpha</a>: 0.66.</p>')
        self.assertTrue(cc.check())

    def test_own_marked_figure_and_external_sentence_are_skipped(self):
        self.study('gamma', 3, '<p>Unlike <a href="/research/alpha/">alpha</a> (54%), we find <span data-ten-own>77%</span>.</p>')
        self.assertEqual(cc.check(), [])

    def test_data_ten_from_is_strict(self):
        self.write('content/x.html', '<div><span data-ten-from="beta">12.5 days</span> <span data-ten-from="beta">13 days</span></div>')
        P = cc.check()
        self.assertEqual(len(P), 1)
        self.assertIn('13', P[0])

    def test_related_note_checked_against_named_study(self):
        self.study('gamma', 3, '<p>x</p>', related=[{'study': '2', 'note': 'Study #2 found 14.5 days.'}])
        self.assertTrue(any('14.5' in p for p in cc.check()))

    def test_posts_and_banks(self):
        self.write('distribution/queue/q1/post.toml', 'id = "q1"\nsource = "https://theeconomicnode.com/research/alpha/"\n'
                   '[[parts]]\ntext = """3.1% were round. Watch at 0:39."""\n')
        self.write('distribution/bank/beta.toml', 'slug = "beta"\n[[posts]]\ntext = "Beta found 12.6 days."\n')
        P = cc.check()
        self.assertEqual(len(P), 1)
        self.assertIn('12.6', P[0])

    def test_earlier_versions_count_as_sources(self):
        self.write('content/about.html', '<p>Version 1 of <a href="/research/beta/">beta</a> said 11.0 days.</p>')
        self.assertTrue(cc.check())
        self.write('versions/beta/1/index.html', '<p>11.0 days</p>')
        self.assertEqual(cc.check(), [])

    def test_explainers_skip_outside_work(self):
        r = os.path.join(cc.ROOT, 'private')
        os.makedirs(os.path.join(r, 'gates', 'study-01'))
        open(os.path.join(r, 'gates', 'study-01', 'explainer.html'), 'w').write(
            '<p>TEN found 3.1%. <a href="https://example.org/x">Others</a> found 40%.</p><p>TEN found 4.2%.</p>')
        P = cc.check(research=r)
        self.assertEqual(len(P), 1)
        self.assertIn('4.2%', P[0])


if __name__ == '__main__':
    unittest.main()
