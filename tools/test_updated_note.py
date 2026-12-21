import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import build

LOG = [{'date': '2026-12-10', 'version': '1.0', 'type': 'revision', 'text': 'First published.'},
       {'date': '2026-12-12', 'version': '1.0', 'type': 'editorial', 'text': 'Wording.', 'updated': 'ignored: editorial'},
       {'date': '2026-12-13', 'version': '1.1', 'type': 'revision', 'text': 'Lit.', 'updated': 'Older note.'},
       {'date': '2027-01-05', 'version': '1.1', 'type': 'editorial', 'text': 'Wording only.'},
       {'date': '2027-02-02', 'version': '1.2', 'type': 'correction', 'text': 'Fix.', 'updated': 'A number was corrected.'}]

class UpdatedNote(unittest.TestCase):
    def test_latest_meaningful(self):
        self.assertEqual(build.updated_note({'changelog': LOG}, '2026-12-10'), ('2027-02-02', 'A number was corrected.'))
    def test_wording_only_gives_none(self):
        self.assertIsNone(build.updated_note({'changelog': LOG[:2] + LOG[3:4]}, '2026-12-10'))
    def test_first_release_never(self):
        self.assertIsNone(build.updated_note({'changelog': [dict(LOG[0], updated='x')]}, '2026-12-10'))
    def test_too_long(self):
        with self.assertRaises(SystemExit): build.updated_note({'changelog': [LOG[0], dict(LOG[2], updated='x' * 141)]}, '2026-12-10')
    def test_month_year(self): self.assertEqual(build.month_year('2027-02-02'), 'February 2027')

if __name__ == '__main__': unittest.main()
