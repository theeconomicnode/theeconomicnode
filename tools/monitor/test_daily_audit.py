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

    def test_report_shape(self):
        rep = {'date': '2026-12-12', 'time': 't', 'problems': 0, 'checks': {'posts': {'status': 'ok', 'items': []}}}
        self.assertIn('all clear', D.markdown(rep))


if __name__ == '__main__':
    unittest.main()
