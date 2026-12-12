"""Tests for the content bank (bank.py, PLAYBOOK.md section 7d)."""
import copy, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank as B  # noqa: E402

REAL = os.path.join(B.BANK, 'does-anyone-price-in-bitcoin.toml')


@unittest.skipUnless(os.path.isfile(REAL), 'study #1 bank not present')
class BankTests(unittest.TestCase):
    def setUp(self):
        self.b = B.load(REAL)
        self.page = B.page_text(self.b['slug'])

    def errs(self, b):
        return B.check(b, page=self.page, ann='')

    def test_study_one_bank_passes(self):
        self.assertEqual(self.errs(self.b), [])

    def test_figure_not_on_page_is_refused(self):
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x['id'] == 'size-paradox')
        p['text'] = p['text'].replace('10.9%', '12.9%')
        self.assertTrue(any('not on the published page: 12.9%' in e for e in self.errs(b)))

    def test_card_figures_checked(self):
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x['id'] == 'definition')
        p['card']['series'][0]['values'] = [3.9, 2.0, 7.7]
        self.assertTrue(any('card has figures' in e for e in self.errs(b)))

    def test_counts_enforced(self):
        b = copy.deepcopy(self.b)
        for p in b['post']:
            if p.get('use') != 'announcement':
                p['status'] = 'initial'
        self.assertTrue(any('marked initial' in e for e in self.errs(b)))
        b['post'] = b['post'][:4]
        self.assertTrue(any('candidates' in e for e in self.errs(b)))

    def test_repetition_refused(self):
        b = copy.deepcopy(self.b)
        a, c = [x for x in b['post'] if x.get('text')][:2]
        c['text'] = a['text']
        self.assertTrue(any('overlap' in e for e in self.errs(b)))
        self.assertTrue(any('repeats the announcement' in e for e in B.check(self.b, page=self.page, ann=a['text'])))

    def test_link_required_and_x_without_link(self):
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x['id'] == 'definition')
        p['text'] = p['text'].rsplit('\n', 1)[0]
        p['x_text'] += ' https://theeconomicnode.com/'
        e = self.errs(b)
        self.assertTrue(any('must end with the study link' in x for x in e))
        self.assertTrue(any('x_text goes without the link' in x for x in e))

    def test_fill_includes_today_before_the_window(self):
        import datetime as dt
        utc = dt.timezone.utc
        self.assertEqual(B.first_fill_day(dt.datetime(2026, 12, 12, 9, 50, tzinfo=utc)), dt.date(2026, 12, 12))
        self.assertEqual(B.first_fill_day(dt.datetime(2026, 12, 12, 13, 0, tzinfo=utc)), dt.date(2026, 12, 13))

    def test_numbers_ignores_small_counting_digits(self):
        self.assertEqual(B.numbers('3 checks found 10.9% in 2025'), ['10.9%', '2025'])


if __name__ == '__main__':
    unittest.main()
