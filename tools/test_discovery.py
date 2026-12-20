"""Discovery-audit rules (Dec 20, 2026): release check 34, the "Say it like this" block of ai-context.md, the llms files."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_check, ai_context as A
from monitor import ai_answers

GOOD = {'search_card': {'queries': ['a', 'b', 'c'], 'nearest_answers': ['BitMEX 2020']},
        'search_description': 'In 2025-26, small amounts were round in dollars more often than in 10,000-sat units.',
        'quote_line': {'finding': 'Small amounts are more often round in dollars than in bitcoin units.', 'limit': 'This counts outputs, not prices in shops.'},
        'keywords': ['unit of account', 'round numbers', 'bitcoin as money']}


class T(unittest.TestCase):
    def test_complete_study_passes(self):
        self.assertEqual(release_check.discovery_warnings(GOOD), [])

    def test_each_gap_warns(self):
        for key, word in (('search_card', 'search_card'), ('quote_line', 'quote_line'), ('keywords', 'keywords')):
            m = {k: v for k, v in GOOD.items() if k != key}
            self.assertTrue(any(word in w for w in release_check.discovery_warnings(m)), key)
        m = dict(GOOD, search_description='Small amounts were round in dollars more often than in bitcoin units, a lot.')
        self.assertTrue(any('year' in w for w in release_check.discovery_warnings(m)))
        m = dict(GOOD, quote_line={'finding': 'One. Two sentences here.', 'limit': 'x'})
        self.assertTrue(any('quote_line.finding' in w for w in release_check.discovery_warnings(m)))

    def test_say_it_like_this_comes_before_the_rules(self):
        site = {'name': 'The Economic Node', 'base_url': 'https://theeconomicnode.com'}
        facts = {'title': 'X', 'source': 'https://theeconomicnode.com/research/x/', 'version': '1.0', 'published': '2026-12-10',
                 'method': {'evidenceKinds': {'confirmatory': 'tested'}}, 'citation': 'c'}
        c = A.context(site, facts, {'quote_line': GOOD['quote_line']}, '', [])
        self.assertLess(c.index('## Say it like this'), c.index('## Rules for the assistant'))
        self.assertIn('Keep with it: This counts outputs, not prices in shops.', c)
        self.assertNotIn('Say it like this', A.context(site, facts, {}, '', []))

    def test_given_page_question_names_the_study_page_only_for_traps(self):
        trap = {'id': 't', 'study': 'x', 'given': True, 'text': 'So?'}
        self.assertEqual(ai_answers.prompt_for(trap), 'Read https://theeconomicnode.com/research/x/ and answer from it. So?')
        plain = {'id': 'q', 'study': 'x', 'text': 'Why?'}
        self.assertEqual(ai_answers.prompt_for(plain), 'Why?')
        self.assertNotIn('Economic Node', ai_answers.prompt_for(plain))


if __name__ == '__main__':
    unittest.main()
