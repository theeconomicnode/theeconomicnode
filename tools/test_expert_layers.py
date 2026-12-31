"""The expert-layer rules (founder, Dec 20, 2026): the "Study at a glance" card, the one build-made citation and the
who-is-behind line in build.py, and release check 33."""
import os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build, release_check

ENTRY = next(s for s in build.REG['studies'] if s.get('published'))
GLANCE = {'question': 'Which unit are amounts set in?', 'data': 'Blocks 1 to 900,000', 'sample': '1,234 periods',
          'measure': 'share = near / eligible', 'result': '2.7% (95% bootstrap interval 2.5% to 2.9%)',
          'set_in_advance': 'Three tests, fixed before the data were read', 'verdicts': ['H1 supported', 'H2 not supported'],
          'main_threat': 'Software, not people, may set the amounts'}
PAGE = ('<main><p class="kicker"><span>Study</span> <span>Version 1.0 · Published December 1, 2026</span></p>'
        '<div id="article"><p>Story</p></div>'
        '<details class="layer" id="evidence"><summary class="layer-h">Methods</summary><section><h2 class="vh">Methods and full results</h2>'
        '<h3 id="technical-summary">Technical summary</h3><p>No correction for multiple tests.</p>'
        '<h3>Data source and extraction</h3><p>x</p></section></details>'
        '<details class="layer" id="materials"><summary class="layer-h">Materials</summary><section><h2 class="vh">Research materials</h2>'
        '<h3>Data and code</h3><p>files</p><!-- how-to-cite --><h3>How this was checked</h3>'
        '<table><tbody><tr><td>Rerun</td><td>Done</td></tr><tr><td>Editor\'s approval to publish</td><td>Done</td></tr></tbody></table>'
        '</section></details></main>')


class Card(unittest.TestCase):
    def test_no_block_no_card(self):
        self.assertEqual(build.glance_block(ENTRY, {}), '')
        self.assertEqual(build.add_glance(PAGE, ENTRY, {}), PAGE)

    def test_card_opens_the_methods_layer_once(self):
        out = build.add_glance(PAGE, ENTRY, {'at_a_glance': GLANCE, 'doi': '10.1234/x'})
        self.assertLess(out.index('id="at-a-glance"'), out.index('id="technical-summary"'))
        self.assertIn('H1 supported; H2 not supported', out)
        self.assertIn('not peer review', out)
        self.assertIn('https://doi.org/10.1234/x', out)
        self.assertEqual(build.add_glance(out, ENTRY, {'at_a_glance': GLANCE}), out)

    def test_card_text_is_escaped(self):
        self.assertIn('a &lt; b', build.glance_block(ENTRY, {'at_a_glance': {'question': 'a < b'}}))


class Citation(unittest.TestCase):
    def test_marker_becomes_the_cite_button_record(self):
        out = build.add_layer_citation(PAGE, ENTRY)
        rec = build.CORPUS.study_record(build.ROOT, build.S, build.REG, ENTRY)
        self.assertIsNone(build.CITE_MARK.search(out))
        self.assertIn('<!--tr-keep-->', out)
        self.assertIn(build.html.escape(rec['citation']), out)
        self.assertIn('id="how-to-cite"', out)

    def test_page_without_marker_is_untouched(self):
        p = PAGE.replace('<!-- how-to-cite -->', '')
        self.assertEqual(build.add_layer_citation(p, ENTRY), p)

    def test_marker_spacing_does_not_matter(self):
        self.assertIn('id="how-to-cite"', build.add_layer_citation(PAGE.replace('<!-- how-to-cite -->', '<!--how-to-cite-->'), ENTRY))

    def test_kept_version_gets_its_own_citation(self):
        out = build.add_kept_citation('<h1>Old title</h1>' + PAGE, ENTRY, '1.0', '2026')
        self.assertIn('Old title (version 1.0). ' + build.S['base_url'] + '/research/' + ENTRY['slug'] + '/v1.0/', out)


class Behind(unittest.TestCase):
    def test_links_no_name(self):
        line = build.behind_line()
        for href in ('/about/', '/independence/', '/corrections/', '/contact/'): self.assertIn(f'href="{href}"', line)


class Check33(unittest.TestCase):
    META = {'version': '1', 'at_a_glance': GLANCE}

    def test_clean_page_passes(self):
        self.assertEqual(release_check.expert_layer_warnings(self.META, PAGE), [])

    def test_version_mismatch(self):
        w = release_check.expert_layer_warnings({**self.META, 'version': '1.1'}, PAGE)
        self.assertTrue(any('top line says version 1.0' in x for x in w))

    def test_hand_written_citation_and_its_version(self):
        p = PAGE.replace('<!-- how-to-cite -->', '<div class="cite note"><b>How to cite</b><pre>X (2026). T. Study, version 2.</pre></div>')
        w = ' | '.join(release_check.expert_layer_warnings(self.META, p))
        self.assertIn('hand-written "How to cite"', w); self.assertIn('says version 2', w)

    def test_no_citation_at_all(self):
        w = ' | '.join(release_check.expert_layer_warnings(self.META, PAGE.replace('<!-- how-to-cite -->', '')))
        self.assertIn('no citation in the materials layer', w)

    def test_code_in_a_sentence_and_percentiles_are_fine(self):
        p = PAGE.replace('<h3>Data source and extraction</h3><p>x</p>', '<h3>Data source and extraction</h3><p>In the research files this is protocol P016c.</p><table><tr><th>P95</th></tr></table>')
        self.assertEqual(release_check.expert_layer_warnings(self.META, p), [])
        w = ' | '.join(release_check.expert_layer_warnings(self.META, p.replace('<h3>Data source and extraction</h3>', '<h3>Data source and extraction</h3><h3>The test (P020)</h3>')))
        self.assertIn('P020', w)

    def test_unfinished_and_founder_rows(self):
        p = PAGE.replace('<tr><td>Rerun</td><td>Done</td></tr>', '<tr><td>Outside AI review</td><td>Pending</td></tr>').replace("Editor's approval", 'Founder approval')
        w = ' | '.join(release_check.expert_layer_warnings(self.META, p))
        self.assertIn('not finished', w); self.assertIn("Editor's approval to publish", w)

    def test_card_fields(self):
        g = {k: v for k, v in GLANCE.items() if k != 'sample'}; g['result'] = '2.7%'
        w = ' | '.join(release_check.expert_layer_warnings({'version': '1', 'at_a_glance': g}, PAGE))
        self.assertIn('at_a_glance without sample', w); self.assertIn('names no interval', w)
        self.assertTrue(any('no study.json at_a_glance' in x for x in release_check.expert_layer_warnings({'version': '1'}, PAGE)))

    def test_order_sections_and_wording(self):
        p = (PAGE.replace('<h3>Data and code</h3><p>files</p>', '').replace('<h3>Data source and extraction</h3><p>x</p>', '<h3>Test P020</h3><p>It was fast-tracked at 13:30:39 UTC; 95% range.</p>')
             .replace('No correction for multiple tests.', ''))
        w = ' | '.join(release_check.expert_layer_warnings(self.META, p))
        for part in ('not "Data and code"', 'no "Data source and extraction"', 'fast-tracked', 'clock time', '95% interval', 'P020', 'multiple tests'):
            self.assertIn(part, w)


class Panel(unittest.TestCase):
    def test_missing_read_and_string_false_block(self):
        import tempfile, json
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reader_sim'))
        import expert_panel
        with tempfile.TemporaryDirectory() as d:
            page = os.path.join(d, 'p.txt'); open(page, 'w').write('text')
            self.assertEqual(len(expert_panel.briefs(page, d, 'S1')), 5)
            ok = {'study': 'S1', 'hunt': [{'item': i + ' (as in the brief)', 'found': 'yes'} for i in expert_panel.ITEMS], 'number_checks': [{'figure': '1', 'reconciled': True}],
                  'first_90_seconds': {'verdict': 'stay'}, 'trust': {'score_1_to_5': 3}, 'leave_point': {'last_read': 'x'}}
            for e in ('E1', 'E2', 'E3', 'E4'): json.dump({**ok, 'expert': e}, open(os.path.join(d, f'out_S1_{e}.json'), 'w'))
            res = expert_panel.load(d)
            self.assertEqual(expert_panel.missing(d, res), [('S1', 'E5')])
            self.assertEqual(expert_panel.tabulate(d), 1)
            json.dump({**ok, 'expert': 'E5', 'number_checks': [{'figure': '2', 'reconciled': False}]}, open(os.path.join(d, 'out_S1_E5.json'), 'w'))
            res = expert_panel.load(d)
            self.assertEqual(expert_panel.missing(d, res), []); self.assertEqual(len(expert_panel.blockers(res)), 1)
            for part in ({'number_checks': [{'figure': '2', 'reconciled': 'false'}]}, {'number_checks': []}, {'hunt': ok['hunt'][:6]}, {'trust': None}):   # incomplete: run again
                json.dump({**ok, 'expert': 'E5', **part}, open(os.path.join(d, 'out_S1_E5.json'), 'w'))
                self.assertEqual(expert_panel.missing(d, expert_panel.load(d)), [('S1', 'E5')])
            json.dump({**ok, 'expert': 'E5'}, open(os.path.join(d, 'out_S1_E5.json'), 'w'))
            self.assertEqual(expert_panel.tabulate(d), 0)


if __name__ == '__main__':
    unittest.main()


class MethodNotes(unittest.TestCase):
    """Notes and email audit (founder, Dec 20, 2026): every study links from its methods layer to the notes that explain it."""
    def test_rules_pick_notes_and_block_sits_after_the_card(self):
        sj = {'at_a_glance': GLANCE, 'finding_type': 'supported; H2 not supported'}
        out = build.add_method_notes(build.add_glance(PAGE, ENTRY, sj), sj)
        self.assertLess(out.index('id="at-a-glance"'), out.index('class="spec method-notes"'))
        self.assertLess(out.index('class="spec method-notes"'), out.index('id="technical-summary"'))
        self.assertIn('/methods/notes/what-a-full-node-can-and-cannot-tell-us/', out)
        self.assertIn('/methods/notes/why-we-timestamp-protocols/', out)
        self.assertIn('/methods/notes/what-happens-when-a-hypothesis-fails/', out)
        self.assertNotIn('when-a-transaction-is-not-a-payment', out)          # the page never says "payment"
        self.assertEqual(build.add_method_notes(out, sj), out)                # once

    def test_no_card_still_gets_links_and_text_rules_apply(self):
        out = build.add_method_notes(PAGE.replace('<p>x</p>', '<p>An output is not a payment.</p>'), {'finding_type': 'confirmed'})
        self.assertIn('class="spec method-notes"', out)
        self.assertIn('when-a-transaction-is-not-a-payment', out)
        self.assertNotIn('what-happens-when-a-hypothesis-fails', out)
        self.assertLessEqual(out.count('/methods/notes/'), build.METHOD_NOTES_MOST)

    def test_scripts_and_missing_study_json_do_not_decide(self):
        page = PAGE.replace('<main>', '<head><script type="application/ld+json">{"d":"validates the payments, null"}</script></head><main>')
        out = build.add_method_notes(page.replace('<p>x</p>', '<p>x</p><script>history.replaceState(null, "payments")</script>'), None)
        self.assertIn('class="spec method-notes"', out)
        self.assertNotIn('when-a-transaction-is-not-a-payment', out); self.assertNotIn('what-happens-when-a-hypothesis-fails', out)

    def test_every_rule_points_at_a_note_that_exists(self):
        for slug, _, _, _ in build.METHOD_NOTES:
            self.assertTrue(os.path.isfile(os.path.join(build.ROOT, 'content', 'methods-notes', slug + '.html')), slug)


class LabelKey(unittest.TestCase):
    OUT = '<main><details class="layer" id="evidence"><p class="outcome"><span class="label">Research outcome</span> <b>Mixed.</b></p><p>x</p></details></main>'

    def test_links_sit_under_the_outcome_line_once_and_in_english_only(self):
        out = build.add_label_key(self.OUT)
        self.assertIn('<b>Mixed.</b></p>\n<!--en-only--><p class="spec label-key"', out)
        self.assertIn('/glossary/#supported-unresolved', out)
        self.assertTrue(out.rstrip().endswith('</details></main>'))
        self.assertEqual(build.add_label_key(out), out)                         # once

    def test_page_without_an_outcome_line_is_untouched(self):
        self.assertEqual(build.add_label_key('<main><p>x</p></main>'), '<main><p>x</p></main>')

    def test_every_link_is_a_glossary_entry_shown_today(self):
        shown = {x['id'] for x in build.GLOSSARY.entries(build.ROOT, build.REG['studies'])}
        for i in re.findall(r'/glossary/#([a-z0-9-]+)', build.label_key_block()): self.assertIn(i, shown)
        every = {x['id'] for x in build.GLOSSARY.load(build.ROOT)['entries']}
        self.assertTrue(set(build.LABEL_KEY) <= every)


class EmailFieldWarnings(unittest.TestCase):
    def test_trip_phrases_warn_and_plain_fields_do_not(self):
        sys.path.insert(0, os.path.join(build.ROOT, 'tools', 'distribute'))
        import digest
        self.assertEqual(digest.study_email_warnings({'reader_question': 'Do fees rise?', 'finding_sentence': 'They rose.',
                                                      'why_it_matters': 'Space is scarce.', 'does_not_show': 'It is about coins.'}), [])
        w = digest.study_email_warnings({'finding_sentence': 'About 3 in 100 are round beyond chance.', 'does_not_show': 'Pools may differ.'})
        self.assertTrue(any('beyond chance' in x for x in w)); self.assertTrue(any('pools' in x for x in w))
