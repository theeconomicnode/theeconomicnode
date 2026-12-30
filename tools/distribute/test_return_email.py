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
        self.assertIn('a person reads each reply', body)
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

    def test_generic_labels_are_not_a_correction_notice_but_the_record_stays_linked(self):
        for why in ('Error corrected.', 'Error corrected, with disclosure.', 'Accuracy and editorial clarity.', 'Wording brought in line with the evidence.',
                    'Wording and rounding brought in line with the evidence.'):
            sj = {'changelog': [{'type': 'correction', 'date': '2026-12-28', 'why': why}]}
            self.assertIsNone(d.got_wrong(sj), why); self.assertTrue(d.corrected(sj, '2026-12-21'))
        self.assertFalse(d.corrected({'changelog': [{'type': 'revision', 'date': '2026-12-28', 'why': 'Editorial clarity.'}]}, '2026-12-21'))
        before = {'type': 'correction', 'date': '2026-12-21', 'why': 'Pre-publication correction.'}
        first = {'type': 'revision', 'date': '2026-12-21', 'text': 'First published.'}
        self.assertFalse(d.corrected({'changelog': [before, first]}, '2026-12-21'))   # fixed before anyone read it
        self.assertTrue(d.corrected({'changelog': [first, before]}, '2026-12-21'))
        _, body = d.compose([dict(ITEM, corrected=True)], TODAY, email=True)
        self.assertNotIn('got wrong', body); self.assertIn('https://theeconomicnode.com/corrections/#x', body)
        _, body = d.compose([ITEM], TODAY, email=True)
        self.assertNotIn('/corrections/', body)

    def test_only_whole_standalone_thoughts(self):
        for t in ('If you move bitcoin on its main network, two things set the fee. One is size.',
                  'When you see Bitcoin activity described by coin size, remember two things. Big coins moving is not big holders.'):
            self.assertIsNone(d.for_you_line({'for_you': t}))
        self.assertEqual(d.for_you_line({'for_you': "This study can't tell you what anything is priced in. More."}), "This study can't tell you what anything is priced in.")
        self.assertTrue(d.for_you_line({'for_you': 'If fees matter to you, there are two ways to pay less: wait, or send fewer coins.'}))
        _, body = d.compose([dict(ITEM, why='Mostly no: sales come before the one-year mark.', for_you='A tax rule is a price on patience.')], TODAY, email=True)
        self.assertIn('**What this means for you.** A tax rule', body); self.assertNotIn('Why it matters', body)
        self.assertEqual(d.limit_line('who owns the small coins.'), "**This study doesn't show** who owns the small coins.")
        self.assertEqual(d.limit_line('These are amounts.'), "**What it doesn't show.** These are amounts.")
        _, body = d.compose([dict(ITEM, why='Waiting has a price.', for_you='This is a longer sentence about you.')], TODAY, email=True)
        self.assertIn('**Why it matters.** Waiting has a price.', body); self.assertNotIn('What this means for you', body)


if __name__ == '__main__':
    unittest.main()
