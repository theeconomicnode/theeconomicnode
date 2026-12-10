import datetime as dt, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank as B
import reshare as R

SLUG = 's1'
BANKS = [{'slug': SLUG, 'post': [{'id': 'a'}, {'id': 'b', 'reshare_of': 'announcement'}]}]
TODAY = dt.date(2027, 3, 1)


def rec(pid, days_ago, likes, visual='chart'):
    when = dt.datetime.combine(TODAY - dt.timedelta(days=days_ago), dt.time(14, 50), dt.timezone.utc)
    return {'post': pid, 'platform': 'bluesky', 'scheduled': when.isoformat(), 'counts': {'likes': likes},
            'urls': [f'https://bsky.app/{pid}'], 'labels': {'visual': visual}}


class Reshare(unittest.TestCase):
    def test_picks_top_post_in_window(self):
        snap = [rec(f'2026-12-10-{SLUG}-bank-a', 70, 40), rec('x1', 70, 1), rec('x2', 70, 2), rec('x3', 10, 3)]
        c = R.candidates(snap, BANKS, TODAY)
        self.assertEqual([(x['slug'], x['reshare_of']) for x in c], [(SLUG, 'a')])

    def test_skips_young_old_weak_textonly_and_already_reshared(self):
        snap = [rec(f'2026-12-10-{SLUG}-bank-a', 30, 40), rec(f'2026-12-10-{SLUG}-thread', 70, 40),
                rec(f'2026-12-11-{SLUG}-bank-c', 70, 40, visual='none'), rec(f'2026-12-12-{SLUG}-discovery', 70, 2)]
        self.assertEqual(R.candidates(snap, BANKS, TODAY), [])

    def test_bank_check_rules_for_reshares(self):
        page = 'Ten per cent. 10.9% and 0.4%.'
        url = 'https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/'
        base = {'slug': 'does-anyone-price-in-bitcoin', '_path': 'x'}
        posts = [{'id': f'p{i}', 'type': 'method', 'priority': 'high', 'status': 'initial' if i < 3 else 'reserve',
                  'text': f'unique words number {i} ' * (i + 1) + url, 'claims': [{'claim': 'c', 'support': 's'}]} for i in range(6)]
        bad = {'id': 'r1', 'type': 'method', 'priority': 'high', 'status': 'initial', 'reshare_of': 'nope',
               'text': 'fresh angle entirely ' + url, 'claims': [{'claim': 'c', 'support': 's'}]}
        errs = B.check({**base, 'post': posts + [bad]}, page=page, ann='')
        self.assertTrue(any('reshare_of must name' in e for e in errs))
        self.assertTrue(any('status reserve' in e for e in errs))
        self.assertTrue(any('chart or card' in e for e in errs))
        self.assertFalse(any('candidates; the standard' in e for e in errs))


if __name__ == '__main__':
    unittest.main()
