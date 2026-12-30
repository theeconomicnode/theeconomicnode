"""Tests of the newcomer-comprehension gate (tools/comprehension_gate.py, tools/reader_sim/short_items.py, short_tabulate.py). No network."""
import contextlib, io, json, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'reader_sim'))
import comprehension_gate as cg, short_items as si, short_tabulate as st

SVG = ('<svg xmlns="http://www.w3.org/2000/svg"><text x="10" y="30" font-size="22">Extra spending of old coins was seven times smaller</text>'
       '<text x="10" y="55" font-size="14">Times a year coins of each age were spent, 2014 to 2025</text><text x="10" y="300" font-size="11">Source: The Economic Node</text></svg>')


def make_study(root, finding='Old coins moved less often than before.', title='Do old coins still move?'):
    d = os.path.join(root, 'studies', 'demo'); os.makedirs(os.path.join(d, 'outputs'))
    json.dump({'slug': 'demo', 'title': title, 'finding_sentence': finding, 'short_answer': 'Less often, since 2022.',
               'reader_question': 'Do old coins still move?', 'search_title': 'Do old coins still move on Bitcoin?',
               'charts': [{'file': 'a.svg', 'caption': 'Old coins moved less often.', 'alt': 'Line chart of old coins spent per year, falling.'}]},
              open(os.path.join(d, 'study.json'), 'w'))
    open(os.path.join(d, 'outputs', 'a.svg'), 'w').write(SVG)
    open(os.path.join(d, 'index.html'), 'w').write('<h2>In 30 seconds</h2>\n<ul>\n<li><b>Slower:</b> old coins moved less.</li>\n<li>Second bullet.</li>\n</ul>')
    return d


def passing(items): return {i['sha256']: {'id': i['id'], 'passed': True, 'readers_ok': 6, 'n': 6, 'date': '2026-12-21', 'stop_phrases': []} for i in items}


class Items(unittest.TestCase):
    def test_collects_every_kind_with_hash_and_meaning(self):
        with tempfile.TemporaryDirectory() as t:
            items = si.study_items(make_study(t), t)
        kinds = {i['kind'] for i in items}
        self.assertTrue({'chart_title', 'chart_subtitle', 'chart_caption', 'chart_alt', 'study_title', 'study_finding', 'study_short_answer',
                         'study_reader_question', 'study_search_title', 'study_30s'} <= kinds)
        self.assertEqual(sum(i['kind'] == 'study_30s' for i in items), 2)
        for i in items:
            self.assertEqual(i['sha256'], si.sha(i['text'])); self.assertTrue(i['intended_meaning'])
        title = next(i for i in items if i['kind'] == 'chart_title')
        self.assertEqual(title['intended_meaning'], 'Old coins moved less often.')

    def test_briefs_pack_20_charts_first_with_six_readers(self):
        items = [{'id': f'x{i}', 'kind': 'glossary' if i % 2 else 'chart_title', 'text': f'text {i}', 'intended_meaning': 'm', 'sha256': si.sha(f'text {i}')} for i in range(45)]
        with tempfile.TemporaryDirectory() as t:
            ps = si.briefs(items, t)
            self.assertEqual(len(ps), 3)
            first = json.load(open(os.path.join(t, 'batch_001_items.json')))
            self.assertEqual(len(first), 20); self.assertTrue(all(i['kind'] == 'chart_title' for i in first))
            txt = open(ps[0]).read()
            self.assertEqual(txt.count('\nR'), 6); self.assertIn('Q20', txt); self.assertNotIn('intended', txt.split('ITEMS')[-1])
            self.assertNotIn('{', txt.replace('{"reader"', '').replace('true|false}', ''))


class Gate(unittest.TestCase):
    def test_missing_failed_and_ok(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_study(t); items = si.study_items(d, t)
            p, n, ok = cg.check_study(d, {}, items); self.assertTrue(p and ok == 0)
            recs = passing(items); p, n, ok = cg.check_study(d, recs, items); self.assertEqual((p, ok), ([], n))
            recs[items[0]['sha256']].update(passed=False, readers_ok=3, stop_phrases=['hour-old coins'])
            p, _, _ = cg.check_study(d, recs, items); self.assertIn('hour-old coins', p[0])

    def test_edited_text_loses_its_record(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_study(t); recs = passing(si.study_items(d, t))
            self.assertFalse(cg.check_study(d, recs)[0])
            d2 = make_study(tempfile.mkdtemp(), title='Do coins from long ago still move?')
            p, _, _ = cg.check_study(d2, recs); self.assertTrue(p and 'study_title' not in p[0] and 'demo:title' in p[0])

    def test_exit_codes_and_warn_mode(self):
        with tempfile.TemporaryDirectory() as t:
            d = make_study(t); rp = os.path.join(t, 'rec.json'); json.dump({}, open(rp, 'w'))
            with contextlib.redirect_stdout(io.StringIO()) as o:
                self.assertEqual(cg.main([d, '--records', rp]), 1)
                self.assertEqual(cg.main([d, '--records', rp, '--warn']), 0)
            json.dump(passing(si.study_items(d, t)), open(rp, 'w'))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cg.main([d, '--records', rp]), 0)


class Tabulate(unittest.TestCase):
    def run_batch(self, ok_readers, stop=None, graded='correct'):
        t = tempfile.mkdtemp()
        item = {'id': 'demo:title', 'kind': 'study_title', 'text': 'Do old coins still move?', 'intended_meaning': 'm', 'sha256': si.sha('Do old coins still move?'), 'q': 'Q1'}
        json.dump([item], open(os.path.join(t, 'batch_001_items.json'), 'w'))
        json.dump([{'reader': f'R{i}', 'item': 'Q1', 'say_back': 's', 'stop_phrase': (stop if stop and i == 1 else ''), 'would_misread': False} for i in range(1, 7)], open(os.path.join(t, 'out_batch_001.json'), 'w'))
        json.dump([{'item': 'Q1', 'reader': f'R{i}', 'grade': 'correct' if i <= ok_readers else 'partly'} for i in range(1, 7)], open(os.path.join(t, 'grade_out_batch_001.json'), 'w'))
        return st.tabulate(t, '2026-12-21')

    def test_pass_needs_five_of_six(self):
        r, pr = self.run_batch(6); self.assertTrue(next(iter(r.values()))['passed'] and not pr)
        r, _ = self.run_batch(5); self.assertTrue(next(iter(r.values()))['passed'])
        r, _ = self.run_batch(4); self.assertFalse(next(iter(r.values()))['passed'])

    def test_a_stop_phrase_is_a_flag_not_a_fail(self):
        r, _ = self.run_batch(6, stop='hour-old coins'); v = next(iter(r.values()))
        self.assertEqual((v['readers_ok'], v['n'], v['passed'], v['stop_phrases']), (6, 6, True, ['hour-old coins']))
        r, _ = self.run_batch(4, stop='hour-old coins'); self.assertFalse(next(iter(r.values()))['passed'])

    def test_grader_brief_holds_meaning_and_say_backs(self):
        t = tempfile.mkdtemp(); self.run_batch(6)
        item = {'id': 'a', 'kind': 'glossary', 'text': 'T', 'intended_meaning': 'MEANING', 'sha256': 'x', 'q': 'Q1'}
        json.dump([item], open(os.path.join(t, 'batch_001_items.json'), 'w'))
        json.dump([{'reader': 'R1', 'item': 'Q1', 'say_back': 'SAYBACK'}], open(os.path.join(t, 'out_batch_001.json'), 'w'))
        self.assertEqual(st.write_graders(t), ['batch_001'])
        g = open(os.path.join(t, 'grade_batch_001.txt')).read(); self.assertIn('MEANING', g); self.assertIn('SAYBACK', g)


class ShortTitleRule(unittest.TestCase):
    def test_titles_allow_one_misread_posts_none(self):
        self.assertTrue(st.passes('chart_title', 6, 5, 1)); self.assertFalse(st.passes('chart_title', 6, 5, 2))
        self.assertFalse(st.passes('post', 6, 6, 1)); self.assertTrue(st.passes('post', 6, 5, 0))


class Writer(unittest.TestCase):
    def test_link_only_part_is_not_read(self):
        self.assertEqual(si.post_text('The study, with its data and limits: https://x.org/a/'), '')
        self.assertTrue(si.post_text('Round dollar amounts turn up more than luck would give. See https://x.org/a/'))


    def test_precheck_flags_jargon_and_passes_plain(self):
        import newcomer_precheck as n
        self.assertTrue(n.problems('Extra spending of hour-old coins fell', 'chart_title'))
        self.assertTrue(n.problems('Share of coins; by age (in sats)', 'chart_subtitle'))
        self.assertEqual(n.problems('Round dollar amounts, like $50, turn up more than luck would give', 'chart_title'), [])

    def test_every_public_text_source_is_claimed(self):
        import comprehension_coverage as cc
        self.assertEqual(cc.uncovered(cc.ROOT), [])

    def test_retabulate_never_overwrites_a_pass(self):
        with tempfile.TemporaryDirectory() as t:
            json.dump([{'q': 'Q1', 'id': 'x', 'sha256': 'h', 'kind': 'post', 'text': 'a', 'intended_meaning': 'a'}], open(os.path.join(t, 'batch_001_items.json'), 'w'))
            json.dump([], open(os.path.join(t, 'out_batch_001.json'), 'w')); json.dump([], open(os.path.join(t, 'grade_out_batch_001.json'), 'w'))
            rec, problems = st.tabulate(t)
        self.assertEqual(rec, {}); self.assertTrue(problems)


class Levels(unittest.TestCase):
    """Founder Dec 21: posts may go out at a floor (4 of 6, no misread); titles stay strict; other short texts only block on a clear fail."""
    def test_levels_by_kind(self):
        self.assertEqual(st.level('post', 6, 5, 0), 'pass')
        self.assertEqual(st.level('post', 6, 4, 0), 'floor')
        self.assertEqual(st.level('post', 6, 4, 1), 'fail'); self.assertEqual(st.level('post', 6, 3, 0), 'defendable'); self.assertEqual(st.level('post', 6, 3, 1), 'fail')
        self.assertEqual(st.level('chart_title', 6, 4, 0), 'fail'); self.assertEqual(st.level('chart_title', 6, 5, 1), 'pass')
        self.assertEqual(st.level('chart_title', 6, 5, 2), 'fail')
        self.assertEqual(st.level('chart_caption', 6, 4, 0), 'borderline'); self.assertEqual(st.level('chart_caption', 6, 3, 0), 'defendable'); self.assertEqual(st.level('chart_alt', 6, 0, 0), 'defendable'); self.assertEqual(st.level('chart_alt', 6, 3, 1), 'fail'); self.assertEqual(st.level('chart_caption', 5, 3, 0), 'fail')
        self.assertEqual(st.level('study_finding', 6, 6, 1), 'borderline'); self.assertEqual(st.level('study_finding', 6, 6, 2), 'fail')
        self.assertEqual(st.level('study_finding', 5, 5, 0), 'fail'); self.assertEqual(st.level('study_finding', 6, 3, 0), 'fail'); self.assertEqual(st.level('study_title', 6, 3, 0), 'fail')   # titles and findings stay strict

    def test_record_ok_blocks_only_fail(self):
        for lv, ok in (('pass', True), ('floor', True), ('defendable', True), ('borderline', True), ('fail', False)):
            self.assertEqual(cg.record_ok({'level': lv, 'passed': lv == 'pass'}), ok)
        self.assertTrue(cg.record_ok({'passed': True})); self.assertFalse(cg.record_ok({'passed': False}))

    def test_variants_choose_prefers_pass_over_floor(self):
        import variants as v
        spec = [{'id': 'x', 'kind': 'post', 'variants': ['one plain sentence here.', 'another plain sentence there.']}]
        recs = {si.sha(si.clean(spec[0]['variants'][0])): {'level': 'floor', 'readers_ok': 4, 'would_misread': 0},
                si.sha(si.clean(spec[0]['variants'][1])): {'level': 'pass', 'readers_ok': 5, 'would_misread': 0, 'passed': True}}
        self.assertEqual(v.choose(spec, recs)[0]['variant'], 2)


class QuestionLineFloor(unittest.TestCase):
    """Founder, Dec 24, 2026: an answer page's question line may sit below the pass mark (level floor, flagged) while its card and page pass."""
    def test_level_is_floor_not_fail(self):
        self.assertEqual(st.level('answer_ask', 6, 1, 5), 'floor')
        self.assertEqual(st.level('answer_ask', 6, 5, 1), 'pass')
        self.assertEqual(st.level('answer_ask', 6, 0, 6), 'fail')
        self.assertEqual(st.level('study_reader_question', 6, 1, 5), 'fail')   # a study's reader question stays strict

    def test_floor_needs_card_and_page_ok(self):
        mk = lambda k: {'id': f'q-x:{k}', 'kind': {'ask': 'answer_ask', 'card': 'answer_part', 'page': 'answer_page'}[k], 'text': k, 'sha256': si.sha(k)}
        items = [mk('ask'), mk('card'), mk('page')]
        ok = lambda lvl: {'passed': lvl == 'pass', 'level': lvl, 'readers_ok': 5, 'n': 6}
        recs = {si.sha('ask'): ok('floor'), si.sha('card'): ok('pass'), si.sha('page'): ok('borderline')}
        self.assertEqual(cg.status(items, recs)[1], [])
        recs[si.sha('page')] = ok('fail')
        self.assertEqual([i['id'] for i in cg.status(items, recs)[1]], ['q-x:ask', 'q-x:page'])


def one(kind='post', text='Old coins moved less.', id_='a'): return {'id': id_, 'kind': kind, 'text': text, 'intended_meaning': 'm', 'sha256': si.sha(text)}


class NewRule(unittest.TestCase):
    """Founder, Dec 30, 2026 (reader simulation audit): the grader decides misreads, audiences are never mixed, a broken run gives no record."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.t = self.tmp.name; self.addCleanup(self.tmp.cleanup)

    def write(self, name, obj):
        with open(os.path.join(self.t, name), 'w') as f: json.dump(obj, f)

    def run_one(self, kind='post', grade=None, read=None, reads=None, grades=None, regrade=True):
        """grade / read: {reader number: changed fields}."""
        si.briefs([one(kind)], self.t)
        rs = [dict({'reader': f'R{i}', 'item': 'Q1', 'say_back': 's', 'guessed': False, 'stop_phrase': '', 'would_misread': False}, **(read or {}).get(i, {})) for i in range(1, 7)]
        gs = [dict({'reader': f'R{i}', 'item': 'Q1', 'grade': 'correct', 'misread': False, 'misread_words': ''}, **(grade or {}).get(i, {})) for i in range(1, 7)]
        self.write('out_batch_001.json', reads(rs) if reads else rs)
        with contextlib.redirect_stdout(io.StringIO()): self.graded = st.write_graders(self.t)
        self.write('grade_out_batch_001.json', grades(gs) if grades else gs)
        if not regrade: self.write('out_batch_001.json', [dict(rs[0], say_back='changed')] + rs[1:])
        rec, pr = st.tabulate(self.t, '2026-12-30')
        return next(iter(rec.values()), None), pr

    def test_the_grader_decides_a_misread_and_the_reader_flag_is_a_hint(self):
        r, pr = self.run_one(read={1: {'would_misread': True}})
        self.assertEqual((r['level'], r['would_misread'], r['reader_flags'], pr), ('pass', 0, 1, []))

    def test_a_correct_say_back_with_a_false_belief_is_not_a_pass(self):
        r, _ = self.run_one(grade={1: {'misread': True, 'misread_words': 'people waited'}})
        self.assertEqual((r['level'], r['readers_ok'], r['would_misread'], r['misread_words']), ('fail', 5, 1, ['people waited']))

    def test_a_lucky_guess_does_not_count(self):
        r, _ = self.run_one(grade={1: {'grade': 'guess'}, 2: {'grade': 'guess'}}, read={1: {'guessed': True}})
        self.assertEqual(r['readers_ok'], 4)
        with open(os.path.join(self.t, 'grade_batch_001.txt')) as f: self.assertIn('R1 (guess): s', f.read())

    def test_broken_runs_give_no_record(self):
        cases = [dict(reads=lambda r: r[:5]), dict(reads=lambda r: r + [r[0]]), dict(reads=lambda r: [dict(r[0], would_misread='no')] + r[1:]),
                 dict(reads=lambda r: [dict(r[0], reader='R9')] + r[1:]), dict(reads=lambda r: [dict(r[0], say_back=' ')] + r[1:]),
                 dict(grades=lambda g: g[:5]), dict(grades=lambda g: [dict(g[0], grade='great')] + g[1:]), dict(grades=lambda g: g + [g[0]]),
                 dict(grades=lambda g: [dict(g[0], misread=True)] + g[1:]), dict(grades=lambda g: {'a': 1}), dict(regrade=False)]
        for n, c in enumerate(cases):
            with self.subTest(n), tempfile.TemporaryDirectory() as t:
                self.t = t; r, pr = self.run_one(**c)
                self.assertIsNone(r); self.assertTrue(pr and 'again' in pr[0], pr)

    def test_a_used_folder_is_refused(self):
        si.briefs([one()], self.t)
        with self.assertRaises(ValueError): si.briefs([one()], self.t)

    def test_audiences_are_never_in_one_brief(self):
        ps = si.briefs([one('answer_page', 'A page.', 'p'), one('post', 'A post.', 'q')], self.t)
        self.assertEqual(len(ps), 2)
        for i, (kind, prof, words) in enumerate((('post', 'newcomer', 'None has ever owned'), ('answer_page', 'little', 'knows a little about Bitcoin')), 1):
            with open(os.path.join(self.t, f'batch_00{i}_items.json')) as f: self.assertEqual([(x['kind'], x['profile']) for x in json.load(f)], [(kind, prof)])
            with open(ps[i - 1]) as f: self.assertIn(words, f.read())

    def test_a_record_is_judged_by_the_kind_it_is_used_as(self):
        r = {'kind': 'chart_caption', 'level': 'defendable', 'passed': False, 'readers_ok': 3, 'n': 6, 'would_misread': 0}
        self.assertTrue(cg.record_ok(r, 'chart_caption')); self.assertFalse(cg.record_ok(r, 'study_title'))
        title = {'kind': 'study_title', 'level': 'pass', 'passed': True, 'readers_ok': 5, 'n': 6, 'would_misread': 1}
        self.assertTrue(cg.record_ok(title, 'study_title')); self.assertFalse(cg.record_ok(title, 'post'))
        page = {'kind': 'answer_page', 'level': 'pass', 'passed': True, 'readers_ok': 6, 'n': 6, 'would_misread': 0}
        self.assertFalse(cg.record_ok(page, 'post')); it = one('post')
        self.assertEqual(cg.status([it], {it['sha256']: page})[0], [it])   # still needs a newcomer reading

    def test_unknown_level_blocks_and_cap_stays(self):
        self.assertFalse(cg.record_ok({'level': 'great', 'passed': True})); self.assertTrue(cg.record_ok({'level': 'cap', 'passed': False, 'kind': 'post'}, 'post'))
        self.assertFalse(cg.record_ok(None, 'post'))

    def test_two_kinds_of_the_same_words_keep_both_readings(self):
        new = lambda kind, lv, ok, mis=0: {'id': kind, 'kind': kind, 'level': lv, 'passed': lv == 'pass', 'readers_ok': ok, 'n': 6, 'would_misread': mis}
        self.assertEqual(st.merge(None, new('post', 'fail', 0))['level'], 'fail'); self.assertEqual(st.merge(new('post', 'pass', 6), new('post', 'fail', 2))['readers_ok'], 6)
        r = st.merge(new('post', 'pass', 6), new('study_reader_question', 'pass', 5, 1)); self.assertTrue(cg.record_ok(r, 'post')); self.assertTrue(cg.record_ok(r, 'study_reader_question'))
        for a, b in ((new('answer_page', 'pass', 6), new('post', 'pass', 5)), (new('post', 'fail', 4, 1), new('answer_page', 'pass', 6))):
            r = st.merge(a, b); self.assertEqual((cg.level_for(r, a['kind']), cg.level_for(r, b['kind'])), (a['level'], b['level']))
        r = st.merge(new('study_finding', 'pass', 6), dict(new('email_text', 'fail', 3)))          # a noisy second read
        self.assertTrue(cg.record_ok(r, 'study_finding')); self.assertTrue(cg.record_ok(r, 'email_text'))
        r = st.merge(new('chart_caption', 'defendable', 3), new('study_title', 'pass', 6))
        self.assertEqual((cg.level_for(r, 'chart_caption'), cg.level_for(r, 'study_title')), ('defendable', 'pass'))

    def test_old_grades_never_count_for_new_answers(self):
        self.run_one(regrade=False)
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(st.write_graders(self.t), ['batch_001'])
        rec, pr = st.tabulate(self.t); self.assertEqual(rec, {}); self.assertIn('not graded yet', pr[0])

    def test_one_cut_off_file_does_not_stop_the_other_batches(self):
        si.briefs([one('answer_page', 'A page.', 'p'), one('post', 'A post.', 'q')], self.t)
        good = [{'reader': f'R{i}', 'item': 'Q1', 'say_back': 's', 'guessed': False, 'stop_phrase': '', 'would_misread': False} for i in range(1, 7)]
        with open(os.path.join(self.t, 'out_batch_001.json'), 'w') as f: f.write('[{"reader"')
        self.write('out_batch_002.json', good)
        with contextlib.redirect_stdout(io.StringIO()) as o: self.assertEqual(st.write_graders(self.t), ['batch_002'])
        self.assertIn('RUN AGAIN batch_001', o.getvalue())

    def test_variants_prefer_the_simpler_wording_at_the_same_level(self):
        import variants as va
        a, b = 'Coins moved less often.', 'Considerably diminished circulation characterised older coins.'
        rec = lambda ok: {'kind': 'post', 'level': 'pass', 'passed': True, 'readers_ok': ok, 'n': 6, 'would_misread': 0}
        spec = [{'id': 'x', 'kind': 'post', 'variants': [b, a]}]
        self.assertEqual(va.choose(spec, {si.sha(a): rec(5), si.sha(b): rec(6)})[0]['chosen'], a)
        bad = dict(rec(5), level='borderline', would_misread=1); fine = dict(rec(4), level='borderline')
        self.assertEqual(va.choose(spec, {si.sha(a): bad, si.sha(b): fine})[0]['chosen'], b)          # nobody misread it
        self.assertEqual(va.choose(spec, {si.sha(a): dict(rec(0), level='fail'), si.sha(b): dict(rec(4), level='cap')})[0]['level'], 'cap')
        with self.assertRaises(ValueError): va.build([dict(spec[0], variants=[a] * 5)], self.t)

    def test_bitcoin_words_are_advice_for_readers_who_know_a_little(self):
        import newcomer_precheck as n
        t = 'A payment with six confirmations is hard to undo.'
        self.assertTrue(any('jargon' in p for p in n.problems(t, 'post'))); self.assertEqual(n.problems(t, 'answer_page'), []); self.assertTrue(n.advice(t, 'answer_page'))
        self.assertTrue(n.problems('The placebo gave a null result.', 'answer_page')); self.assertEqual(n.advice('The placebo gave a null result.', 'answer_page'), [])


if __name__ == '__main__':
    unittest.main()
