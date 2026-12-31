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
        if 'goatcounter.com/counter/' in url:
            assert headers is None and 'start=2027-01-01' in url and 'end=2027-01-31' in url
            if '/counter/TOTAL.json' in url:
                return {'count': '1,234'}
            if '%2Fresearch%2F.json' in url:
                return {'count': '56'}
            return {'count': '7'}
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
            if '/stats/locations' in url:
                return {'stats': [{'id': 'US', 'name': 'United States', 'count': 60},
                                  {'id': 'DE', 'name': 'Germany', 'count': 25}]}
        if 'buttondown.com' in url:
            assert headers['Authorization'] == 'Token bd-key'
            if '/v1/emails/' in url and url.endswith('/analytics'):
                return {'e1': {'recipients': 10, 'deliveries': 10, 'opens': 6, 'clicks': 2, 'unsubscriptions': 1},
                        'e0': {'recipients': 9, 'deliveries': 9, 'opens': 9, 'clicks': 9}}[url.split('/')[-2]]
            if '/v1/emails?' in url:
                return {'next': None, 'results': [{'id': 'e1', 'publish_date': '2027-01-05T14:00:00Z', 'subject': 'S'},
                                                  {'id': 'e0', 'publish_date': '2026-12-28T14:00:00Z'}]}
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
        # TikTok, Instagram, Threads and Facebook are reported on their own, not inside "Other sites" (distribution audit, Dec 31 2026)
        for name, ch in (('tiktok.com', 'TikTok'), ('tiktok', 'TikTok'), ('l.instagram.com', 'Instagram'), ('instagram', 'Instagram'),
                         ('threads.net', 'Threads'), ('threads.com', 'Threads'), ('threads', 'Threads'),
                         ('l.facebook.com', 'Facebook'), ('m.facebook.com', 'Facebook'), ('facebook', 'Facebook')):
            self.assertEqual(R.channel(name), (ch, 'discovery'), name)

    def test_public_counter_without_token(self):
        text = R.run('2027-01-01', '2027-01-31', impact=None, env={}, get=FakeAPI())
        self.assertIn('Visitors this month: 1234 (GoatCounter public counter)', text)
        self.assertIn('Visitors to the research register (/research/): 56', text)
        self.assertIn('| Monthly readers | 1234 |', text)
        self.assertIn('| Share of readers from discovery channels | not connected |', text)   # channels need the token
        self.assertIn('GOATCOUNTER_API_TOKEN', text)
        self.assertIn('Buttondown is not connected', text)
        for head, _ in R.PRIORITIES:
            self.assertIn(head, text)

    def test_unconnected_sources_are_not_guessed(self):
        def down(url, headers=None):
            raise OSError('offline')
        text = R.run('2027-01-01', '2027-01-31', impact=None, env={}, get=down)
        self.assertIn('not connected', text)
        self.assertIn('Could not read: GoatCounter public counter', text)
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
        self.assertIn('Top countries: United States 60 (60%), Germany 25 (25%)', text)
        self.assertIn('Emails sent this month: 1; delivered 10, opened 6 (60%), clicked 2 (20%)', text)   # e0 is December
        self.assertIn('#### Return and sign-up', text)
        self.assertIn('Came back by email: 2 of 4 subscribers', text)

    def test_signup_places_and_guess_taps(self):
        self.assertEqual(R.signup_places({'/research/a/#mid': 2, '/research/a/': 1, '/subscribe/': 3, 'unknown': 1}),
                         {'mid': 2, 'end': 1, 'other': 4})
        L = '\n'.join(R.return_and_signup({'pages': [('guess-a-1', 5), ('/research/a/', 9), ('guess-a-2', 3)]},
                                          {'new_pages': {'/research/a/#mid': 2}, 'returning': 1, 'active': 4},
                                          [{'date': '2027-01-04', 'deliveries': 10, 'opens': 5, 'clicks': 1}]))
        self.assertIn('box inside a study article (removed December 26, 2026, counts only older sign-ups) 2, box at the end of a study article 0, other pages 0', L)
        self.assertIn('guess-a-1 5; guess-a-2 3', L)
        self.assertIn('Email of 2027-01-04: delivered 10, opened 5 (50%), clicked 1 (10%)', L)
        self.assertIn('not connected (Buttondown)', '\n'.join(R.return_and_signup(None, None, None)))

    def test_monthly_snapshot(self):
        import json, tempfile
        impact = {'citations': [], 'stats': [('s', 10, 7)], 'mentions': [], 'credited': [], 'uncredited': [],
                  'challenges': [], 'classified': []}
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, 'monitor', 'audience', '2027-01.json')
            R.run('2027-01-01', '2027-01-31', impact=impact,
                  env={'GOATCOUNTER_API_TOKEN': 'gc-token', 'BUTTONDOWN_API_KEY': 'bd-key'}, get=FakeAPI(), json_out=out)
            raw = open(out).read()
        snap = json.loads(raw)
        self.assertNotIn('@example.org', raw)
        self.assertEqual(snap['month'], '2027-01')
        self.assertEqual(snap['footprint']['readers'], 100)
        self.assertEqual(snap['email']['active'], 4)
        self.assertEqual(snap['email']['totals']['open_rate'], 0.6)
        self.assertEqual(snap['email']['totals']['click_rate'], 0.2)
        self.assertEqual(snap['readers']['countries'][0], ['United States', 60])
        self.assertEqual(snap['downloads']['zenodo'], 7)

    def test_snapshot_without_sources(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, 'a.json')
            R.run('2027-01-01', '2027-01-31', impact=None, env={}, get=FakeAPI(), json_out=out)
            snap = json.load(open(out))
        self.assertIsNone(snap['email'])
        self.assertEqual(snap['readers']['source'], 'public counter')
        self.assertIsNone(snap['readers']['countries'])

    def test_footprint_is_fixed(self):
        self.assertEqual([k for k, _, _ in R.FOOTPRINT], ['readers', 'discovery_share', 'channels_bringing', 'subscribers',
                                                          'email_returning', 'citations', 'downloads', 'reuse'])


if __name__ == '__main__':
    unittest.main()
