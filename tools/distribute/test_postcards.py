"""Tests for the layout rule of post cards (tools/distribute/postcards.py): founder, December 24, 2026, "continue varying
chart design as long as it's still clear". Run: python3 -m unittest tools/distribute/test_postcards.py"""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cards'))
import postcards as P


def card(name, due, picture=None, slug='a', vals=(74, 17), **k):
    c = {'id': name, 'name': name, 'slug': slug, 'due': due, **k}
    if picture:
        c |= {'picture': picture, 'rows': [{'label': 'x', 'value': v, 'big': str(v), 'small': 'y'} for v in vals]}
    return c


class Variety(unittest.TestCase):
    def setUp(self):
        self._due, P._due = P._due, lambda c: c['due']

    def tearDown(self):
        P._due = self._due

    def test_fits_follows_the_shape_of_the_finding(self):
        self.assertEqual(P.fits(card('c', '', 'bars')), ['bars', 'columns', 'units'])
        self.assertEqual(P.fits(card('c', '', 'bars', vals=(2.6, 0.19))), ['bars', 'columns'])       # not whole counts: no units
        self.assertEqual(P.fits(card('c', '', 'bars', whole=True, scale=100)), ['dots', 'bars', 'columns'])
        self.assertEqual(P.fits(card('c', '', 'bars', whole=True, scale=1000)), ['bars', 'columns'])
        self.assertEqual(P.fits(card('c', '', 'dots', total=12)), ['dots'])
        self.assertEqual(P.fits(card('c', '', 'bars', vals=(2.6, 0.19, 0))), ['bars', 'columns'])

    def test_a_third_card_in_a_row_must_change(self):
        cards = [card('one', '2027-02-01', 'bars'), card('two', '2027-02-02', 'bars', slug='b'), card('three', '2027-02-03', 'bars', slug='c')]
        level, msg = P.variety(cards[2], cards)
        self.assertEqual(level, 'FAIL')
        self.assertIn('Use columns or units', msg)
        cards[2]['picture'] = 'columns'
        self.assertIsNone(P.variety(cards[2], cards))

    def test_the_study_s_last_card_counts_too(self):
        cards = [card('one', '2027-02-01', 'columns', slug='s'), card('two', '2027-02-02', 'bars', slug='b'),
                 card('three', '2027-02-03', None, slug='c', sentence='x'), card('four', '2027-02-04', 'columns', slug='s')]
        self.assertEqual(P.pick(cards[3], cards), (['units'], ['bars', 'sentence'], ['columns']))
        self.assertEqual(P.variety(cards[3], cards)[0], 'FAIL')

    def test_a_finding_only_one_layout_fits_may_repeat(self):
        cards = [card('one', '2027-02-01', 'dots', total=12), card('two', '2027-02-02', 'dots', total=12, slug='b')]
        self.assertIsNone(P.variety(cards[1], cards))

    def test_when_every_layout_was_just_used_only_the_last_one_is_barred(self):
        cards = [card('one', '2027-02-01', 'bars', vals=(2.6, 1)), card('two', '2027-02-02', 'columns', slug='b'),
                 card('three', '2027-02-03', 'columns', slug='c', vals=(2.6, 1))]
        self.assertEqual(P.pick(cards[2], cards)[0], ['bars'])
        self.assertEqual(P.variety(cards[2], cards)[0], 'FAIL')

    def test_cards_queued_before_the_rule_only_warn_and_sent_ones_are_left_alone(self):
        soon = [card('one', '2998-01-01', 'bars'), card('two', '2998-01-02', 'bars', slug='b'), card('three', '2998-01-03', 'bars', slug='c')]
        old, P.VARIETY_FROM = P.VARIETY_FROM, '2999-01-01'
        try:
            self.assertEqual(P.variety(soon[2], soon)[0], 'warn')
        finally:
            P.VARIETY_FROM = old
        sent = [card('one', '2026-12-01', 'bars'), card('two', '2026-12-02', 'bars', slug='b'), card('three', '2026-12-03', 'bars', slug='c')]
        self.assertIsNone(P.variety(sent[2], sent))


if __name__ == '__main__':
    unittest.main()
