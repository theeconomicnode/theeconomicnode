import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shortlink as S


class ShortLinks(unittest.TestCase):
    def test_codes_have_no_numbers(self):
        self.assertEqual(S.code_for({'slug': 'when-fees-rise-bitcoin-clean-ups-get-smaller'}), 'fees-rise')
        self.assertEqual(S.code_for({'slug': 'x', 'short': 'pricing'}), 'pricing')
        self.assertEqual(S.problems({'studies': [{'slug': 'a', 'short': 'f17', 'published': True}]})[0].split(':')[0], 'a')

    def test_duplicates_reported(self):
        reg = {'studies': [{'slug': 'fees-rise-a', 'published': True}, {'slug': 'fees-rise-b', 'published': True}]}
        self.assertEqual(len(S.problems(reg)), 1)

    def test_live_register_clean(self):
        import json
        self.assertEqual(S.problems(json.load(open(os.path.join(S.ROOT, 'studies.json')))), [])


if __name__ == '__main__':
    unittest.main()
