"""Offline tests for the dormant podcast outreach rules. Run: python3 -m unittest discover -s tools/outreach"""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import podcasts as P

SITE = 'https://theeconomicnode.com'
PUB = {f's{i}' for i in range(8)}
TODAY = dt.date(2027, 3, 1)


def show(i, **kw):
    s = {'id': f'show{i}', 'name': f'Show {i}', 'url': f'https://example.org/{i}', 'category': 'economics',
         'format': 'interview', 'contact': 'booking form', 'contact_source': f'https://example.org/{i}/contact',
         'status': 'active', 'audience_fit': 2, 'priority': False}
    s.update(kw)
    return s


def pitch(i, **kw):
    p = {'show': f'show{i}', '_name': f'show{i}', 'study': 's1', 'angle': 'economics',
         'subject': 'Interview idea: what on-chain data shows about pricing in dollars',
         'body': (f'Hello, we think your listeners would enjoy a conversation about our study {SITE}/research/s1/. '
                  'We offer an audio-only interview of about 45 minutes.\n\nThe Economic Node research team')}
    p.update(kw)
    return p


class PodcastTests(unittest.TestCase):
    def test_dormant_before_eight(self):
        E = P.check_campaign({'kind': 'scheduled'}, [pitch(1)], [show(1)], {'s1'}, TODAY)
        self.assertTrue(any(e.startswith('dormant') for e in E))

    def test_clean_campaign_passes(self):
        self.assertEqual(P.check_shows([show(1)]), [])
        self.assertEqual(P.check_campaign({'kind': 'scheduled'}, [pitch(1)], [show(1)], PUB, TODAY), [])

    def test_voice_and_anonymity(self):
        bad = pitch(1, body=pitch(1)['body'].replace('we think', 'I think'))
        self.assertTrue(any('write as "we"' in e for e in P.check_campaign({'kind': 'scheduled'}, [bad], [show(1)], PUB, TODAY)))
        bad = pitch(1, body=pitch(1)['body'] + ' Our founder would join.')
        self.assertTrue(any('founder' in e for e in P.check_campaign({'kind': 'scheduled'}, [bad], [show(1)], PUB, TODAY)))
        bad = pitch(1, body=pitch(1)['body'].replace('audio-only ', ''))
        self.assertTrue(any('audio' in e for e in P.check_campaign({'kind': 'scheduled'}, [bad], [show(1)], PUB, TODAY)))

    def test_declines_repitch_and_priority(self):
        E = P.check_campaign({'kind': 'scheduled'}, [pitch(1)], [show(1, status='declined')], PUB, TODAY)
        self.assertTrue(any('decline is final' in e for e in E))
        E = P.check_campaign({'kind': 'scheduled'}, [pitch(1)], [show(1, last_pitched=dt.date(2026, 9, 1))], PUB, TODAY)
        self.assertTrue(any('wait 365 days' in e for e in E))
        E = P.check_campaign({'kind': 'priority'}, [pitch(1)], [show(1)], PUB, TODAY)
        self.assertTrue(any('priority' in e for e in E))
        E = P.check_campaign({'kind': 'scheduled'}, [pitch(1, study='unpublished')], [show(1)], PUB, TODAY)
        self.assertTrue(any('not published' in e for e in E))

    def test_schedule_spreads_sends(self):
        shows = [show(i, priority=(i == 9), audience_fit=1 + i % 3) for i in range(15)]
        pitches = [pitch(i) for i in range(15)]
        days = P.schedule(pitches, shows, dt.date(2027, 6, 7))
        self.assertEqual(len(set(days.values())), 15)                       # one a day
        weeks = {}
        for d in days.values():
            self.assertIn(d.weekday(), P.SEND_WEEKDAYS)
            weeks[d.isocalendar()[:2]] = weeks.get(d.isocalendar()[:2], 0) + 1
        self.assertLessEqual(max(weeks.values()), P.MAX_PER_WEEK)
        self.assertGreaterEqual(len(weeks), P.MIN_WEEKS)
        self.assertEqual(min(days, key=days.get), 'show9')                 # priority show first
        small = P.schedule([pitch(1), pitch(2)], [show(1), show(2)], dt.date(2027, 6, 7))
        self.assertNotEqual(*[d.isocalendar()[:2] for d in small.values()])  # even two pitches go in different weeks


if __name__ == '__main__':
    unittest.main()
