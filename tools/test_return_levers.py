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


class Series(unittest.TestCase):
    def test_numbers_follow_publication_order_and_are_unique(self):
        pub = [s for s in build.REG['studies'] if s.get('published') and build.kind_of(s) == 'study' and s.get('date')]
        nums = {s['slug']: build.series_number(s) for s in pub}
        self.assertEqual(sorted(nums.values()), list(range(1, len(pub) + 1)))
        order = sorted(pub, key=lambda s: (s['date'], s['slug']))
        self.assertEqual([nums[s['slug']] for s in order], list(range(1, len(pub) + 1)))

    def test_a_booked_study_never_shifts_a_shown_number(self):
        before = build.series_number(ENTRY)
        early = {'slug': 'a-booked', 'date': '2000-01-01', 'type': 'study'}
        with mock.patch.dict(build.REG, {'studies': build.REG['studies'] + [early]}):
            self.assertEqual(build.series_number(ENTRY), before)

    def test_line_sits_over_the_headline_once(self):
        with mock.patch.dict(build.S, {'study_series': {'text': 'Money question No. {n}'}}):
            out = build.add_series_line(PAGE, ENTRY)
            self.assertLess(out.index('class="series-line'), out.index('<h1>'))
            self.assertIn(f'Money question No. {build.series_number(ENTRY)}<', out)
            self.assertEqual(build.add_series_line(out, ENTRY), out)
        with mock.patch.dict(build.S, {'study_series': {'text': ''}}):
            self.assertEqual(build.add_series_line(PAGE, ENTRY), PAGE)


class MidBox(unittest.TestCase):
    def test_box_sits_where_the_section_ends_once(self):
        with booked(NEXT), setting():
            out = build.add_mid_box(PAGE, 'this-study')
            i = out.index('class="follow-box mid"')
            self.assertLess(out.index('<p>c</p>'), i); self.assertLess(i, out.index('<figure>'))
            self.assertIn('Is a &lt; b?', out)
            self.assertIn('Monday, January 4, 2027', out)
            self.assertIn('value="/research/this-study/#mid"', out)
            self.assertEqual(build.add_mid_box(out, 'this-study'), out)

    def test_box_is_one_english_only_block(self):
        with booked(NEXT), setting():
            b = build.mid_box('this-study').strip()
        self.assertEqual((b.count('<!--en-only-->'), b.count('<!--/en-only-->')), (1, 1))   # a nested pair would end the block early
        self.assertTrue(b.startswith('<!--en-only-->') and b.endswith('<!--/en-only-->'))

    def test_every_form_ends_with_the_one_email_promise(self):
        with setting(email_promise='One promise only.'):
            for box in (build.subscribe_form(), build.follow_box("x"), build.home_signup()):
                self.assertEqual(box.count('One promise only. Unsubscribe in one click.'), 1)
                self.assertNotIn('One email a week', box)

    def test_uses_the_one_email_promise(self):
        with booked(NEXT), setting(email_promise='One promise only.'):
            b = build.mid_box('this-study')
            self.assertIn('<p class="muted">One promise only. Unsubscribe in one click.', b)
            self.assertNotIn('One email a week', b)

    def test_guess_buttons_only_with_the_switch_and_two_answers(self):
        with booked(NEXT), setting(box_events=False):
            self.assertNotIn('data-guess', build.mid_box('this-study'))
        with booked(NEXT), setting(box_events=True):
            b = build.mid_box('this-study')
            self.assertEqual(b.count('<button type="button" data-guess='), 2); self.assertIn('goatcounter', b)
        with booked({**NEXT, 'guess': ['Yes', 'No', 'Maybe']}), setting(box_events=True):
            self.assertNotIn('data-guess', build.mid_box('this-study'))

    def test_never_offers_the_page_its_own_question_and_falls_back(self):
        for rel in ((NEXT,), ()):
            with booked(*rel), setting():
                b = build.mid_box('next-study')
                self.assertIn('Get the next finding</h2>', b); self.assertNotIn('Next question', b)

    def test_checked_by_says_the_negative_only_while_true(self):
        self.assertIn('No outside human expert has reviewed it', build.who_answers_block(ENTRY, {'reviews': [{'model': 'm'}]}))
        b = build.who_answers_block(ENTRY, {'reviews': [{'human': True}]})
        self.assertNotIn('No outside human expert', b); self.assertIn('AI review is not peer review', b)

    def test_last_section_box_stays_in_the_article_and_out_of_other_blocks(self):
        p = PAGE.replace('<figure><img src="x.png" alt=""></figure><h2 id="s-next">Next</h2></div>',
                         '</div><!--en-only--><p>x</p><!--/en-only--><nav class="related"><h2>Related</h2></nav>')
        with booked(NEXT), setting():
            out = build.add_mid_box(p, 'this-study')
        i = out.index('class="follow-box mid"')
        self.assertLess(out.index('<p>c</p>'), i); self.assertLess(i, out.index('<p>x</p>'))
        self.assertLess(out.index('</aside><!--/en-only-->'), out.index('<!--en-only--><p>x</p>'))   # not nested

    def test_heading_without_the_id_still_gets_the_box(self):
        p = PAGE.replace('<h2 id="s-what-this-means-for-you">', '<h2 class="x">')
        with booked(NEXT), setting():
            self.assertIn('class="follow-box mid"', build.add_mid_box(p, 'this-study'))
            self.assertTrue(build.mid_box_missing(p)); self.assertFalse(build.mid_box_missing(build.add_mid_box(p, 'this-study')))

    def test_own_release_day_page_offers_the_one_after(self):
        later = {**NEXT, 'slug': 'later', 'question': 'And then?', 'guess': []}
        with booked(NEXT, later), setting():
            self.assertIn('And then?', build.mid_box('next-study'))

    def test_page_without_the_section_keeps_only_the_end_box(self):
        p = PAGE.replace('<h2 id="s-what-this-means-for-you">What this means for you</h2>', '<h2 id="s-other">Other</h2>')
        with booked(NEXT), setting():
            self.assertEqual(build.add_mid_box(p, 'this-study'), p)

    def test_no_newsletter_no_box(self):
        with booked(NEXT), mock.patch.dict(build.S, {'newsletter': {}}):
            self.assertEqual(build.add_mid_box(PAGE, 'this-study'), PAGE)


class Warnings(unittest.TestCase):
    def test_next_booking_without_a_question_warns(self):
        with booked({**NEXT, 'question': '', 'guess': []}):
            self.assertEqual(len(build.next_question_warnings()), 1)
        with booked(NEXT):
            self.assertEqual(build.next_question_warnings(), [])
        with booked({**NEXT, 'guess': ['Only one']}):
            self.assertEqual(len(build.next_question_warnings()), 1)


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
