import datetime as dt, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spend_guard as G


class SpendGuard(unittest.TestCase):
    def test_allowance_spreads_what_is_left_over_the_nights_left(self):
        self.assertAlmostEqual(G.allowance(0, dt.date(2027, 1, 1)), 60 / 31)
        self.assertAlmostEqual(G.allowance(30, dt.date(2027, 1, 16)), 30 / 16)
        self.assertEqual(G.allowance(75, dt.date(2027, 1, 20)), 0.0)       # over budget: nothing tonight, never negative

    def test_a_spike_is_paid_back_by_quieter_nights(self):
        quiet = G.allowance(10, dt.date(2027, 1, 10)); after_spike = G.allowance(40, dt.date(2027, 1, 10))
        self.assertLess(after_spike, quiet)

    def test_choose_puts_study_pages_first_then_the_cheapest_and_holds_the_rest(self):
        items = [{'page': '/glossary/', 'lang': 'es', 'bytes': 60000}, {'page': '/research/x/', 'lang': 'es', 'bytes': 90000},
                 {'page': '/about/', 'lang': 'es', 'bytes': 30000}]
        send, wait, used = G.choose(items, G.estimate(90000) + G.estimate(30000) + 0.0001)
        self.assertEqual([i['page'] for i in send], ['/research/x/', '/about/'])
        self.assertEqual([i['page'] for i in wait], ['/glossary/'])

    def test_an_item_that_does_not_fit_waits_unless_it_is_the_first_and_half_covered(self):
        big = [{'page': '/glossary/', 'bytes': 200000}]
        self.assertEqual(G.choose(big, G.estimate(200000) * 0.4)[0], [])
        self.assertEqual(len(G.choose(big, G.estimate(200000) * 0.6)[0]), 1)

    def test_no_allowance_sends_nothing(self):
        send, wait, _ = G.choose([{'page': '/a/', 'bytes': 1000}], 0)
        self.assertEqual((send, len(wait)), ([], 1))

    def test_record_cost_uses_the_billed_cache_rates(self):
        d = {'model': 'gpt-6.2-sol', 'cost_usd': 0.5, 'usage': {'prompt_tokens': 20000, 'completion_tokens': 2000,
             'prompt_tokens_details': {'cached_tokens': 10000, 'cache_write_tokens': 0}}}
        self.assertAlmostEqual(G.record_cost(d), (10000 + 1000 + 10000) / 1e6)


if __name__ == '__main__':
    unittest.main()
