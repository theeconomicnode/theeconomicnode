"""Tests for review_stamp.py: only the review job's own records count when a post is sent (security audit SEC-03)."""
import copy, os, sys, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_stamp as S  # noqa: E402

KEY = {'OPENAI_API_KEY': 'k1'}
REC = {'post': 'p', 'post_sha256': 'a', 'verdict': 'ok', 'findings': [{'id': 'F1', 'severity': 'critical'}], 'responses': {}}


class StampTest(unittest.TestCase):
    def test_stamped_record_is_genuine_and_may_be_answered(self):
        r = S.stamp(copy.deepcopy(REC), KEY)
        self.assertTrue(S.genuine(r, {'REVIEW_STAMP_KEY': 'k1'}))       # the publisher's name for the same key
        r['responses'] = {'F1': 'rejected: reason'}
        self.assertTrue(S.genuine(r, KEY))

    def test_anything_else_is_not(self):
        r = S.stamp(copy.deepcopy(REC), KEY)
        for change in ({'post_sha256': 'b'}, {'findings': []}, {'verdict': 'fine'}, {'stamp': ''}, {'stamp': None}):
            self.assertFalse(S.genuine({**r, **change}, KEY), change)
        self.assertFalse(S.genuine(r, {'REVIEW_STAMP_KEY': 'k2'}))
        self.assertFalse(S.genuine(r, {}))                              # no key: cannot tell, so not accepted
        self.assertFalse(S.genuine(None, KEY))
        self.assertNotIn('stamp', S.stamp(copy.deepcopy(r), {}))

    def test_older_reviews_count_by_exact_hash_only(self):
        import hashlib
        with mock.patch.object(S, '_BEFORE', [{hashlib.sha256(S.core(REC)).hexdigest()}]):
            self.assertTrue(S.genuine(REC, {}))
            self.assertFalse(S.genuine({**REC, 'findings': []}, {}))


if __name__ == '__main__':
    unittest.main()
