import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import study_pdf as S

PAGE = ('<html><head><meta name="citation_title" content="T"></head><body><nav>n</nav>'
        '<details><summary>Layer 2</summary>x</details><details open>y</details><script>z()</script>'
        '<a class="cbtn" href="cite.bib" download>BibTeX</a></body></html>')


class StudyPdf(unittest.TestCase):
    def test_print_copy_opens_layers_and_drops_scripts(self):
        doc = S.print_copy(PAGE)
        self.assertEqual(doc.count('<details open'), 2)
        self.assertNotIn('<script', doc)
        self.assertIn('id="print-pdf"', doc)

    def test_tag_page_is_idempotent(self):
        once = S.tag_page(PAGE, 'slug', 'https://example.org')
        self.assertIn('<meta name="citation_pdf_url" content="https://example.org/research/slug/slug.pdf">', once)
        self.assertIn('BibTeX</a> <a class="cbtn" href="slug.pdf">PDF</a>', once)
        self.assertEqual(S.tag_page(once, 'slug', 'https://example.org'), once)

    def test_is_pdf_rejects_small_or_wrong_files(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'x.pdf')
            open(f, 'wb').write(b'%PDF-' + b'0' * 10)
            self.assertFalse(S.is_pdf(f))
            open(f, 'wb').write(b'%PDF-' + b'0' * S.MIN_BYTES)
            self.assertTrue(S.is_pdf(f))
            open(f, 'wb').write(b'<html>' + b'0' * S.MIN_BYTES)
            self.assertFalse(S.is_pdf(f))


if __name__ == '__main__':
    unittest.main()
