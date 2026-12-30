"""Tests for the translation tools (no network). Run: python3 -m unittest tools/translate/test_translate.py -v
All pages and reviews here are synthetic test fixtures written to a temporary folder; none is a real review."""
import json, os, re, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T

PAGE = '''<!DOCTYPE html>
<html lang="en-GB">
<head>
<title>Test page about outputs | The Economic Node</title>
<meta name="description" content="A synthetic page used to test the translation tools: 1,234 outputs and 3.2% of them.">
<link rel="canonical" href="https://example.org/research/t/">
<meta property="og:title" content="Test page about outputs">
<meta property="og:url" content="https://example.org/research/t/">
<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"Organization","@id":"https://example.org/#org"},{"@type":"ScholarlyArticle","@id":"https://example.org/research/t/#article","url":"https://example.org/research/t/","inLanguage":"en-GB","headline":"Test page about outputs","isBasedOn":{"@id":"https://example.org/research/t/#dataset"}},{"@type":"Dataset","@id":"https://example.org/research/t/#dataset","url":"https://example.org/research/t/#data"}]}</script>
</head>
<body><header>Site name</header>
<main id="main">
<h1>Test page</h1>
<p>In 2025, <b>3.2%</b> of 1,234 outputs were round. See <a href="data/x.csv">the data</a>.</p>
<ul><li>First item<ul><li>Nested item</li></ul></li></ul>
<pre><code>sha256sum protocol.md</code></pre>
<svg role="img" aria-label="Chart of round outputs"><text x="1">Share round</text><text x="2">2025</text></svg>
<img src="outputs/c.png" alt="A chart">
</main>
<footer>Footer</footer>
</body></html>
'''
ES = ['Página de prueba sobre salidas',
      'Una página sintética para probar las herramientas de traducción: 1 234 salidas y el 3.2 % de ellas.',
      'Página de prueba',
      'En 2025, el <b>3.2 %</b> de 1 234 salidas eran redondas. Ver <a href="data/x.csv">los datos</a>.',
      'Primer elemento', 'Elemento anidado', 'Gráfico de salidas redondas', 'Proporción redonda', 'Un gráfico']

class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); T.TDIR = self.tmp.name
    def tearDown(self): self.tmp.cleanup()
    def save(self, rec):
        with open(T.rfile('/research/t/', 'es'), 'w') as fh: json.dump(rec, fh)
    def fill(self, lang, texts):
        f, todo = T.prepare('/research/t/', PAGE, lang)
        t = T.load(f)
        for s, x in zip(t['segments'], texts): s['tr'] = x
        with open(f, 'w', encoding='utf-8') as fh: json.dump(t, fh, ensure_ascii=False)
        return t

class TestSegments(Base):
    def test_extract(self):
        segs = T.extract(PAGE)
        self.assertEqual([s['kind'] for s in segs], ['title', 'description', 'text', 'text', 'text', 'text', 'attr', 'text', 'attr'])
        en = [s['en'] for s in segs]
        self.assertIn('First item', en); self.assertIn('Nested item', en); self.assertIn('Share round', en)
        self.assertNotIn('2025', en)                                    # no letters: not a segment
        self.assertFalse(any('sha256sum' in x for x in en))             # code blocks are never translated
        self.assertFalse(any('Site name' in x or 'Footer' in x for x in en))   # only <main>

    def test_injected_blocks_are_ignored(self):
        marked = T.mark_english(PAGE, '/research/t/', 'https://example.org', ['es'])
        self.assertEqual([s['en'] for s in T.extract(marked)], [s['en'] for s in T.extract(PAGE)])

class TestNumbers(Base):
    def test_locale_values(self):
        self.assertEqual(T._numbers('1,234 and 3.2%', 'en')[0], ['1234', '3.2'])
        self.assertEqual(T._numbers('1 234 y 3.2 %', 'es')[0], ['1234', '3.2'])
        self.assertEqual(T._numbers('1.234 e 3,2%', 'pt-BR')[0], ['1234', '3.2'])

    def test_ambiguous_separators_fail(self):
        self.assertTrue(T._numbers('1,234', 'es', '1,234')[1])          # Spanish readers may read a decimal comma
        self.assertEqual(T._numbers('1,234', 'pt-BR', '1,234')[0], ['1.234'])   # Brazilian reading: one point two three four
        self.assertEqual(T._numbers('CC BY 4.0', 'pt-BR', 'CC BY 4.0'), (['4'], []))   # version left as in English

class TestCJK(Base):
    def test_dates_and_numbers(self):
        en = 'On December 9, 2026, 1,234 outputs (3.2%) were round.'
        self.assertEqual(T._numbers(en, 'en', months=True)[0], T._numbers('2026年12月9日，1,234个输出（3.2%）为整数。', 'zh-Hans')[0])
        self.assertEqual(T._numbers(en, 'en', months=True)[0], T._numbers('2026年12月9日、1,234件の出力（3.2%）が端数のない値でした。', 'ja')[0])
        self.assertEqual(T._numbers(en, 'en', months=True)[0], T._numbers('2026년 12월 9일, 1,234개 출력(3.2%)이 딱 떨어지는 값이었습니다.', 'ko')[0])
        self.assertNotEqual(T._numbers(en, 'en', months=True)[0], T._numbers('2026年12月19日，1,234个输出（3.2%）。', 'zh-Hans')[0])
        # October normalizes like any other 10; a number right after a tag is still read
        self.assertEqual(T._numbers('Thin days (October 2013).', 'en', months=True)[0], T._numbers('稀少（2013年10月）。', 'zh-Hans')[0])
        self.assertEqual(T._numbers('<a>1 · The article</a><a>2 · Methods</a>', 'en')[0], ['1', '2'])

    def test_peer_review_and_lengths(self):
        segs = [{'kind': 'text', 'en': 'Reviewed by AI.'}, {'kind': 'description', 'en': 'x' * 60}]
        errs = T.check_pairs(segs, ['经人工智能同行评审。', '短'], 'zh-Hans')
        self.assertTrue(any('peer review' in e for e in errs)); self.assertTrue(any('description must be 25 to 110' in e for e in errs))

class TestCheckAndGate(Base):
    def test_good_translation_waits_for_review_then_publishes(self):
        t = self.fill('es', ES)
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'unreviewed')
        rec = {'translation_sha256': T.tr_hash(t), 'findings': [{'id': 'F1', 'severity': 'major', 'problem': 'x'}]}
        self.save(rec)
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'blocked')
        rec['responses'] = {'F1': 'rejected: the English says the same'}
        self.save(rec)
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'ready')

    def test_review_of_older_text_does_not_count(self):
        t = self.fill('es', ES)
        self.save({'translation_sha256': 'old', 'findings': []})
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'unreviewed')

    def test_wrong_number_fails(self):
        bad = list(ES); bad[3] = bad[3].replace('3.2 %', '2.3 %')
        self.fill('es', bad)
        st, errs = T.status('/research/t/', PAGE, 'es')
        self.assertEqual(st, 'failing'); self.assertTrue(any('numbers differ' in e for e in errs))

    def test_dropped_link_and_peer_review_fail(self):
        bad = list(ES); bad[3] = 'En 2025, el <b>3.2 %</b> de 1 234 salidas eran redondas, según revisión por pares.'
        self.fill('es', bad)
        errs = T.status('/research/t/', PAGE, 'es')[1]
        self.assertTrue(any('links or formatting' in e for e in errs)); self.assertTrue(any('peer review' in e for e in errs))

    def test_changed_english_makes_translation_stale(self):
        self.fill('es', ES)
        st, _ = T.status('/research/t/', PAGE.replace('First item', 'First entry'), 'es')
        self.assertEqual(st, 'incomplete')

class TestTrivialEnglishEdits(Base):
    """Founder, Dec 17, 2026: spelling-, link- or spacing-only English edits keep the translation and its review."""
    def reviewed(self):
        t = self.fill('es', ES)
        self.save({'translation_sha256': T.tr_hash(t), 'findings': []})
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'ready')

    def test_link_and_spelling_edit_keeps_review(self):
        self.reviewed()
        page = PAGE.replace('href="data/x.csv"', 'href="data/y.csv"').replace('Nested item', 'Nested  item')
        page = page.replace('Chart of round outputs', 'Chart of round outputs, organised')
        self.assertEqual(T.status('/research/t/', page.replace(', organised', ''), 'es')[0], 'ready')
        trs, _ = T.match(T.extract(page.replace(', organised', '')), T.load(T.tfile('/research/t/', 'es')))
        self.assertIn('href="data/y.csv"', trs[3])
        # prepare moves the review to the new text instead of restarting it
        T.prepare('/research/t/', page.replace(', organised', ''), 'es')
        self.assertEqual(T.status('/research/t/', page.replace(', organised', ''), 'es')[0], 'ready')
        self.assertEqual(len(T.load(T.rfile('/research/t/', 'es'))['carried_over']), 1)

    def test_uk_to_us_spelling_is_trivial(self):
        self.assertEqual(T.trivial_key('Their behaviour was organised; ageing coins, analysed.'),
                         T.trivial_key('Their behavior was organized; aging coins, analyzed.'))
        self.assertNotEqual(T.trivial_key('four coins'), T.trivial_key('for coins'))
        self.assertNotEqual(T.trivial_key('<b>3.2%</b> of'), T.trivial_key('3.2% of'))

    def test_real_edit_still_restarts(self):
        self.reviewed()
        page = PAGE.replace('First item', 'First entry').replace('href="data/x.csv"', 'href="data/y.csv"')
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'incomplete')
        T.prepare('/research/t/', page, 'es')
        self.assertNotIn('carried_over', T.load(T.rfile('/research/t/', 'es')))

    def test_changed_number_is_not_trivial(self):
        self.reviewed()
        self.assertEqual(T.status('/research/t/', PAGE.replace('1,234 outputs were', '1,235 outputs were'), 'es')[0], 'incomplete')

class TestKeptAndSettled(Base):
    """Founder, Dec 19, 2026: revision-log rows and "Last revised" dates don't make translations stale, and a new page is
    first translated once its English has settled."""
    def reviewed(self):
        t = self.fill('es', ES)
        self.save({'translation_sha256': T.tr_hash(t), 'findings': []})

    def test_text_moved_into_a_kept_block_keeps_the_review(self):
        self.reviewed()
        page = PAGE.replace('<ul><li>First item', '<!--tr-keep--><ul><li>First item').replace('</li></ul></li></ul>', '</li></ul></li></ul><!--/tr-keep-->')
        doc = T.strip_keep(page)
        self.assertEqual(T.status('/research/t/', doc, 'es')[0], 'ready')
        T.prepare('/research/t/', doc, 'es', page)
        self.assertEqual(T.status('/research/t/', doc, 'es')[0], 'ready')
        self.assertIn('kept in English', T.load(T.rfile('/research/t/', 'es'))['carried_over'][0]['reason'])

    def test_removed_text_still_restarts_the_review(self):
        self.reviewed()
        page = PAGE.replace('<ul><li>First item<ul><li>Nested item</li></ul></li></ul>', '')
        T.prepare('/research/t/', page, 'es')
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'unreviewed')

    def test_last_revised_moving_out_of_the_line_carries(self):
        old = '<span class="muted">Version 1.2 · Published December 10, 2026 · Last revised December 18, 2026</span>'
        new = '<span class="muted">Version 1.2 · Published December 10, 2026</span>'
        tr = '<span class="muted">Versión 1.2 · Publicado el 10 de diciembre de 2026 · Última revisión: 18 de diciembre de 2026</span>'
        self.assertEqual(T.carry_tr(old, new, tr), '<span class="muted">Versión 1.2 · Publicado el 10 de diciembre de 2026</span>')
        # a changed date in the old layout is a real change
        self.assertIsNone(T.carry_tr(old, old.replace('December 18', 'December 20'), tr))

    def test_common_words_elsewhere_dont_count_as_kept(self):
        page = PAGE.replace('<img src', '<!--tr-keep--><p>Nested item and more</p><!--/tr-keep--><img src')
        self.assertFalse(T.moved_to_kept([{'kind': 'text', 'en': 'Nested item'}], page))
        self.assertTrue(T.moved_to_kept([{'kind': 'text', 'en': 'Nested item and more'}], page))

    def test_new_page_waits_until_settled(self):
        self.assertTrue(T.needs_settling('/research/new/'))
        self.assertFalse(T.needs_settling('/about/'))
        T.record_settled('/research/new/', 'cold read done', today='2026-12-20')
        self.assertFalse(T.needs_settling('/research/new/'))
        self.assertEqual(T.settled('/research/new/')['date'], '2026-12-20')
        # a page that already has a translation keeps being maintained without a record
        self.fill('es', ES)
        self.assertFalse(T.needs_settling('/research/t/'))

class TestAssemble(Base):
    def test_page(self):
        t = self.fill('es', ES); segs = T.extract(PAGE); trs, _ = T.match(segs, t)
        out = T.assemble(PAGE, '/research/t/', 'es', trs, segs, 'https://example.org', ['es'])
        self.assertIn('<html lang="es"', out)
        self.assertIn('<link rel="canonical" href="https://example.org/es/research/t/">', out)
        self.assertIn('hreflang="x-default" href="https://example.org/research/t/"', out)
        self.assertIn('href="/research/t/data/x.csv"', out)            # relative links go to the English files
        self.assertIn('class="tr-label"', out); self.assertIn('Proporción redonda', out)
        self.assertIn('<title>Página de prueba sobre salidas | The Economic Node</title>', out)
        ld = json.loads(out.split('<script type="application/ld+json">')[1].split('</script>')[0])['@graph']
        art = [n for n in ld if n['@type'] == 'ScholarlyArticle'][0]
        self.assertEqual(art['url'], 'https://example.org/es/research/t/'); self.assertEqual(art['inLanguage'], 'es')
        self.assertEqual(art['translationOfWork'], {'@id': 'https://example.org/research/t/#article'})
        self.assertEqual(art['isBasedOn'], {'@id': 'https://example.org/research/t/#dataset'})

class TestBatch(Base):
    def test_submit_then_collect(self):
        import review
        t = self.fill('es', ES)
        segs = T.extract(PAGE)
        sent = {}
        def fake_api(key, method, path, body=None, headers=None, raw=False):
            if path == '/files': sent['body'] = body; return {'id': 'file-in'}
            if path == '/batches': return {'id': 'batch_1'}
            if path == '/batches/batch_1': return {'status': 'completed', 'output_file_id': 'file-out'}
            if path == '/files/file-out/content':
                content = json.dumps({'verdict': 'yes', 'findings': []})
                return (json.dumps({'custom_id': 'r0', 'response': {'status_code': 200, 'body': {
                    'choices': [{'message': {'content': content}}], 'usage': {'prompt_tokens': 10, 'completion_tokens': 5}}}}) + '\n').encode()
        saved = (review.api, review.STATE, review.pending, review.GLOSSARY)
        self.addCleanup(lambda: setattr(review, 'api', saved[0]) or setattr(review, 'STATE', saved[1]) or setattr(review, 'pending', saved[2]) or setattr(review, 'GLOSSARY', saved[3]))
        review.api, review.STATE = fake_api, os.path.join(self.tmp.name, '_batch.json')
        review.pending = lambda build_first=True: [('/research/t/', PAGE, 'es')]
        review.GLOSSARY = os.path.join(self.tmp.name, 'g.md'); open(review.GLOSSARY, 'w').close()
        class A: dry_run = False; extra_round = False
        review.submit(A, 'k')
        self.assertTrue(os.path.isfile(review.STATE)); self.assertIn(b'"custom_id": "r0"', sent['body'])
        review.collect(A, 'k')
        self.assertFalse(os.path.isfile(review.STATE))
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'ready')

class TestReviewCostRules(Base):
    """Dec 11, 2026: a pull request reviews only its own translations; the fixed prompt is cached explicitly."""
    def stub(self, results=None):
        import review
        sent = {}
        def fake_api(key, method, path, body=None, headers=None, raw=False):
            if path == '/files': sent['body'] = body; return {'id': 'file-in'}
            if path == '/batches': return {'id': 'batch_1'}
            if path == '/batches/batch_1': return {'status': 'completed', 'output_file_id': 'file-out'}
            if path == '/files/file-out/content': return (json.dumps(results) + '\n').encode()
        names = ('api', 'STATE', 'pending', 'GLOSSARY', 'NO_CACHE', 'changed_since')
        saved = {n: getattr(review, n) for n in names}
        self.addCleanup(lambda: [setattr(review, n, v) for n, v in saved.items()])
        review.api, review.STATE = fake_api, os.path.join(self.tmp.name, '_batch.json')
        review.NO_CACHE = os.path.join(self.tmp.name, '_no_cache_options')
        review.pending = lambda build_first=True: [('/research/t/', PAGE, 'es')]
        review.GLOSSARY = os.path.join(self.tmp.name, 'g.md'); open(review.GLOSSARY, 'w').write('GLOSSARY TEXT')
        return review, sent

    def test_fixed_prompt_first_with_one_breakpoint(self):
        review, sent = self.stub(); self.fill('es', ES)
        class A: dry_run = False; extra_round = False; changed_since = None
        review.submit(A, 'k')
        line = json.loads(sent['body'].split(b'\r\n\r\n', 2)[2].split(b'\r\n--')[0])
        body = line['body']
        self.assertEqual(body['prompt_cache_options'], {'mode': 'explicit'})
        sys_part = body['messages'][0]['content'][0]
        self.assertIn('GLOSSARY TEXT', sys_part['text']); self.assertEqual(sys_part['prompt_cache_breakpoint'], {'mode': 'explicit'})
        self.assertNotIn('GLOSSARY TEXT', body['messages'][1]['content'])

    def test_only_own_translations_are_sent(self):
        review, sent = self.stub(); self.fill('es', ES)
        review.changed_since = lambda ref: set()          # this branch changes no translation
        class A: dry_run = False; extra_round = False; changed_since = 'origin/main'
        review.submit(A, 'k')
        self.assertNotIn('body', sent); self.assertFalse(os.path.isfile(review.STATE))
        review.changed_since = lambda ref: {('research/t', 'es')}
        review.submit(A, 'k')
        self.assertTrue(os.path.isfile(review.STATE))

    def test_rejected_cache_fields_fall_back(self):
        review, sent = self.stub({'custom_id': 'r0', 'response': {'status_code': 400, 'body': {
            'error': {'message': "Unrecognized request argument supplied: prompt_cache_options"}}}})
        self.fill('es', ES)
        class A: dry_run = False; extra_round = False; changed_since = None
        review.submit(A, 'k'); review.collect(A, 'k')
        self.assertTrue(os.path.isfile(review.NO_CACHE))
        review.submit(A, 'k')
        line = json.loads(sent['body'].split(b'\r\n\r\n', 2)[2].split(b'\r\n--')[0])
        self.assertNotIn('prompt_cache_options', line['body']); self.assertIsInstance(line['body']['messages'][0]['content'], str)

class TestReviewRecord(Base):
    def test_write_review_ties_findings_to_text(self):
        import review
        t = self.fill('es', ES)
        res = {'choices': [{'message': {'content': json.dumps({'verdict': 'only after the fixes', 'findings': [
            {'severity': 'Major', 'segment': 4, 'problem': 'synthetic', 'fix': 'synthetic'}]})}}],
               'usage': {'prompt_tokens': 1000, 'completion_tokens': 500}}
        rec = review.write_review('/research/t/', 'es', t, res, 'b' * 64, 1234)
        self.assertEqual(rec['findings'][0]['id'], 'F1'); self.assertEqual(rec['findings'][0]['severity'], 'major')
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'blocked')
        self.assertTrue(os.path.isfile(T.rfile('/research/t/', 'es')[:-5] + '.md'))

    def test_rounds_are_counted_per_english_version(self):
        import review
        t = self.fill('es', ES)
        res = {'choices': [{'message': {'content': '{"verdict": "yes", "findings": []}'}}], 'usage': {}}
        self.assertEqual(review.write_review('/research/t/', 'es', t, res, 'b' * 64, 1)['round'], 1)
        self.assertEqual(review.write_review('/research/t/', 'es', t, res, 'b' * 64, 1)['round'], 2)
        t2 = json.loads(json.dumps(t)); t2['segments'][3]['en'] = 'changed English'
        self.assertEqual(review.rounds_done('/research/t/', 'es', t2), 0)

    def test_unparseable_review_blocks(self):
        import review
        t = self.fill('es', ES)
        res = {'choices': [{'message': {'content': 'not json'}}], 'usage': {}}
        review.write_review('/research/t/', 'es', t, res, 'b' * 64, 1)
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'blocked')

SITE = ('<html lang="en-GB"><head><title>Research register | The Economic Node</title></head><body><main id="main">'
        '<h1>Research register</h1><p>Fixed text.</p>'
        '<!--tr-keep:list--><ul class="register"><li data-topic="m"><a class="thumb" href="/research/a/"><img src="x.png" alt="Chart"></a>'
        '<div><a class="pt" href="/research/a/">Study A</a><p class="rsum">Finding A.</p></div></li>'
        '<li data-topic="m"><div><a class="pt" href="/research/b/">Study B</a><p class="rsum">Finding B.</p></div></li></ul><!--/tr-keep-->'
        '<p>More fixed text.</p><!--tr-keep--><p>Four studies have been published.</p><!--/tr-keep-->'
        '<p><a href="/about/">About</a> <a href="/research/a/#q1">A question</a> <a href="/">Home</a> '
        '<a href="/about/" hreflang="en" lang="en">English</a></p></main></body></html>')

class TestMinimalDiffReview(Base):
    """Founder, Dec 20, 2026: changed sentences of a reviewed page go to the next batch alone; the rest keeps its review."""
    def test_delta_is_recorded_and_the_page_stays_ready(self):
        t = self.fill('es', ES)
        self.save({'translation_sha256': T.tr_hash(t), 'findings': []})
        t['segments'][3]['tr'] += ' Nueva frase.'
        with open(T.tfile('/research/t/', 'es'), 'w', encoding='utf-8') as fh: json.dump(t, fh, ensure_ascii=False)
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'unreviewed')
        self.assertTrue(T.record_delta('/research/t/', 'es', [4, 4], 'test'))
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'ready')
        self.assertEqual(T.delta_pending(T.load(T.rfile('/research/t/', 'es'))), ([4], 0))

    def test_review_stamps_the_delta_and_adds_findings(self):
        import review as R
        t = self.fill('es', ES)
        self.save({'translation_sha256': T.tr_hash(t), 'findings': [{'id': 'F1', 'severity': 'minor'}]})
        T.record_delta('/research/t/', 'es', [4], 'test')
        body = {'choices': [{'message': {'content': json.dumps({'verdict': 'ok', 'findings': [{'severity': 'major', 'segment': 4, 'problem': 'p', 'fix': 'f'}]})}}],
                'usage': {'prompt_tokens': 10, 'completion_tokens': 5}}
        new = R.write_delta_review('/research/t/', 'es', t, body, 1, [4])
        r = T.load(T.rfile('/research/t/', 'es'))
        self.assertEqual([x['id'] for x in new], ['F2'])
        self.assertEqual(T.delta_pending(r), ([], 1))
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'blocked')
        self.assertEqual(r.get('round'), None)    # not a new round

class TestChangedStringsOnly(Base):
    """Founder, Dec 28, 2026: when the English of a reviewed page changes, only the changed strings are reviewed again; the
    record moves to the new text only when that review is back; an edit that is not a clean set of changes sends the page."""
    def setUp(self):
        super().setUp()
        import changed, copy, review
        self.C, self.R, self.copy = changed, review, copy
        self.old = self.fill('es', ES)
        self.git = [self.old]
        orig = review.old_translation
        review.old_translation = lambda path, lang, want, by=T.tr_hash: next((x for x in self.git if by(x) == want), None)
        self.addCleanup(lambda: setattr(review, 'old_translation', orig))

    def segs(self, *en): return [{'kind': 'text', 'en': e, 'tr': 'T ' + e} for e in en]
    def scope(self, old, new): return self.C.scope(new, [self.C.key(s) for s in old], old)
    def review(self, findings=(), **kw):
        self.save({'translation_sha256': T.tr_hash(self.old), 'source_sha256': T.source_sha(self.old), 'round': 1, 'findings': list(findings), 'responses': {}, **kw})
    def change(self, n, en, tr):
        t = self.copy.deepcopy(self.old); t['segments'][n - 1].update(en=en, tr=tr)
        with open(T.tfile('/research/t/', 'es'), 'w', encoding='utf-8') as fh: json.dump(t, fh, ensure_ascii=False)
        return t
    def answer(self, findings=()):
        return {'choices': [{'message': {'content': json.dumps({'verdict': 'ok', 'findings': list(findings)})}}], 'usage': {'prompt_tokens': 10, 'completion_tokens': 5}}

    def test_only_the_changed_string_goes(self):
        self.review(); t = self.change(5, 'A new first item', 'Un primer elemento nuevo')
        self.assertEqual(self.R.changed_scope('/research/t/', 'es', t), ([5], None))

    def test_unchanged_english_and_new_pages_are_not_partial(self):
        self.assertIsNone(self.R.changed_scope('/research/t/', 'es', self.old)[0])          # never reviewed
        self.review(); self.assertIsNone(self.R.changed_scope('/research/t/', 'es', self.old)[0])

    def test_the_record_moves_only_when_the_review_is_back(self):
        self.review([{'id': 'F1', 'severity': 'major', 'segment': 5, 'problem': 'p'}, {'id': 'F2', 'severity': 'minor', 'segment': 6}])
        page = PAGE.replace('First item', 'A new first item'); t = self.change(5, 'A new first item', 'Un primer elemento nuevo')
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'unreviewed')
        self.R.write_delta_review('/research/t/', 'es', t, self.answer(), 1, [5], english=True)
        r = T.load(T.rfile('/research/t/', 'es'))
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'ready')     # F1 was about the replaced string
        self.assertTrue(r['responses']['F1'].startswith('fixed: '))
        self.assertEqual(self.R.rounds_done('/research/t/', 'es', t), 1)       # the one round of this English
        self.assertEqual(r['read_segments'], [self.C.key(s) for s in t['segments']])
        self.assertEqual(T.delta_pending(r), ([], 0))                          # fixes to its findings can still be reviewed once

    def test_a_new_finding_blocks_and_kept_findings_are_renumbered(self):
        self.review([{'id': 'F1', 'severity': 'major', 'segment': 6, 'problem': 'p'}])
        t = self.copy.deepcopy(self.old); t['segments'].insert(3, {'kind': 'text', 'en': 'An added paragraph.', 'tr': 'Un párrafo nuevo.'})
        self.assertEqual(self.R.changed_scope('/research/t/', 'es', t), ([4], None))
        self.R.write_delta_review('/research/t/', 'es', t, self.answer([{'severity': 'major', 'segment': 4, 'problem': 'q'}]), 1, [4], english=True)
        r = T.load(T.rfile('/research/t/', 'es'))
        self.assertEqual([(f['id'], f['segment']) for f in r['findings']], [('F1', 7), ('F2', 4)])
        self.assertEqual(r['responses'], {})

    def test_english_merged_without_its_review_is_caught_up(self):
        """An older minimal-diff entry whose review never came: its strings are sent with the next change."""
        t1 = self.change(6, 'Another nested item', 'Otro elemento anidado')
        self.review(); T.record_delta('/research/t/', 'es', [6], 'merged unreviewed'); self.git.append(t1)
        t2 = self.copy.deepcopy(t1); t2['segments'][4].update(en='A new first item', tr='Un primer elemento nuevo')
        self.assertEqual(self.R.changed_scope('/research/t/', 'es', t2)[0], [5, 6])
        self.git.remove(self.old)                                             # the reviewed file is gone (squash merge)
        self.assertEqual(self.R.changed_scope('/research/t/', 'es', t2)[0], [5, 6])
        self.R.write_delta_review('/research/t/', 'es', t2, self.answer(), 1, [5, 6], english=True)
        self.assertEqual(T.delta_pending(T.load(T.rfile('/research/t/', 'es')))[0], [])

    def test_older_unreviewed_strings_are_sent_once_and_only_those(self):
        t = self.change(6, 'Another nested item', 'Otro elemento anidado'); t['segments'][8]['tr'] = 'Una gráfica'   # new English, and a fix
        with open(T.tfile('/research/t/', 'es'), 'w', encoding='utf-8') as fh: json.dump(t, fh, ensure_ascii=False)
        page = PAGE.replace('Nested item', 'Another nested item')
        self.review([{'id': 'F1', 'severity': 'major', 'segment': 9}], responses={'F1': 'fixed: text edited'})
        T.record_delta('/research/t/', 'es', [2, 6, 9], 'recorded the old way')       # 2 is a stale number: that string was read
        load = lambda: T.load(T.rfile('/research/t/', 'es'))
        self.assertEqual(self.R.delta_numbers('/research/t/', 'es', t, load()), [6, 9])
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'blocked')
        self.R.write_delta_review('/research/t/', 'es', t, self.answer(), 1, [6, 9])
        self.assertEqual(T.delta_pending(load())[0], []); self.assertEqual(len(load()['read_segments']), 9)
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'ready')
        self.assertEqual(self.R.delta_numbers('/research/t/', 'es', t, load()), [])   # not sent twice

    def test_unreadable_answer_to_a_minimal_diff_closes_nothing(self):
        t = self.change(6, 'Another nested item', 'Otro elemento anidado'); self.review(); T.record_delta('/research/t/', 'es', [6], 'old way')
        self.R.write_delta_review('/research/t/', 'es', t, {'choices': [{'message': {'content': 'cut'}}], 'usage': {}}, 1, [6])
        self.assertEqual(T.delta_pending(T.load(T.rfile('/research/t/', 'es')))[0], [6])

    def test_reviewed_text_lost_sends_the_whole_page(self):
        self.review(); self.git.clear(); t = self.change(5, 'A new first item', 'Un primer elemento nuevo')
        self.assertIsNone(self.R.changed_scope('/research/t/', 'es', t)[0])

    def test_answers_merged_before_the_change_are_not_sent_again(self):
        """A finding was answered on the reviewed English and merged without `delta`; the English changes later."""
        self.review([{'id': 'F1', 'severity': 'major', 'segment': 9}, {'id': 'F2', 'severity': 'major', 'segment': 6}]); t1 = self.copy.deepcopy(self.old); t1['segments'][8]['tr'] = 'Una gráfica'; self.git.insert(0, t1)
        t2 = self.copy.deepcopy(t1); t2['segments'][4].update(en='A new first item', tr='Un primer elemento nuevo')
        self.assertEqual(self.R.changed_scope('/research/t/', 'es', t2), ([5], None))
        self.R.write_delta_review('/research/t/', 'es', t2, self.answer(), 1, [5], english=True)
        self.assertEqual(list(T.load(T.rfile('/research/t/', 'es'))['responses']), ['F1'])     # answered; F2 stays open

    def test_translation_edited_with_the_change_goes_too(self):
        self.review(); t = self.change(5, 'A new first item', 'Un primer elemento nuevo'); t['segments'][8]['tr'] = 'Una gráfica'
        self.assertEqual(self.R.changed_scope('/research/t/', 'es', t)[0], [5, 9])

    def test_repeated_words_move_together(self):
        old = self.segs('Small coins move more', 'Other text here', 'Chart: Large coins move less often now', 'x one', 'x two', 'x three', 'x four')
        new = self.copy.deepcopy(old); new[0]['en'] = 'Large coins move less often'
        self.assertEqual(self.scope(old, new)[0], [1, 3])

    def test_moved_split_and_merged_strings_send_the_whole_page(self):
        a = 'The first long sentence speaks about blocks and fees.'; b = 'A second long sentence speaks about coins and ages.'
        rest = [f'Filler sentence number {w} stays as it is.' for w in ('one', 'two', 'three', 'four', 'five')]
        self.assertIn('moved', self.scope(self.segs(a, *rest, b), self.segs(b, *rest, a))[1])
        self.assertIn('split', self.scope(self.segs(a + ' ' + b, *rest), self.segs(a, b, *rest))[1])
        self.assertIn('split', self.scope(self.segs(a, b, *rest), self.segs(a + ' ' + b, *rest))[1])
        self.assertEqual(self.scope(self.segs(a, *rest), self.segs(a, b, *rest))[0], [2])          # an added paragraph is clean
        self.assertEqual(self.scope(self.segs(a, b, *rest), self.segs(a, rest[0], *rest[1:])), (None, 'no changed string found'))   # only a removal

    def test_unreadable_answer_leaves_the_record_alone(self):
        self.review(); t = self.change(5, 'A new first item', 'Un primer elemento nuevo'); was = T.load(T.rfile('/research/t/', 'es'))
        bad = {'choices': [{'message': {'content': '{"verdict": "cut o'}}], 'usage': {}}
        self.assertIsNone(self.R.write_delta_review('/research/t/', 'es', t, bad, 1, [5], english=True))
        self.assertEqual(T.load(T.rfile('/research/t/', 'es')), was)

    def test_finding_on_a_moved_label_stays_open(self):
        old = self.segs('Fees rise', *[f'Filler sentence number {w} stays as it is.' for w in ('one', 'two', 'three')], 'Last text')
        new = self.copy.deepcopy(old[1:4] + old[:1] + old[4:]); new[4]['en'] = 'Changed text'
        r = {'findings': [{'id': 'F1', 'severity': 'major', 'segment': 1}]}
        self.assertTrue(self.C.apply(r, new, self.scope(old, new)[0], old, 'today'))
        self.assertEqual((r['findings'][0]['segment'], r['responses']), (4, {}))

    def test_finding_on_a_corrected_translation_is_closed(self):
        old = self.segs('a one', 'b two', 'c three', 'd four'); new = self.copy.deepcopy(old)
        new[0]['en'] = 'e five'; new[2]['tr'] = 'corrected'
        nums = self.scope(old, new)[0]; self.assertEqual(nums, [1, 3])
        r = {'findings': [{'id': 'F1', 'severity': 'major', 'segment': 3, 'delta_review': 'x'}, {'id': 'F2', 'severity': 'major', 'segment': 2}]}
        self.C.apply(r, new, nums, old, 'today')
        self.assertEqual(list(r['responses']), ['F1'])

    def test_records_moved_by_hand_keep_their_findings(self):
        old = self.segs('a one', 'b two', 'c three', 'd four'); new = self.copy.deepcopy(old); new[0]['en'] = 'e five'
        r = {'findings': [{'id': 'F1', 'severity': 'major', 'segment': 1}], 'carried_over': [{'delta': [2], 'reason': 'old way'}]}
        self.assertFalse(self.C.apply(r, new, [1], old, 'today')); self.assertEqual(r['responses'], {})

    def test_most_of_the_page_goes_whole(self):
        old = self.segs('a one', 'b two', 'c three'); new = self.segs('d one', 'e two', 'c three')
        self.assertIn('2 of 3', self.scope(old, new)[1])

    def test_spelling_edits_are_not_changes(self):
        old = self.segs('We analyse behaviour', 'b two', 'c three'); new = self.copy.deepcopy(old)
        new[0]['en'] = 'We analyze behavior'; new[1]['en'] = 'b four'
        self.assertEqual(self.scope(old, new)[0], [2])

    def test_context_shows_same_terms_and_is_not_for_review(self):
        g = '| English | Español |\n|---|---|\n| transaction fee | comisión |\n| output (x) | salida |\n'
        new = self.segs('A', 'The transaction fee rose', 'B', 'C', 'D', 'E', 'Every transaction fee counts', 'An output')
        self.assertEqual(self.C.context(new, [2], g), [1, 3, 7])
        user = self.R.bundle_delta('/research/t/', PAGE, 'es', [4], context=[5])[0]
        self.assertLess(user.index('[4] (text)'), user.index('DO NOT REVIEW')); self.assertLess(user.index('DO NOT REVIEW'), user.index('[5] (text)'))

    def test_submit_and_collect_a_partial_review(self):
        self.review(); page = PAGE.replace('First item', 'A new first item'); self.change(5, 'A new first item', 'Un primer elemento nuevo')
        review, sent = TestReviewCostRules.stub(self, {'custom_id': 'r0', 'response': {'status_code': 200, 'body': self.answer()}})
        review.pending = lambda build_first=True: [('/research/t/', page, 'es')]
        class A: dry_run = False; extra_round = False; changed_since = None
        review.submit(A, 'k')
        item = T.load(review.STATE)['items'][0]
        self.assertEqual((item['delta'], item['english']), ([5], True))
        user = json.loads(sent['body'].split(b'\r\n\r\n', 2)[2].split(b'\r\n--')[0])['body']['messages'][1]['content']
        self.assertIn('Un primer elemento nuevo', user); self.assertNotIn('Página de prueba sobre salidas', user.split('CONTEXT')[0])
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'unreviewed')      # sent is not reviewed
        review.collect(A, 'k')
        self.assertEqual(T.status('/research/t/', page, 'es')[0], 'ready')

    def test_a_file_behind_its_page_goes_whole(self):
        self.review(); self.change(9, 'A changed chart', 'Un gráfico cambiado')
        page = PAGE.replace('alt="A chart"', 'alt="A changed chart"').replace('<h1>Test page</h1>\n', '')     # a string left the page, no prepare
        review, sent = TestReviewCostRules.stub(self); review.pending = lambda build_first=True: [('/research/t/', page, 'es')]
        class A: dry_run = False; extra_round = False; changed_since = None
        review.submit(A, 'k')
        self.assertNotIn('delta', T.load(review.STATE)['items'][0])

class TestFixedFindingsClose(Base):
    """Founder, Dec 20, 2026: a `fixed:` response closes a finding only after the minimal-diff review has come back."""
    def test_fixed_counts_only_after_the_delta_review(self):
        import review as R
        t = self.fill('es', ES)
        self.save({'translation_sha256': T.tr_hash(t), 'findings': [{'id': 'F1', 'severity': 'major', 'problem': 'p'}]})
        self.assertEqual(T.close_fixed('/research/t/', 'es'), [])               # no pending delta: nothing is marked
        T.record_delta('/research/t/', 'es', [4], 'test')
        self.assertEqual(T.close_fixed('/research/t/', 'es'), ['F1'])
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'blocked')      # review of the edit still to come
        body = {'choices': [{'message': {'content': json.dumps({'verdict': 'ok', 'findings': []})}}], 'usage': {}}
        R.write_delta_review('/research/t/', 'es', t, body, 1, [4])
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'ready')
        # a finding of the delta review itself stays open until new edits are recorded and marked fixed
        r = T.load(T.rfile('/research/t/', 'es')); r['findings'].append({'id': 'F2', 'severity': 'major', 'delta_review': '2026-12-20'})
        with open(T.rfile('/research/t/', 'es'), 'w') as fh: json.dump(r, fh)
        self.assertEqual(T.close_fixed('/research/t/', 'es'), [])
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'blocked')
        T.record_delta('/research/t/', 'es', [4], 'again')
        self.assertEqual(T.close_fixed('/research/t/', 'es'), ['F2'])

class TestSitePages(Base):
    def test_kept_blocks_are_not_segments(self):
        en = [s['en'] for s in T.extract(T.strip_keep(SITE))]
        self.assertIn('Fixed text.', en); self.assertIn('More fixed text.', en)
        self.assertFalse(any('Study A' in x or 'Four studies' in x or 'Finding' in x for x in en))
        # a new publication changes only kept blocks, so the text to translate (and its review) stays the same
        more = SITE.replace('Four studies', 'Five studies').replace('</ul><!--/tr-keep-->', '<li><a class="pt" href="/research/c/">C</a></li></ul><!--/tr-keep-->')
        self.assertEqual([s['en'] for s in T.extract(T.strip_keep(more))], en)

    def test_fill_keep_lists_live_translations(self):
        out = T.fill_keep(T.strip_keep(SITE), SITE, 'es', {'/research/a/': ('Estudio A', 'Hallazgo A.')})
        self.assertNotIn('data-tr-keep', out)
        self.assertIn('<li data-topic="m" lang="es"><a class="thumb" href="/research/a/"><img lang="en" src="x.png"', out)
        self.assertIn('<a class="pt" href="/es/research/a/">Estudio A</a><p class="rsum">Hallazgo A.</p>', out)
        self.assertNotIn('Study A', out)
        self.assertIn('<a class="pt" href="/research/b/">Study B</a> <span class="muted" lang="es">(en inglés)</span>', out)
        self.assertIn('<div lang="en"><p>Four studies have been published.</p></div></div>', out)
        self.assertIn('<p class="muted" lang="es">Esta parte cambia con cada publicación y se muestra en inglés.</p>', out)

    def test_fill_keep_inline_stays_in_place(self):
        page = '<ol><li>Uno</li><!--tr-keep:inline--><li class="soon">Booked for May 1</li><!--/tr-keep--></ol><!--tr-keep:inline--><p class="meta">2 studies</p><!--/tr-keep-->'
        out = T.fill_keep(T.strip_keep(page), page, 'es', {})
        self.assertEqual(out, '<ol><li>Uno</li><li lang="en" class="soon">Booked for May 1</li></ol><p lang="en" class="meta">2 studies</p>')

    def test_localize_links(self):
        out = T.localize_links(SITE, 'ja', {'/about/', '/research/a/', '/'})
        self.assertIn('<a href="/ja/about/">About</a>', out); self.assertIn('href="/ja/research/a/#q1"', out)
        self.assertIn('<a href="/ja/">Home</a>', out)
        self.assertIn('<a href="/about/" hreflang="en" lang="en">English</a>', out)    # the link to the original stays
        self.assertIn('<a class="pt" href="/research/b/" hreflang="en">', out)           # not live in ja: English, marked so
        self.assertNotIn('/ja/about/" hreflang', out)
        # a link already pointing at a translation (a live register item) is not marked English
        self.assertIn('<a href="/ja/research/a/">x</a>', T.localize_links('<a href="/ja/research/a/">x</a>', 'ja', set()))
        self.assertIn('<a href="/feed.xml">f</a>', T.localize_links('<a href="/feed.xml">f</a>', 'ja', set()))

    def test_home_landing_page_keeps_english_homepage(self):
        # regression: the English homepage was emptied when it was opened for writing before being read
        dist = os.path.join(self.tmp.name, 'dist'); os.makedirs(dist)
        home = ('<html lang="en-GB"><head><title>Home | The Economic Node</title><meta name="description" content="d"></head>'
                '<body><main id="main"><h1>Home</h1><p>English homepage text.</p></main></body></html>')
        open(os.path.join(dist, 'index.html'), 'w').write(home)
        os.makedirs(os.path.join(T.TDIR, '_home'))
        src_saved = T.HOME_SRC; T.HOME_SRC = os.path.join(T.TDIR, '_home', 'source.html')
        try:
            open(T.HOME_SRC, 'w').write('<!--{"title":"Landing title","description":"Landing description text."}-->\n<h1>Landing</h1>')
            f, _ = T.prepare(T.HOME, T.home_doc(dist), 'es'); t = T.load(f)
            for s, x in zip(t['segments'], ['Título de la portada', 'Descripción de la portada de este sitio de investigación, para pruebas.', 'Portada']): s['tr'] = x
            json.dump(t, open(f, 'w'), ensure_ascii=False)
            json.dump({'translation_sha256': T.tr_hash(t), 'findings': []}, open(T.rfile(T.HOME, 'es'), 'w'))
            self.fill('es', ES)
            os.makedirs(os.path.join(dist, 'research', 't')); open(os.path.join(dist, 'research', 't', 'index.html'), 'w').write(PAGE)
            json.dump({'translation_sha256': T.tr_hash(T.load(T.tfile('/research/t/', 'es'))), 'findings': []}, open(T.rfile('/research/t/', 'es'), 'w'))
            T.build_translations(dist, 'https://example.org', log=print)
        finally:
            T.HOME_SRC = src_saved
        self.assertIn('English homepage text.', open(os.path.join(dist, 'index.html')).read())
        self.assertTrue(os.path.isfile(os.path.join(dist, 'es', 'index.html')))

class AddedLanguages(unittest.TestCase):
    """Turkish, Vietnamese, Hindi, Indonesian and German (founder, Dec 16, 2026)."""
    def test_number_styles(self):
        for lang in ('tr', 'vi', 'id', 'de'):
            self.assertEqual(T._numbers('1.234.567 ve 3,2', lang), (['1234567', '3.2'], []), lang)
        self.assertEqual(T._numbers('1,234,567 और 3.2', 'hi'), (['1234567', '3.2'], []))
    def test_native_digits_refused(self):
        seg = [{'kind': 'text', 'en': 'In 2025, 12 outputs.'}]
        self.assertEqual(T.check_pairs(seg, ['2025 में, 12 आउटपुट।'], 'hi'), [])
        self.assertTrue(any('0-9' in e for e in T.check_pairs(seg, ['२०२५ में, १२ आउटपुट।'], 'hi')))
    def test_vietnamese_dates_count_months(self):
        seg = [{'kind': 'text', 'en': 'On December 9, 2026.'}]
        self.assertEqual(T.check_pairs(seg, ['Vào ngày 9 tháng 12 năm 2026.'], 'vi'), [])
    def test_peer_review_refused(self):
        seg = [{'kind': 'text', 'en': 'A second AI model reviewed it.'}]
        for lang, tr in (('de', 'Es wurde begutachtet.'), ('tr', 'Hakemli bir inceleme.'), ('id', 'Melalui tinjauan sejawat.'),
                         ('vi', 'Đã qua bình duyệt.'), ('hi', 'सहकर्मी समीक्षा हुई।')):
            self.assertTrue(any('peer review' in e for e in T.check_pairs(seg, [tr], lang)), lang)


class TestAssembleLinks(Base):
    def test_shortened_example_href_stays_and_relative_links_resolve(self):
        # Friday log Dec 18 #1: the embed note's shortened snippet href="…" was rewritten to a path and broke build.py --check
        doc = PAGE.replace('<pre><code>sha256sum protocol.md</code></pre>', '<pre><code>&lt;a href="…"&gt;x&lt;/a&gt;</code></pre><a href="…">example</a>')
        out = T.assemble(doc, '/research/t/', 'es', [], [], 'https://example.org', ['es'])
        self.assertIn('<a href="…">example</a>', out)
        self.assertIn('href="/research/t/data/x.csv"', out)

class TestAuditRules(unittest.TestCase):
    """Dec 20, 2026 translation audit: number words the digit check cannot see, and word lists that only warn."""
    SAT = 'Coins of 1,000 sats or more (a sat is a hundred-millionth of a bitcoin).'
    def test_sat_must_be_a_hundred_millionth(self):
        self.assertEqual(T.audit_errors(self.SAT, '1.000 sats o más (un sat es la cienmillonésima parte de un bitcoin).', 'es'), [])
        self.assertEqual(T.audit_errors(self.SAT, 'bitcoin का सौ मिलियनवाँ हिस्सा', 'hi'), [])
        self.assertTrue(T.audit_errors(self.SAT, '(एक sat बिटकॉइन का सौ-करोड़वाँ हिस्सा है)', 'hi'))   # one billionth, the real Hindi error
        self.assertTrue(T.audit_errors(self.SAT, '(un sat es la milésima parte de un bitcoin)', 'es'))
    def test_other_hundred_millionth_is_not_a_sat(self):
        self.assertEqual(T.audit_errors('a hundred-millionth of the supply', 'una parte', 'es'), [])
    def test_hindi_number_words_are_banned(self):
        self.assertTrue(T.audit_errors('about 5 million', 'लगभग पचास लाख', 'hi'))
        self.assertEqual(T.audit_errors('about 5 million', 'लगभग 5 मिलियन', 'hi'), [])
    def seg(self, en, kind='text'): return [{'en': en, 'kind': kind}]
    def test_extra_lint_patterns_and_en_trigger(self):
        """translations/lint-extra.json: per-language patterns, optionally gated by the English segment."""
        saved = T.TDIR; T.TDIR = os.path.join(T.ROOT, 'translations'); self.addCleanup(setattr, T, 'TDIR', saved)
        hit = lambda en, tr, lang: [m for _, m in T.lint_pairs(self.seg(en), [tr], lang) if 'lote' in m or 'agrup' in m]
        self.assertTrue(hit('Batching.', 'Agrupación.', 'es'))
        self.assertEqual(hit('Grouping by age.', 'Agrupación por edad.', 'es'), [])
        for lang, rules in (T.load(os.path.join(T.ROOT, 'translations', 'lint-extra.json')) or {}).items():
            if lang.startswith('_'): continue
            for r in rules:
                re.compile(r['re']); self.assertIn(r['level'], ('fail', 'warn'))
                if r.get('en_trigger'): re.compile(r['en_trigger'], re.S)
    def test_lint_warns_and_never_fails(self):
        self.assertTrue(T.lint_pairs(self.seg('Old coins'), ['Alte Coins ohne Ausgabe'], 'de'))
        self.assertTrue(T.lint_pairs(self.seg('Small coins are spent more often'), ['小口のコインがよく使われる'], 'ja'))
        self.assertEqual(T.lint_pairs(self.seg('Small coins are spent more often'), ['少額のコインがよく使われる'], 'ja'), [])
    def test_hindi_bitcoin_is_not_coin(self):
        self.assertEqual(T.lint_pairs(self.seg('Bitcoin moves'), ['बिटकॉइन चलता है'], 'hi'), [])
        self.assertTrue(T.lint_pairs(self.seg('Coins move'), ['कॉइन चलते हैं'], 'hi'))
    def test_proof_word_only_without_english_proof(self):
        self.assertTrue(T.lint_pairs(self.seg('This is not firmly established'), ['kesin olarak kanıtlanmış değil'], 'tr'))
        self.assertEqual(T.lint_pairs(self.seg('The test confirmed it'), ['test bunu kanıtladı'], 'tr'), [])
    def test_title_with_coin_must_say_bitcoin(self):
        self.assertTrue(T.lint_pairs(self.seg('Small coins move more', 'title'), ['Moedas pequenas se movem mais'], 'pt-BR'))
        self.assertEqual(T.lint_pairs(self.seg('Small coins move more', 'title'), ['Moedas pequenas de bitcoin se movem mais'], 'pt-BR'), [])
    def test_first_use_gloss(self):
        self.assertTrue(T.lint_pairs(self.seg('A coinbase transaction'), ['Una transacción coinbase'], 'es'))
        self.assertEqual(T.lint_pairs(self.seg('A coinbase transaction'), ['Una transacción coinbase (la que crea bitcoin nuevo)'], 'es'), [])

class TestEnglishFreeze(unittest.TestCase):
    """Dec 19, 2026: no English edit merges while the review batch of that page is out."""
    def test_edit_to_page_with_batch_in_flight_is_frozen(self):
        import translate
        lost = [('/research/a/', ['es', 'ko']), ('/research/b/', ['de'])]
        batches = {'claude/translations-a': [('/research/a/', 'es'), ('/research/c/', 'es')]}
        self.assertEqual(translate.frozen_pages(lost, batches), [('/research/a/', 'es', 'claude/translations-a')])

    def test_no_batch_or_other_page_is_not_frozen(self):
        import translate
        self.assertEqual(translate.frozen_pages([('/research/a/', ['es'])], {}), [])
        self.assertEqual(translate.frozen_pages([('/research/a/', ['es'])], {'x': [('/research/a/', 'ja')]}), [])
        self.assertEqual(translate.frozen_pages([], {'x': [('/research/a/', 'es')]}), [])

class TestEnglishWindow(unittest.TestCase):
    """Dec 20, 2026 Monday window; lifted Dec 23, 2026; restored Dec 27, 2026 (WINDOW_DAY = 0)."""
    def test_default_is_monday_only_since_dec_27(self):
        import datetime, zoneinfo, translate
        ny = zoneinfo.ZoneInfo('America/New_York')
        self.assertEqual(translate.WINDOW_DAY, 0)
        self.assertEqual(translate.window_open(datetime.datetime(2026, 12, 21, 9, tzinfo=ny)), (True, 'Monday'))
        self.assertEqual(translate.window_open(datetime.datetime(2026, 12, 22, 0, 5, tzinfo=ny)), (False, 'Tuesday'))

    def test_monday_only_when_configured(self):
        import datetime, zoneinfo, translate
        ny = zoneinfo.ZoneInfo('America/New_York')
        old = translate.WINDOW_DAY
        translate.WINDOW_DAY = 0
        try:
            self.assertEqual(translate.window_open(datetime.datetime(2026, 12, 22, 0, 5, tzinfo=ny)), (False, 'Tuesday'))
            self.assertEqual(translate.window_open(datetime.datetime(2026, 12, 20, 23, 30, tzinfo=ny)), (False, 'Sunday'))
            self.assertEqual(translate.window_open(datetime.datetime(2026, 12, 21, 9, tzinfo=ny)), (True, 'Monday'))
        finally: translate.WINDOW_DAY = old

class TestNewStudyReleaseSkipsWindow(unittest.TestCase):
    """Dec 27, 2026: a release (new study) changes generated index pages on any day; the Monday window must not fail it."""
    def run_git(self, cwd, *a): subprocess.run(['git', *a], cwd=cwd, check=True, capture_output=True)
    def test_adds_new_study(self):
        import translate
        d = tempfile.mkdtemp(); self.run_git(d, 'init', '-q'); self.run_git(d, 'config', 'user.email', 'a@b.c'); self.run_git(d, 'config', 'user.name', 'a')
        w = lambda p, t: (os.makedirs(os.path.dirname(os.path.join(d, p)), exist_ok=True), open(os.path.join(d, p), 'w').write(t))
        w('studies.json', json.dumps({'studies': [{'slug': 'a', 'published': True}, {'slug': 'b', 'published': False}]}))
        w('studies/a/index.html', 'x'); self.run_git(d, 'add', '-A'); self.run_git(d, 'commit', '-qm', 'base'); self.run_git(d, 'branch', 'base')
        old = translate.T.ROOT; translate.T.ROOT = d
        try:
            self.run_git(d, 'checkout', '-qb', 'edit'); w('content/x.html', 'y'); self.run_git(d, 'add', '-A'); self.run_git(d, 'commit', '-qm', 'edit')
            self.assertFalse(translate.adds_new_study('base'))                         # an English edit is not a release
            self.run_git(d, 'checkout', '-q', 'base'); self.run_git(d, 'checkout', '-qb', 'rel1'); w('studies/c/index.html', 'z')
            self.run_git(d, 'add', '-A'); self.run_git(d, 'commit', '-qm', 'rel'); self.assertTrue(translate.adds_new_study('base'))   # new study folder
            self.run_git(d, 'checkout', '-q', 'base'); self.run_git(d, 'checkout', '-qb', 'rel2')
            w('studies.json', json.dumps({'studies': [{'slug': 'a', 'published': True}, {'slug': 'b', 'published': True}]}))
            self.run_git(d, 'add', '-A'); self.run_git(d, 'commit', '-qm', 'publish b'); self.assertTrue(translate.adds_new_study('base'))   # booked study goes live
        finally: translate.T.ROOT = old

class TestFlaggedScope(Base):
    """Dec 20, 2026: a round 2-3 review sends only the segments the last review flagged or that were edited since."""
    def setUp(self):
        super().setUp()
        import copy, review
        self.R = review
        self.old = self.fill('es', ES)
        self.cur = copy.deepcopy(self.old)
        self.cur['segments'][3]['tr'] = self.cur['segments'][3]['tr'] + ' (revisado)'      # segment 4 edited
        with open(T.tfile('/research/t/', 'es'), 'w', encoding='utf-8') as fh: json.dump(self.cur, fh, ensure_ascii=False)
        self._orig = review.old_translation
        review.old_translation = lambda path, lang, want: self.old if want == T.tr_hash(self.old) else None

    def tearDown(self):
        self.R.old_translation = self._orig
        super().tearDown()

    def rec(self, findings, responses=None, **kw):
        r = {'translation_sha256': T.tr_hash(self.old), 'source_sha256': self.R.source_sha(self.cur), 'round': 1,
             'findings': findings, 'responses': responses or {}}
        r.update(kw); self.save(r)

    def scope(self):
        return self.R.flagged_scope('/research/t/', PAGE, 'es', T.load(T.tfile('/research/t/', 'es')))

    def test_edited_and_open_flagged_segments_only(self):
        self.rec([{'id': 'F1', 'severity': 'major', 'segment': 4}, {'id': 'F2', 'severity': 'critical', 'segment': 2},
                  {'id': 'F3', 'severity': 'minor', 'segment': 7}, {'id': 'F4', 'severity': 'major', 'segment': 6}],
                 {'F4': 'rejected: the English says the same'})
        self.assertEqual(self.scope(), [2, 4])       # 4 edited, 2 flagged and still open; minor and declined stay out

    def test_whole_page_when_no_earlier_review_or_page_level_finding(self):
        self.save({'translation_sha256': 'unknown', 'source_sha256': self.R.source_sha(self.cur), 'findings': []})
        self.assertIsNone(self.scope())                                          # reviewed text not in git
        self.rec([{'id': 'F1', 'severity': 'major', 'segment': 0}, {'id': 'F2', 'severity': 'major', 'segment': 'whole page'}])
        self.assertIsNone(self.scope())                                          # a finding about the whole page
        self.rec([], source_sha256='other')
        self.assertIsNone(self.scope())                                          # the English changed since: a full round

    def test_finding_without_a_real_segment_sends_the_whole_page(self):
        self.rec([{'id': 'F1', 'severity': 'major', 'segment': 0}, {'id': 'F2', 'severity': 'critical', 'segment': 3}])
        self.assertIsNone(self.scope())
        self.rec([{'id': 'F1', 'severity': 'major', 'segment': 99}])
        self.assertIsNone(self.scope())

    def test_declined_findings_on_unsent_segments_stay_in_the_record(self):
        import types
        self.rec([{'id': 'F1', 'severity': 'major', 'segment': 4, 'problem': 'p', 'fix': 'f'}, {'id': 'F2', 'severity': 'major', 'segment': 6, 'problem': 'q', 'fix': 'f'}],
                 {'F2': 'rejected: the English says the same'})
        t = T.load(T.tfile('/research/t/', 'es'))
        res = {'choices': [{'message': {'content': json.dumps({'verdict': 'ok', 'findings': []})}}], 'usage': {}}
        rec = self.R.write_review('/research/t/', 'es', t, res, 'bsha', 10, scope=[4])
        self.assertEqual(rec['scope_segments'], [4])
        self.assertEqual([f['id'] for f in rec['findings']], ['F2@r1'])
        self.assertEqual(rec['responses'], {'F2@r1': 'rejected: the English says the same'})
        self.assertEqual(T.status('/research/t/', PAGE, 'es')[0], 'ready')

    def test_most_of_the_page_goes_whole(self):
        self.rec([{'id': f'F{n}', 'severity': 'major', 'segment': n} for n in range(1, 8)])
        self.assertIsNone(self.scope())                                          # 7 of 9 segments: no saving

class HeldLanguages(unittest.TestCase):
    """translations/held.json: held languages' incomplete study pages are WAIT, never FAIL; everything else is unchanged."""
    def setUp(self):
        import translate as TR
        self.TR, self.old = TR, T.TDIR
        self.tmp = tempfile.mkdtemp(); T.TDIR = self.tmp
        json.dump({'study_pages': {'langs': ['hi'], 'reason': 'test reason'}}, open(os.path.join(self.tmp, 'held.json'), 'w'))

    def tearDown(self):
        T.TDIR = self.old

    def test_study_page_in_held_language(self):
        self.assertTrue(self.TR.is_held('/research/t/', 'hi'))
        self.assertIn('test reason', self.TR.held_note('/research/t/', 'hi'))

    def test_other_language_notes_and_index_are_not_held(self):
        self.assertFalse(self.TR.is_held('/research/t/', 'es'))
        self.assertFalse(self.TR.is_held('/methods/notes/n/', 'hi'))
        self.assertFalse(self.TR.is_held('/research/', 'hi'))

    def test_no_file_holds_nothing(self):
        os.remove(os.path.join(self.tmp, 'held.json'))
        self.assertFalse(self.TR.is_held('/research/t/', 'hi'))

class InterimLandingPages(unittest.TestCase):
    def test_interim_list_covers_landing_pages_with_notice_text(self):
        self.assertEqual(T.interim_langs('/_home/'), set(T.LANGS))
        self.assertEqual(set(T.INTERIM), set(T.LANGS))
        self.assertEqual(T.interim_langs('/about/'), set(T.LANGS))   # '*' covers every page (founder, Dec 23)

    def test_notice_claims_a_review_only_when_there_was_one(self):
        self.assertEqual(set(T.INTERIM_UNREVIEWED), set(T.LANGS))
        doc = '<!DOCTYPE html>\n<html lang="en"><head><title>T</title></head><body><main id="main"><h1>T</h1></main></body></html>'
        segs = T.extract(doc)
        page = lambda **k: T.assemble(doc, '/about/', 'es', [s['en'] for s in segs], segs, 'https://x', [], interim=True, **k)
        self.assertIn(T.INTERIM['es'], page(reviewed=True))
        self.assertIn(T.INTERIM_UNREVIEWED['es'], page())
        self.assertNotIn('revisada', page())
        from unittest import mock
        with mock.patch.object(T, 'load', return_value={}):
            for waiting, st, want in (([], 'blocked', True), ([{}], 'blocked', False), ([], 'unreviewed', False)):
                with mock.patch.object(T, 'delta_pending', return_value=(waiting, 0)):
                    self.assertEqual(T.text_reviewed('/about/', 'es', st), want)
        for l in T.LANGS:      # same notice, only the review claim gone: the English page stays named as the official version
            self.assertIn(T.INTERIM_UNREVIEWED[l][-12:], T.INTERIM[l])

    def test_stub_forwards_to_english_page(self):
        html_ = T.landing_stub('https://example.org', 'es', '/about/')
        self.assertIn('url=https://example.org/about/', html_)
        self.assertIn('noindex', html_)


class DirectReview(unittest.TestCase):
    def test_direct_sends_each_request_and_stops_at_the_budget(self):
        import io, contextlib, review as R
        items = [{'id': f'r{i}', 'page': '/p/', 'lang': 'es'} for i in range(3)]
        lines = [json.dumps({'custom_id': f'r{i}', 'body': {'model': 'm'}}) for i in range(3)]
        sent, saved = [], (R.chat, R.apply_results, R.PRICE)
        R.chat = lambda key, body: (sent.append(body), (200, {'usage': {}}))[1]
        R.apply_results = lambda its, res, sha: 5.0
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                R.direct(type('A', (), {'max_usd': 5.0})(), 'k', lines, items, 'brief')
        finally:
            R.chat, R.apply_results, R.PRICE = saved
        self.assertIn('DIRECT_STOPPED', out.getvalue()); self.assertIn('DIRECT_SPEND', out.getvalue())
        self.assertGreaterEqual(len(sent), 1)

    def test_spend_limit_error_stops_and_is_reported(self):
        import io, contextlib, review as R
        saved = (R.chat, R.PRICE)
        R.chat = lambda key, body: (429, {'error': 'You exceeded your current quota, please check your plan and billing'})
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                R.direct(type('A', (), {'max_usd': 50})(), 'k', [json.dumps({'custom_id': 'r0', 'body': {}})], [{'id': 'r0', 'page': '/p/', 'lang': 'es'}], 'b')
        finally:
            R.chat, R.PRICE = saved
        self.assertIn('DIRECT_STOPPED: OpenAI spend or rate limit', out.getvalue())


class TestSettleRule(unittest.TestCase):
    """Dec 27, 2026: the nightly batch holds a page whose English changed in the last N hours (never longer than 72 h)."""
    def setUp(self):
        import review as R
        self.R = R; self.now = 1_000_000_000; self.H = 3600
        self.saved = R.english_change_times
    def tearDown(self): self.R.english_change_times = self.saved
    def at(self, *hours_ago): self.R.english_change_times = lambda p, l, limit=40: [self.now - h * self.H for h in hours_ago]
    def test_rules(self):
        S = lambda h: self.R.settled('/p/', 'es', h, now=self.now)
        self.at(1); self.assertFalse(S(20))                  # edited an hour ago: held
        self.assertTrue(S(0))                                # manual urgent submit
        self.at(21); self.assertTrue(S(20))                  # quiet for 21 hours: sent
        self.at(); self.assertTrue(S(20))                    # no history: sent
        self.at(2, 20, 38, 56); self.assertFalse(S(20))      # chain of edits 58 hours long: still held
        self.at(2, 20, 38, 56, 74); self.assertTrue(S(20))   # chain over 72 hours: sent, never starved
        self.at(2, 60); self.assertFalse(S(20))              # old edit is a separate chain
    def test_fix_only_commits_do_not_restart(self):
        import subprocess, json
        R = self.R
        def doc(en): return json.dumps({'segments': [{'en': en, 'tr': 'x'}]})
        blobs = {'c3': doc('A'), 'c2': doc('A'), 'c1': doc('B')}   # c3 only fixes the translation; English changed at c2
        def fake(args, **k):
            class O: pass
            o = O(); o.returncode = 0
            o.stdout = 'c3 300\nc2 200\nc1 100' if args[1] == 'log' else blobs[args[2].split(':')[0]]
            return o
        saved = subprocess.run; subprocess.run = fake
        try: self.assertEqual(R.english_change_times('/p/', 'es'), [200, 100])
        finally: subprocess.run = saved


class StaleOnBase(unittest.TestCase):
    """Dec 28, 2026: translations that went out of date on main must not turn every other pull request red."""
    def test_touched_files(self):
        import subprocess, tempfile
        import translate as X
        saved = X.T.ROOT
        with tempfile.TemporaryDirectory() as d:
            def git(*a): subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *a], cwd=d, check=True, capture_output=True)
            def put(name, text):
                os.makedirs(os.path.join(d, 'translations', 'p'), exist_ok=True)
                with open(os.path.join(d, 'translations', 'p', name), 'w') as f: f.write(text)
            git('init', '-q', '-b', 'main'); put('es.json', 'a'); put('de.json', 'a'); git('add', '-A'); git('commit', '-qm', '1')
            git('checkout', '-qb', 'work'); put('es.json', 'b'); git('commit', '-qam', '2')
            git('checkout', '-q', 'main'); put('de.json', 'c'); git('commit', '-qam', '3'); git('checkout', '-q', 'work')
            X.T.ROOT = d
            try:
                self.assertEqual(X.touched_files('main'), {'translations/p/es.json'})   # main's own later edit is not ours
                self.assertIsNone(X.touched_files('no-such-ref'))                       # git cannot say: nothing is excused
            finally: X.T.ROOT = saved
    def test_incomplete_at(self):
        import tempfile
        import translate as X
        def run(script):
            with tempfile.TemporaryDirectory() as d:
                os.makedirs(os.path.join(d, 'tools', 'translate'))
                with open(os.path.join(d, 'tools', 'translate', 'translate.py'), 'w') as f: f.write(script)
                return X.incomplete_at(d)
        out = "print('PASS /es/a/: ready'); print('FAIL /es/data/: incomplete'); print('FAIL /de/b/: failing')\n"
        self.assertEqual(run(out + "raise SystemExit(1)"), {'/es/data/'})
        self.assertIsNone(run(out + "raise ValueError"))      # the base's own check broke: nothing is excused
        self.assertIsNone(run("raise SystemExit(1)"))


if __name__ == '__main__':
    unittest.main()
