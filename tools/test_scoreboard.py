import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scoreboard as S


class T(unittest.TestCase):
    def test_check_clean(self):
        self.assertEqual(S.check(), [])

    def test_counts_add_up(self):
        d, reg = S.load()
        n = S.collections_count(S.rows(d, reg))
        self.assertEqual(sum(n.values()), len(d['entries']))

    def test_no_internal_labels_on_page(self):
        page = S.build()
        for bad in ('P009', 'PF113', 'F113', 'E2.', 'sha256'):
            self.assertNotIn(bad, page)

    def test_forward_needs_ledger_entry(self):
        d, reg = S.load()
        self.assertEqual(d['forward'], [])


if __name__ == '__main__':
    unittest.main()
