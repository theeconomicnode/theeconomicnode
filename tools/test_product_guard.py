import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(__file__))
import product_guard as g


def make(approved):
    d = tempfile.mkdtemp(); json.dump({'approved': approved}, open(os.path.join(d, 'product-approvals.json'), 'w')); return d


class T(unittest.TestCase):
    def test_unapproved_path_fails(self):
        self.assertTrue(g.check(make([]), ['content/products/x/index.html']))
    def test_approved_path_passes(self):
        a = [{'id': 'x', 'paths': ['content/products/x/'], 'approved_utc': '2027-01-02T10:00:00Z', 'founder_message': 'cmsg_abc'}]
        self.assertEqual(g.check(make(a), ['content/products/x/index.html']), [])
    def test_entry_without_message_fails(self):
        a = [{'id': 'x', 'paths': ['static/tools/x/'], 'approved_utc': '2027-01-02'}]
        self.assertTrue(g.check(make(a), []))
    def test_meta_marker_fails(self):
        d = make([]); os.makedirs(os.path.join(d, 'content')); open(os.path.join(d, 'content/calc.html'), 'w').write('<meta name="ten-kind" content="tool">')
        self.assertTrue(g.check(d, ['content/calc.html']))
    def test_ordinary_page_passes(self):
        self.assertEqual(g.check(make([]), ['content/about.html', 'tools/product_guard.py']), [])
    def test_repo_clean(self): self.assertEqual(g.check(), [])


if __name__ == '__main__': unittest.main()
