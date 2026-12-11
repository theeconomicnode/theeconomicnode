"""Tests for readers.py: channel classification, the report's five priorities, the footprint, and that no source
without a key is guessed. python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readers as R  # noqa: E402


class FakeAPI:
    def __init__(self):
        self.calls = []

    def __call__(self, url, headers=None):
        self.calls.append((url, headers))
        if 'goatcounter.com' in url:
            assert headers['Authorization'] == 'Bearer gc-token'
            if '/stats/toprefs' in url:
                return {'stats': [{'name': 'bsky.app', 'count': 40, 'ref_scheme': 'h'},
                                  {'name': 'www.google.com', 'count': 30, 'ref_scheme': 'h'},
                                  {'name': 'buttondown.com', 'count': 10, 'ref_scheme': 'h'},
                                  {'name': 'x', 'count': 5, 'ref_scheme': 'c'},
                                  {'name': 'kaggle.com', 'count': 5, 'ref_scheme': 'h'}], 'more': False}
            if '/stats/hits' in url:
                return {'hits': [{'path': '/research/', 'count': 12}, {'path': '/research/a-study/', 'count': 50},
                                 {'path': '/', 'count': 60}]}
            if '/stats/total' in url:
                return {'total': 100}
        if 'buttondown.com' in url:
            assert headers['Authorization'] == 'Token bd-key'
            if 'date__start' in url:
                return {'count': 3, 'next': None, 'results': [
                    {'email_address': 'a@example.org', 'utm_source': 'bluesky', 'utm_campaign': '/research/a-study/'},
                    {'email_address': 'b@example.org', 'utm_source': '', 'referrer_url': 'https://theeconomicnode.com/subscribe/'},
                    {'email_address': 'c@example.org', 'utm_source': 'google.com', 'utm_campaign': '/subscribe/'}]}
            if 'unsubscribed' in url:
                return {'count': 1, 'next': None, 'results': [{'unsubscription_date': '2027-01-09T10:00:00Z'}]}
            return {'count': 4, 'next': None, 'results': [
                {'last_open_date': '2027-01-05T00:00:00Z'}, {'last_click_date': '2027-01-06T00:00:00Z'},
                {'last_open_date': '2026-11-01T00:00:00Z'}, {}]}
        raise AssertionError(url)


class ReaderTests(unittest.TestCase):
    def test_channels(self):
        self.assertEqual(R.channel('bsky.app'), ('Bluesky', 'discovery'))
        self.assertEqual(R.channel('t.co'), ('X', 'discovery'))
        self.assertEqual(R.channel('https://www.google.com/'), ('Search engines', 'discovery'))
        self.assertEqual(R.channel('scholar.google.com')[0], 'Scholarly indexes')
        self.assertEqual(R.channel('huggingface.co')[0], 'Data and code sites')
        self.assertEqual(R.channel('buttondown.com'), ('Newsletter (email)', 'follower'))
        self.assertEqual(R.channel('feedly.com')[1], 'follower')
        self.assertEqual(R.channel(''), ('Direct (typed, bookmarked or unknown)', 'follower'))
        self.assertEqual(R.channel('example.net'), R.OTHER)

    def test_unconnected_sources_are_not_guessed(self):
        text = R.run('2027-01-01', '2027-01-31', impact=None, env={}, get=FakeAPI())
        self.assertIn('not connected', text)
        self.assertIn('GOATCOUNTER_API_TOKEN', text)
        for head, _ in R.PRIORITIES:
            self.assertIn(head, text)
        self.assertIn('Footprint (reported at 8 studies)', text)

    def test_full_report(self):
        api = FakeAPI()
        impact = {'citations': [('s', 't', 2027, 'doi')], 'stats': [('s', 10, 7)], 'mentions': [], 'credited': ['r'],
                  'uncredited': [], 'challenges': [], 'classified': []}
        text = R.run('2027-01-01', '2027-01-31', impact=impact,
                     env={'GOATCOUNTER_API_TOKEN': 'gc-token', 'BUTTONDOWN_API_KEY': 'bd-key'}, get=api)
        self.assertIn('| Bluesky | discovery | 40 | 40% | 1 |', text)
        self.assertIn('| X | discovery | 5 | 5% | 0 |', text)          # a campaign ref (?ref=x) counts as X
        self.assertIn('Direct (typed, bookmarked or unknown) | follower | 10 |', text)   # visitors without a referrer row
        self.assertIn('Discovery channels: 80 visitors (80%)', text)
        self.assertIn('4 active subscribers; 3 new and 1 unsubscribed', text)
        self.assertIn('(opened or clicked this month): 2, of whom 1 clicked', text)
        self.assertIn('"Get the next finding" box: 1', text)
        self.assertIn('| Dataset downloads | 7 |', text)
        self.assertIn('| Monthly readers | 100 |', text)
        self.assertNotIn('@example.org', text)                          # aggregates only

    def test_footprint_is_fixed(self):
        self.assertEqual([k for k, _, _ in R.FOOTPRINT], ['readers', 'discovery_share', 'channels_bringing', 'subscribers',
                                                          'email_returning', 'citations', 'downloads', 'reuse'])


if __name__ == '__main__':
    unittest.main()
