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

    def test_a_malformed_record_is_refused_not_a_crash(self):
        for bad in ({'stamp': '\u00e9'}, {'stamp': 5}, {'verdict': '\ud800'}):
            self.assertFalse(S.genuine({**REC, **bad}, KEY))

    def test_batch_note(self):
        st = S.seal({'batch': 'b', 'items': [{'posts': [{'post': 'p', 'post_sha256': 'a'}]}]}, KEY)
        self.assertTrue(S.sealed(st, KEY))
        self.assertFalse(S.sealed({**st, 'items': []}, KEY))
        self.assertFalse(S.sealed({'batch': 'b', 'items': []}, KEY))

    def test_the_job_s_review_wins_over_one_it_did_not_write(self):
        import hashlib, json, tempfile, types
        import postqueue as q
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, KEY), mock.patch.object(q, 'REVIEWS', os.path.join(d, 'r')):
            os.makedirs(os.path.join(d, 'r', 'p')); os.makedirs(os.path.join(d, 'p'))
            path = os.path.join(d, 'p', 'post.toml'); open(path, 'w').write('x')
            rec = {**REC, 'post_sha256': hashlib.sha256(b'x').hexdigest()}
            post = types.SimpleNamespace(id='p', dir=os.path.join(d, 'p'), path=path)
            json.dump(rec, open(os.path.join(d, 'p', 'review.json'), 'w'))
            self.assertIn(os.path.join('p', 'review.json'), q.current_review(post)[0])
            json.dump(S.stamp(dict(rec)), open(os.path.join(d, 'r', 'p', 'review.json'), 'w'))
            self.assertIn(os.path.join('r', 'p', 'review.json'), q.current_review(post)[0])


if __name__ == '__main__':
    unittest.main()
