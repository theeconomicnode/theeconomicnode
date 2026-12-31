import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daily_audit as D  # noqa: E402

UTC = dt.timezone.utc


class DailyAuditTests(unittest.TestCase):
    def test_cron_matches(self):
        self.assertTrue(D.cron_matches('29 9 * * *', dt.datetime(2026, 12, 12, 9, 29, tzinfo=UTC)))
        self.assertTrue(D.cron_matches('30 13 * * 1', dt.datetime(2026, 12, 14, 13, 30, tzinfo=UTC)))
        self.assertFalse(D.cron_matches('30 13 * * 1', dt.datetime(2026, 12, 15, 13, 30, tzinfo=UTC)))

    def test_due_slot_needs_grace(self):
        now = dt.datetime(2026, 12, 12, 10, 0, tzinfo=UTC)
        self.assertEqual(D.due_slot(['29 9 * * *'], now), dt.datetime(2026, 12, 11, 9, 29, tzinfo=UTC))
        self.assertEqual(D.due_slot(['29 9 * * *'], now + dt.timedelta(hours=3)), dt.datetime(2026, 12, 12, 9, 29, tzinfo=UTC))

    def test_every_scheduled_workflow_is_found(self):
        self.assertIn('distribution-publish.yml', D.workflow_crons())

    def test_a_broken_translation_check_is_not_clean(self):
        from unittest import mock
        done = lambda code, out='', err='': mock.Mock(returncode=code, stdout=out, stderr=err)
        with mock.patch.object(D.subprocess, 'run', return_value=done(1, err='Traceback\nKeyError: x')):
            self.assertIn('KeyError: x', D.check_translations()[0])
        with mock.patch.object(D.subprocess, 'run', return_value=done(0, 'Translation not published: /es/a/ is incomplete')):
            self.assertEqual(len(D.check_translations()), 1)
        with mock.patch.object(D.subprocess, 'run', return_value=done(0, 'all fine')):
            self.assertEqual(D.check_translations(), [])

    def test_a_hold_is_listed_once_its_slot_has_passed(self):
        import json, tempfile
        now = dt.datetime(2026, 12, 30, 12, 0, tzinfo=UTC)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(D.check_holds(d, now), [])
            h = lambda due: {'since': '2026-12-29T09:00:00+00:00', 'due': due, 'reason': 'outside review F1 (major)'}
            json.dump({'late': h('2026-12-30T09:00:00+00:00'), 'soon': h('2026-12-31T09:00:00+00:00')}, open(f'{d}/holds.json', 'w'))
            out = D.check_holds(d, now)
        self.assertEqual(len(out), 1)
        self.assertIn('late: held since 2026-12-29', out[0])

    def test_report_shape(self):
        rep = {'date': '2026-12-12', 'time': 't', 'problems': 0, 'checks': {'posts': {'status': 'ok', 'items': []}}}
        self.assertIn('all clear', D.markdown(rep))


if __name__ == '__main__':
    unittest.main()
