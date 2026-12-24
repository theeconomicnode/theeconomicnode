"""Tests for the picture card (tools/cards/card.py picture_card). Run: python3 -m pytest tools/cards -q"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import card as C

BASE = {'title': 'More bitcoin now stays where it is', 'sub': 'Of every 100 bitcoin, how many had not moved',
        'limit': 'We cannot see why, or who owns it.', 'source': 'A study', 'url': 'https://theeconomicnode.com/research/x/'}


def rows(*vals):
    return [{'label': f'Row {i}', 'value': v, 'big': f'about {v}', 'small': 'of every 100'} for i, v in enumerate(vals)]


class PictureCard(unittest.TestCase):
    def test_dots_fill_the_count(self):
        doc, size, alt = C.picture_card({**BASE, 'picture': 'dots', 'rows': rows(21, 39)})
        self.assertEqual(size, (1200, 675))
        self.assertEqual(doc.count(f'fill="{C.SERIES[0]}"'), 60)
        self.assertEqual(doc.count('<circle'), 200)
        self.assertIn('about 21 of every 100', alt)

    def test_small_total_is_one_dot_each(self):
        doc, _, alt = C.picture_card({**BASE, 'picture': 'dots', 'total': 12, 'rows': rows(12, 8)})
        self.assertEqual(doc.count('<circle'), 24)
        self.assertEqual(doc.count(f'fill="{C.SERIES[0]}"'), 20)
        self.assertIn('Rows of 12 dots', alt)

    def test_track_only_when_the_scale_is_the_whole(self):
        part = C.picture_card({**BASE, 'picture': 'bars', 'scale': 80, 'rows': rows(74, 17)})[0]
        whole = C.picture_card({**BASE, 'picture': 'bars', 'scale': 100, 'whole': True, 'rows': rows(2, 22)})[0]
        self.assertIn('background:transparent', part)
        self.assertNotIn('background:transparent', whole)

    def test_zero_draws_no_bar_and_values_stay_on_the_scale(self):
        doc = C.picture_card({**BASE, 'picture': 'bars', 'scale': 4, 'rows': rows(2.7, 0)})[0]
        self.assertIn('width:0px', doc)
        with self.assertRaises(SystemExit):
            C.picture_card({**BASE, 'picture': 'bars', 'scale': 10, 'rows': rows(22, 2)})
        with self.assertRaises(SystemExit):
            C.picture_card({**BASE, 'picture': 'bars', 'rows': rows(22, 2)})


class ArticleLink(unittest.TestCase):
    """Founder, December 24, 2026: the grey line bottom left of a graphic is a link to the article, not a note."""
    SLUG = 'small-bitcoin-coins-are-spent-more-often'

    def test_a_study_page_gives_its_short_address(self):
        import shortlink
        link = C.article_link(f'https://theeconomicnode.com/research/{self.SLUG}/')
        self.assertEqual(link, f'theeconomicnode.com/s/{shortlink.code(self.SLUG)}')

    def test_any_other_page_gives_its_own_address(self):
        self.assertEqual(C.article_link('https://theeconomicnode.com/statistics/'), 'theeconomicnode.com/statistics')
        self.assertEqual(C.article_link('https://theeconomicnode.com/research/not-a-study/'), 'theeconomicnode.com/research/not-a-study')

    def test_every_card_prints_the_link_and_no_source_note(self):
        url = f'https://theeconomicnode.com/research/{self.SLUG}/'
        link = C.article_link(url)
        pic, _, alt = C.picture_card({**BASE, 'url': url, 'picture': 'dots', 'rows': rows(21, 39)})
        sen = C.sentence_card({'sentence': 'On Bitcoin, small coins were spent more often.', 'title': 'A study', 'url': url})[0]
        dis = C.discovery_card({'number': '14 times', 'sentence': 'On Bitcoin, small coins were spent more often.',
                                'caveat': 'who owns them.', 'title': 'A study', 'url': url})[0]
        for doc in (pic, sen, dis):
            self.assertIn('>' + link + '</div>', doc)
            self.assertNotIn('Source:', doc)
        self.assertIn('Source: A study', alt)   # the alt text still names the source: a changed alt would need a new post review


if __name__ == '__main__':
    unittest.main()
