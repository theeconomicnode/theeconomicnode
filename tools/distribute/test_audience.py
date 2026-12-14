"""Tests for audience.py (no network): python3 -m unittest discover -s tools/distribute -p 'test_*.py'"""
import datetime as dt, json, os, re, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audience as A
import follows as F

NOW = dt.datetime(2026, 12, 11, 9, 30, tzinfo=dt.timezone.utc)


def write(path, rows):
    with open(path, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')


def disc(i, signal='topic', x='econ%d', cats=('economics', 'academic'), followers=900):
    return {'date': F.iso(NOW), 'platform': 'bluesky', 'id': f'did:plc:{i}', 'handle': f'p{i}.bsky.social',
            'name': f'Person {i}', 'url': '', 'categories': list(cats), 'signal': signal, 'source': 'bitcoin fees',
            'evidence': f'https://bsky.app/profile/p{i}/post/{i}', 'followers': followers,
            'x_handle': (x % i) if x else None, 'excerpt': 'Bitcoin fees and the economics of small payments'}


class Queue(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.cfg = F.load_config()

    def test_ranked_capped_and_never_repeated(self):
        write(os.path.join(self.d, 'discovered.jsonl'), [disc(i) for i in range(30)] + [disc(99, 'cited')])
        rows, st = A.build_queue(self.cfg, self.d, set(), NOW)
        self.assertEqual(len(rows), 20)
        self.assertEqual(rows[0]['handle'], 'econ99')           # cited us: ranked first
        again, _ = A.build_queue(self.cfg, self.d, set(), NOW)   # same day: same list
        self.assertEqual([r['handle'] for r in again], [r['handle'] for r in rows])
        nxt, _ = A.build_queue(self.cfg, self.d, set(), NOW + dt.timedelta(days=1))
        self.assertTrue(set(r['handle'] for r in nxt).isdisjoint(r['handle'] for r in rows))
        self.assertEqual(len(nxt), 11)

    def test_instagram_threads_tiktok_lists(self):
        rows = []
        for i in range(8):
            r = disc(i)
            r['hand_handles'] = {'instagram': f'ig.econ{i}', 'tiktok': f'tt_econ{i}'}
            rows.append(r)
        write(os.path.join(self.d, 'discovered.jsonl'), rows)
        write(os.path.join(self.d, 'threads-research.jsonl'),
              [{'handle': '@money.writer', 'name': 'Money Writer', 'why': 'writes on monetary history', 'evidence': 'u',
                'category': 'writing', 'score': 3, 'date': '2026-12-11'}])
        ig, _ = A.build_queue(self.cfg, self.d, {('instagram', 'ig.econ0')}, NOW, 'instagram')
        self.assertEqual(len(ig), 5)                               # [hand_queue] instagram = 5
        self.assertNotIn('ig.econ0', [r['handle'] for r in ig])    # vetoed
        th, _ = A.build_queue(self.cfg, self.d, set(), NOW, 'threads')
        self.assertEqual([r['handle'] for r in th], ['money.writer'])
        tt, st = A.build_queue(self.cfg, self.d, set(), NOW, 'tiktok')
        md = A.queue_markdown(tt, st, 'tiktok')
        self.assertIn('https://www.tiktok.com/@tt_econ', md)
        self.assertTrue(os.path.isfile(os.path.join(self.d, 'instagram-recommended.jsonl')))
        xrows, xs = A.build_queue(self.cfg, self.d, set(), NOW)
        text = A.report(F.Store(self.d), xrows, xs, {}, NOW, {}, [], hand={'threads': (th, {'candidates': 1})})
        self.assertIn('### Threads: accounts to follow by hand', text)
        self.assertIn('https://www.threads.com/@money.writer', text)

    def test_screen_drops_spam_and_price_talk(self):
        spam = dict(disc(1), excerpt='Live SOL airdrop! Claim your bitcoin allocation now')
        price = dict(disc(2), excerpt='Bitcoin is back above $47,000 tonight')
        good = disc(3)
        write(os.path.join(self.d, 'discovered.jsonl'), [spam, price, good])
        rows, _ = A.build_queue(self.cfg, self.d, set(), NOW)
        self.assertEqual([r['handle'] for r in rows], ['econ3'])

    def test_weak_and_vetoed_left_out(self):
        write(os.path.join(self.d, 'discovered.jsonl'), [disc(1, cats=(), followers=99999), disc(2), disc(3, x=None)])
        rows, _ = A.build_queue(self.cfg, self.d, {('x', 'econ2')}, NOW)
        self.assertEqual(rows, [])

    def test_research_file_and_bad_handles(self):
        write(os.path.join(self.d, 'x-research.jsonl'), [
            {'handle': '@Good_One', 'name': 'Good', 'why': 'monetary historian', 'category': 'history', 'score': 4},
            {'handle': 'not a handle!', 'score': 5}])
        rows, _ = A.build_queue(self.cfg, self.d, set(), NOW)
        self.assertEqual([r['handle'] for r in rows], ['good_one'])

    def test_markdown_links(self):
        write(os.path.join(self.d, 'discovered.jsonl'), [disc(1)])
        rows, st = A.build_queue(self.cfg, self.d, set(), NOW)
        md = A.queue_markdown(rows, st)
        self.assertRegex(md, r'^1\. \[Person 1 \(@econ1\)\]\(https://x\.com/econ1\) · ')

    def test_report_sections(self):
        write(os.path.join(self.d, 'discovered.jsonl'), [disc(1)])
        st = F.Store(self.d)
        rows, xs = A.build_queue(self.cfg, self.d, set(), NOW)
        text = A.report(st, rows, xs, {}, NOW, {'a/b': {'status': 'verified'}}, [{'status': 'opened'}])
        for h in ('## A. X', '## B. Bluesky and Nostr', '## C. Directories', '## D. What is working'):
            self.assertIn(h, text)

    def test_never_calls_x(self):
        src = open(os.path.join(os.path.dirname(A.__file__), 'audience.py'), encoding='utf-8').read()
        self.assertNotRegex(src, r'api\.x\.com|api\.twitter\.com|x_access_token')


if __name__ == '__main__':
    unittest.main()
