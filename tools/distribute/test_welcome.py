"""Tests for welcome.py (the welcome email for new subscribers)."""
import datetime as dt, json, os, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import welcome as w  # noqa: E402


class WelcomeTest(unittest.TestCase):
    def test_email_passes(self):
        self.assertEqual(w.check(), [])

    def test_must_link_start_here(self):
        s, b = w.load()
        self.assertTrue(any('Start here' in e for e in w.check(s, b.replace(w.START, 'https://theeconomicnode.com/research/'))))

    def test_no_explorer_link_before_launch(self):
        with mock.patch.object(w, 'explorer_live', lambda root=None: False):
            s, b = w.load()
            self.assertTrue(any('explorer' in e for e in w.check(s, b + '\n[Map](https://theeconomicnode.com/explore/)\n')))

    def test_price_prediction_claim_refused(self):
        s, b = w.load()
        self.assertTrue(w.check(s, b + '\nOur price prediction for 2027 is inside.\n'))

    def test_founder_never_named(self):
        s, b = w.load()
        self.assertTrue(any('founder' in e for e in w.check(s, b + '\nOur founder reads every reply.\n')))


    def test_explorer_link_only_when_live(self):
        orig = w.explorer_live
        try:
            w.explorer_live = lambda root=None: False
            self.assertNotIn('/research/explore/', w.load()[1])
            w.explorer_live = lambda root=None: True
            s, b = w.load()
            self.assertIn(w.EXPLORE_LINE, b)
            self.assertLess(b.index(w.START), b.index(w.EXPLORE_LINE))
            self.assertEqual(w.check(s, b), [])
        finally:
            w.explorer_live = orig

    def test_first_run_is_baseline_only(self):
        with tempfile.TemporaryDirectory() as d:
            calls = []
            subs = lambda since: [{'id': 'a'}, {'id': 'b'}]
            w.run(d, False, dt.date(2026, 12, 17), subs, lambda i, e: calls.append(i), lambda s, b: {'id': 'E', 'status': 'imported'})
            self.assertEqual(calls, [])
            self.assertEqual(set(json.load(open(os.path.join(d, 'welcome', 'sent.json')))), {'a', 'b'})
            subs2 = lambda since: [{'id': 'a'}, {'id': 'b'}, {'id': 'c'}]
            w.run(d, False, dt.date(2026, 12, 18), subs2, lambda i, e: calls.append((i, e)), lambda s, b: {'id': 'E', 'status': 'imported'})
            self.assertEqual(calls, [('c', 'E')])
            w.run(d, False, dt.date(2026, 12, 18), subs2, lambda i, e: calls.append((i, e)), None)
            self.assertEqual(len(calls), 1)

    def test_partial_failure_keeps_record(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'welcome'))
            json.dump({}, open(os.path.join(d, 'welcome', 'sent.json'), 'w'))
            def send(i, e):
                if i == 'y':
                    raise RuntimeError('boom')
            with self.assertRaises(RuntimeError):
                w.run(d, False, dt.date(2026, 12, 18), lambda since: [{'id': 'x'}, {'id': 'y'}], send,
                      lambda s, b: {'id': 'E', 'status': 'imported'})
            self.assertEqual(set(json.load(open(os.path.join(d, 'welcome', 'sent.json')))), {'x'})

    def test_dry_run_sends_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'welcome'))
            json.dump({}, open(os.path.join(d, 'welcome', 'sent.json'), 'w'))
            calls = []
            w.run(d, True, dt.date(2026, 12, 18), lambda since: [{'id': 'c'}], lambda i, e: calls.append(i))
            self.assertEqual(calls, [])

    def test_refuses_non_imported_status(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(RuntimeError):
                w.ensure_email(d, lambda s, b: {'id': 'E', 'status': 'about_to_send'})


class SampleWelcomeTest(unittest.TestCase):
    """The welcome email quotes a real published study and says a person reads every reply (founder, Dec 20, 2026)."""

    def test_quotes_a_real_study(self):
        s, b = w.load()
        self.assertEqual(w.check(s, b), [])
        self.assertNotIn('{{SAMPLE}}', b)
        sj = json.load(open(os.path.join(w.q.ROOT, 'studies', w.SAMPLE_SLUG, 'study.json'), encoding='utf-8'))
        self.assertIn(sj['finding_sentence'], b)
        self.assertIn(sj['does_not_show'], b)

    def test_reply_path_and_unnamed_editor(self):
        b = w.load()[1]
        self.assertIn('A person reads every reply', b)
        self.assertIn('The editor, The Economic Node', b)


if __name__ == '__main__':
    unittest.main()
