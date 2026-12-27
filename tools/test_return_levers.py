"""Return, sign-up and trust levers (founder approval Dec 20, 2026): the series line, the sign-up box inside the
article, "Who answers for this study" and the check warning for a booking without a reader question."""
import datetime as dt, os, sys, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

ENTRY = next(s for s in build.REG['studies'] if s.get('published') and build.kind_of(s) == 'study')
PAGE = ('<main><h1>Title</h1><div id="article"><h2 id="s-in-30-seconds">In 30 seconds</h2><p>a</p>'
        '<h2 id="s-what-this-means-for-you">What this means for you</h2><p>b</p><p>c</p>'
        '<figure><img src="x.png" alt=""></figure><h2 id="s-next">Next</h2></div>'
        '<details class="layer" id="materials"><summary class="layer-h">Materials</summary><section><h2 class="vh">Research materials</h2>'
        '<h3>Data and code</h3><p>files</p></section></details></main>')
NEXT = {'slug': 'next-study', 'title': 'T', 'date': dt.date(2027, 1, 4), 'question': 'Is a < b?', 'guess': ['Yes', 'No']}


def booked(*rel):
    return mock.patch.object(build.CHARTBOOK, 'releases', lambda root, *a, **k: list(rel))


def setting(**kw):
    return mock.patch.dict(build.S, {'newsletter': {**(build.S.get('newsletter') or {}), 'buttondown_username': 'x', **kw}})


class WhoAnswers(unittest.TestCase):
    def test_block_opens_materials_once_and_names_no_one(self):
        out = build.add_who_answers(PAGE, ENTRY, {})
        self.assertLess(out.index('id="who-answers"'), out.index('<h3>Data and code</h3>'))
        self.assertEqual(build.add_who_answers(out, ENTRY, {}), out)
        block = build.who_answers_block(ENTRY, {})
        self.assertTrue(block.startswith('<!--en-only-->') and block.endswith('<!--/en-only-->'))
        self.assertIn(build.html.escape(build.disclosure()), block)   # the approved funding sentence, word for word
        self.assertNotIn('name', block.lower().replace(build.S['name'].lower(), ''))   # no "why no name" sentence
        for href in ('/challenge/', '/corrections/#' + ENTRY['slug'], '/contact/', '/about/'):
            self.assertIn(f'href="{href}"', block)

    def test_extraction_row_only_for_a_published_program(self):
        self.assertNotIn('Code that read the chain', build.who_answers_block(ENTRY, {'provenance': {'scan_script_sha256': 'nope'}}))
        files = build.extraction_files()
        if files:
            sha, name = next(iter(files.items()))
            b = build.who_answers_block(ENTRY, {'provenance': {'scan_script_sha256': sha}})
            self.assertIn(f'<code>{name}</code>', b); self.assertIn('href="/research/extraction/"', b)

    def test_behind_line_points_to_the_block(self):
        self.assertIn('href="#who-answers"', build.behind_line())

    def test_page_without_materials_layer_is_untouched(self):
        self.assertEqual(build.add_who_answers('<main><h1>x</h1></main>', ENTRY, {}), '<main><h1>x</h1></main>')


class MidBoxRemoved(unittest.TestCase):
    def test_no_box_inside_the_article(self):
        # founder, Dec 26, 2026: the sign-up box inside the article is gone; only the box at the end stays
        self.assertFalse(hasattr(build, 'add_mid_box'))
        self.assertFalse(hasattr(build, 'mid_box'))


class Queue(unittest.TestCase):
    def test_guess_is_kept_when_the_queue_is_rewritten(self):
        import tempfile, tomllib
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'distribute'))
        import release_slot
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'releases.toml')
            release_slot.save([{'slug': 's', 'title': 'T', 'date': dt.date(2027, 1, 4), 'question': 'Q "x"?', 'guess': ['Yes', 'No "y"']}], f)
            r = tomllib.load(open(f, 'rb'))['release'][0]
            self.assertEqual(r['guess'], ['Yes', 'No "y"']); self.assertEqual(r['question'], 'Q "x"?')


if __name__ == '__main__':
    unittest.main()
