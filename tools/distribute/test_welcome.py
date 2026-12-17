"""Tests for welcome.py (welcome emails for new subscribers)."""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import welcome as w  # noqa: E402


class WelcomeTest(unittest.TestCase):
    def test_sequence_passes(self):
        self.assertEqual(w.check(), [])

    def test_findings_are_word_for_word(self):
        paths = w._context()
        for em in w.load():
            _, body = w.compose(em, paths)
            sj = w.rp._study(w.ROOT, em['feature'])
            self.assertIn(sj['finding_sentence'], body)
            self.assertIn(sj['does_not_show'], body)

    def test_chain_wording_refused(self):
        seq = [dict(w.load()[0], opening='Read this one, then the next.')]
        errs = w.check(seq=seq)
        self.assertTrue(any('chain wording' in e for e in errs), errs)

    def test_unpublished_feature_refused(self):
        seq = [dict(w.load()[0], feature='no-such-study')]
        self.assertTrue(any('not a published study' in e for e in w.check(seq=seq)))

    def test_founder_never_named(self):
        seq = [dict(w.load()[0], opening='Our founder approves every study.')]
        self.assertTrue(any('human editor' in e for e in w.check(seq=seq)))


if __name__ == '__main__':
    unittest.main()
