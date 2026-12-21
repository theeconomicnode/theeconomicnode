"""Tests for the return and warmth levers in the weekly email (digest.py): next question, reply line,
editor sign-off, and the correction line read only from the corrections record."""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import digest as d  # noqa: E402

ITEM = {'id': 'study:x:v1', 'kind': 'study', 'title': 'A title', 'date': '2026-12-21', 'version': 1, 'url': 'https://theeconomicnode.com/research/x/',
        'file': 'studies/x', 'slug': 'x', 'question': 'Do people wait a year to cut their tax?', 'for_you': None, 'got_wrong': None,
        'short_answer': 'Mostly no.', 'finding': 'Mostly no, sales come before the one-year mark.', 'why': None, 'limitation': 'It shows coins, not people.', 'chart': None}
TODAY = dt.date(2026, 12, 21)


class ReturnEmailTest(unittest.TestCase):
    def test_reply_path_next_question_and_signoff_only_in_the_email(self):
        _, mirror = d.compose([ITEM], TODAY)
        self.assertNotIn('hit reply', mirror)
        _, body = d.compose([ITEM], TODAY, next_q='Do big amounts move more than small ones?', email=True)
        self.assertIn('**Coming up:** Do big amounts move more than small ones?', body)
        self.assertIn('A person reads every reply', body)
        self.assertTrue(body.split(d.FOOTER_START)[0].rstrip().endswith('The editor, The Economic Node\n\n---'))
        self.assertEqual(d.plain_errors(d.reader_text(body)), [])

    def test_no_next_question_line_when_none_is_booked(self):
        _, body = d.compose([ITEM], TODAY, next_q=None, email=True)
        self.assertNotIn('Coming up', body)

    def test_signoff_names_nobody(self):
        self.assertNotIn('ounder', ' '.join(d.SIGN_OFF) + d.REPLY_LINE)

    def test_correction_line_only_from_the_record(self):
        self.assertIsNone(d.got_wrong({}))
        self.assertIsNone(d.got_wrong({'changelog': [{'type': 'revision', 'date': '2026-12-01', 'why': 'We reworded a heading.'}]}))
        self.assertEqual(d.got_wrong({'changelog': [{'type': 'correction', 'date': '2026-12-01', 'why': 'We counted one coin twice.'},
                                                    {'type': 'correction', 'date': '2026-11-01', 'why': 'An older mistake.'}]}),
                         'We counted one coin twice.')
        self.assertIsNone(d.got_wrong({'changelog': [{'type': 'correction', 'date': '2026-12-01', 'why': 'The p009c timestamp shift in the holdout rerun was fixed. Also other things.'}]}))
        _, mirror = d.compose([dict(ITEM, got_wrong='We counted one coin twice.')], TODAY)
        self.assertNotIn('got wrong', mirror)
        _, body = d.compose([dict(ITEM, got_wrong='We counted one coin twice.')], TODAY, email=True)
        self.assertIn('**What we got wrong along the way.** We counted one coin twice.', body)




if __name__ == '__main__':
    unittest.main()
