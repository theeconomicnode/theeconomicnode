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

    def go(self, d, ids, book, send=None, dry=False, save=None):
        """One run against a pretend Buttondown whose notes live in `book`; returns the ids mailed."""
        mailed = []
        def keep(i, n):
            book[i] = n
            return n
        w.run(d, dry, dt.date(2026, 12, 18), lambda since: [{'id': i} for i in ids], send or (lambda i, e: mailed.append(i)),
              lambda s, b: {'id': 'E', 'status': 'imported'}, lambda i: book.get(i, ''), save or keep)
        return mailed

    def test_once_only_and_nothing_personal_saved(self):
        with tempfile.TemporaryDirectory() as d:
            book = {'sub_a': 'met at a talk'}
            self.assertEqual(self.go(d, ['sub_a', 'sub_b'], book), ['sub_a', 'sub_b'])
            self.assertEqual(self.go(d, ['sub_a', 'sub_b'], book), [])
            self.assertTrue(book['sub_a'].startswith('met at a talk\n' + w.MARK))
            self.assertEqual(os.listdir(os.path.join(d, 'welcome')), ['email.json'])
            self.assertNotIn('sub_', open(os.path.join(d, 'welcome', 'email.json')).read())

    def test_old_record_is_carried_over_then_deleted(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'welcome'))
            old = os.path.join(d, 'welcome', 'sent.json')
            json.dump({'sub_a': {}}, open(old, 'w'))
            book = {}
            self.assertEqual(self.go(d, ['sub_a', 'sub_b'], book, dry=True), [])
            self.assertTrue(os.path.isfile(old))
            self.assertEqual(book, {})
            self.assertEqual(self.go(d, ['sub_a', 'sub_b'], book), ['sub_b'])
            self.assertFalse(os.path.isfile(old))
            self.assertEqual(self.go(d, ['sub_a', 'sub_b'], book), [])

    def test_mark_not_kept_sends_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            sent = []
            with self.assertRaises(RuntimeError):
                self.go(d, ['sub_a'], {}, send=lambda i, e: sent.append(i), save=lambda i, n: '')
            self.assertEqual(sent, [])

    def test_failed_send_is_tried_again(self):
        with tempfile.TemporaryDirectory() as d:
            book = {}
            def fail(kind):
                def send(i, e):
                    raise kind('boom')
                return send
            with self.assertRaises(w.Refused):
                self.go(d, ['sub_a'], book, send=fail(w.Refused))
            self.assertEqual(self.go(d, ['sub_a'], book), ['sub_a'])
            with self.assertRaises(RuntimeError):       # a timeout: it may have gone out, so never again
                self.go(d, ['sub_b'], book, send=fail(TimeoutError))
            self.assertEqual(self.go(d, ['sub_b'], book), [])

    def test_no_id_when_buttondown_is_unreachable(self):
        import types
        class Down(OSError):
            pass
        def down(*a, **kw):
            raise Down('Max retries exceeded with url: /v1/subscribers/sub_abc')
        fake = types.SimpleNamespace(request=down, RequestException=Down)
        with mock.patch.dict(os.environ, {'BUTTONDOWN_API_KEY': 'k'}), mock.patch.dict(sys.modules, {'requests': fake}):
            with self.assertRaises(RuntimeError) as c:
                w.get_notes('sub_abc')
        self.assertNotIn('sub_abc', str(c.exception))
        self.assertTrue(c.exception.__suppress_context__)

    def test_errors_hide_ids_and_addresses(self):
        t = w._private(f'{w.API}/subscribers/sub_123abc/emails/x: {{"detail":"jo.b@example.org (sub_9z) is blocked"}}')
        for bad in ('sub_123abc', 'sub_9z', 'example.org', 'jo.b'):
            self.assertNotIn(bad, t)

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
