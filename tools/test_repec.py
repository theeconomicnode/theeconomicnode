"""Tests for tools/repec.py: python3 -m unittest tools/test_repec.py"""
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repec  # noqa: E402

S = {'name': 'The Economic Node', 'tagline': 'Independent research into Bitcoin as an economic system.',
     'base_url': 'https://theeconomicnode.com', 'contact_email': 'research@theeconomicnode.com'}
REG = {'studies': [
    {'id': '1', 'slug': 'a', 'kind': 'study', 'title': 'A?', 'published': True, 'date': '2026-12-10', 'version': '1.0',
     'doi': '10.5281/zenodo.1', 'summary': 'Line one.\nKeywords: not a field'},
    {'id': '2', 'slug': 'b', 'kind': 'research-note', 'title': 'B', 'published': False, 'date': '2026-12-11'},
    {'id': 'm1', 'slug': 'c', 'kind': 'methods-note', 'title': 'C', 'published': True, 'date': '2026-12-09'}]}


class RepecTests(unittest.TestCase):
    def test_nothing_without_a_code(self):
        with tempfile.TemporaryDirectory() as out:
            self.assertEqual(repec.build(out, S, REG), [])
            self.assertFalse(os.path.exists(os.path.join(out, 'RePEc')))

    def test_archive_series_and_published_findings_only(self):
        with tempfile.TemporaryDirectory() as out, tempfile.TemporaryDirectory() as root:
            files = {os.path.relpath(f, out) for f in repec.build(out, S, REG, code='ten', root=root)}
            self.assertIn('RePEc/ten/tenarch.redif', files)
            self.assertIn('RePEc/ten/tenseri.redif', files)
            self.assertIn('RePEc/ten/wpaper/ten-1.redif', files)
            self.assertNotIn('RePEc/ten/wpaper/ten-2.redif', files)   # unpublished
            self.assertNotIn('RePEc/ten/wpaper/ten-m1.redif', files)  # methods notes are not findings
            for d in ('RePEc', 'RePEc/ten', 'RePEc/ten/wpaper'):
                self.assertIn(f'{d}/index.html', files)               # GitHub Pages has no directory listing
            p = open(os.path.join(out, 'RePEc/ten/wpaper/ten-1.redif')).read()
            self.assertIn('Handle: RePEc:ten:wpaper:1\n', p)
            self.assertIn('Author-Name: The Economic Node\n', p)
            self.assertIn('DOI: 10.5281/zenodo.1', p)
            # a value never spills onto a line that ReDIF would read as a new field
            self.assertFalse(any(l.startswith('Keywords: not') for l in p.splitlines()))
            self.assertIn('ten-1.redif', open(os.path.join(out, 'RePEc/ten/wpaper/index.html')).read())

    def test_bad_code_refused(self):
        with tempfile.TemporaryDirectory() as out:
            with self.assertRaises(ValueError):
                repec.build(out, S, REG, code='te')


if __name__ == '__main__':
    unittest.main()
