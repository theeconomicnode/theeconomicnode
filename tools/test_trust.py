#!/usr/bin/env python3
"""Tests for the trust steps: figure rebuild check, protocol ledger, Zenodo metadata. No network.

  python3 -m unittest tools/test_trust.py -v
"""
import hashlib, json, os, shutil, sys, tempfile, textwrap, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ledger_check, rebuild_check, zenodo_meta, rerun_meta

REBUILD = textwrap.dedent('''
    import csv, os, sys
    out = sys.argv[1]
    rows = list(csv.reader(open(os.path.join("data", "daily.csv"))))
    total = sum(int(r[1]) for r in rows[1:])
    open(os.path.join(out, "total.csv"), "w").write(f"metric,value\\noutputs,{total}\\n")
    os.makedirs(os.path.join(out, "charts"), exist_ok=True)
    open(os.path.join(out, "charts", "bars.svg"), "w").write(f"<svg><text>{total}</text></svg>\\n")
''')


def make_study(top):
    d = os.path.join(top, 'studies', 'dummy')
    for sub in ('data', 'code', 'outputs/charts'):
        os.makedirs(os.path.join(d, sub))
    open(os.path.join(d, 'data', 'daily.csv'), 'w').write('day,n\n2026-01-01,3\n2026-01-02,4\n')
    open(os.path.join(d, 'code', 'rebuild.py'), 'w').write(REBUILD)
    open(os.path.join(d, 'outputs', 'total.csv'), 'w').write('metric,value\noutputs,7\n')
    open(os.path.join(d, 'outputs', 'charts', 'bars.svg'), 'w').write('<svg><text>7</text></svg>\n')
    return d


class RebuildCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.d = make_study(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_identical_outputs_pass(self):
        ok, msg = rebuild_check.rebuild(self.d)
        self.assertTrue(ok, msg)
        self.assertIn('2 output file(s)', msg)

    def test_changed_data_fails_with_the_differing_line(self):
        open(os.path.join(self.d, 'data', 'daily.csv'), 'a').write('2026-01-03,1\n')
        ok, msg = rebuild_check.rebuild(self.d)
        self.assertFalse(ok)
        self.assertIn('differs: total.csv', msg)
        self.assertIn('+outputs,8', msg)

    def test_hand_edited_chart_fails(self):
        open(os.path.join(self.d, 'outputs', 'charts', 'bars.svg'), 'w').write('<svg><text>9</text></svg>\n')
        ok, msg = rebuild_check.rebuild(self.d)
        self.assertFalse(ok)
        self.assertIn('charts/bars.svg', msg)

    def test_missing_and_extra_files_fail(self):
        open(os.path.join(self.d, 'outputs', 'old.csv'), 'w').write('x\n')
        os.remove(os.path.join(self.d, 'outputs', 'total.csv'))
        ok, msg = rebuild_check.rebuild(self.d)
        self.assertFalse(ok)
        self.assertIn('missing from the rebuild: old.csv', msg)
        self.assertIn('not in outputs/: total.csv', msg)

    def test_failing_script_fails(self):
        open(os.path.join(self.d, 'code', 'rebuild.py'), 'w').write('raise SystemExit("boom")\n')
        ok, msg = rebuild_check.rebuild(self.d)
        self.assertFalse(ok)
        self.assertIn('boom', msg)


def make_proof(path, content=b'frozen protocol', height=900000, attested=True):
    from opentimestamps.core.notary import BitcoinBlockHeaderAttestation, PendingAttestation
    from opentimestamps.core.op import OpAppend, OpSHA256
    from opentimestamps.core.serialize import StreamSerializationContext
    from opentimestamps.core.timestamp import DetachedTimestampFile, Timestamp
    digest = hashlib.sha256(content).digest()
    ts = Timestamp(digest)
    leaf = ts.ops.add(OpAppend(b'\x07' * 16)).ops.add(OpSHA256())
    if attested:
        leaf.attestations.add(BitcoinBlockHeaderAttestation(height))
    else:
        leaf.attestations.add(PendingAttestation('https://alice.btc.calendar.opentimestamps.org'))
    with open(path, 'wb') as f:
        DetachedTimestampFile(OpSHA256(), ts).serialize(StreamSerializationContext(f))
    return digest.hex(), leaf.msg[::-1].hex()


class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.old = ledger_check.LEDGER_DIR, ledger_check.LEDGER
        ledger_check.LEDGER_DIR = os.path.join(self.tmp, 'protocol-ledger')
        ledger_check.LEDGER = os.path.join(ledger_check.LEDGER_DIR, 'ledger.csv')
        os.makedirs(os.path.join(ledger_check.LEDGER_DIR, 'proofs'))
        open(ledger_check.LEDGER, 'w').write(','.join(ledger_check.COLS) + '\n')
        self.sha, self.root = make_proof(os.path.join(self.tmp, 'p.ots'))

    def tearDown(self):
        ledger_check.LEDGER_DIR, ledger_check.LEDGER = self.old
        shutil.rmtree(self.tmp)

    def explorer(self, root, ts=1765290000, other=None):
        def get(url):
            if '/block-height/' in url: return 'blockhash'
            if other and other in url: return json.dumps({'merkle_root': '00' * 32, 'timestamp': ts})
            return json.dumps({'merkle_root': root, 'timestamp': ts})
        return get

    def add(self):
        ledger_check.add(os.path.join(self.tmp, 'p.ots'), '2026-12-09T14:27Z')

    def test_add_then_online_check_gives_block_time_then_passes(self):
        self.add()
        bad = ledger_check.check(online=True, get=self.explorer(self.root))
        self.assertEqual(len(bad), 1)
        self.assertIn('block_time_utc should be 2025-12-09T14:20Z', bad[0])
        text = open(ledger_check.LEDGER).read().rstrip('\n') + '2025-12-09T14:20Z\n'
        open(ledger_check.LEDGER, 'w').write(text)
        self.assertEqual(ledger_check.check(online=True, get=self.explorer(self.root)), [])
        self.assertEqual(ledger_check.check(), [])

    def test_wrong_block_fails(self):
        self.add()
        bad = ledger_check.check(online=True, get=self.explorer('ab' * 32))
        self.assertTrue(any('does NOT match block 900000' in b for b in bad), bad)

    def test_explorers_disagreeing_fails(self):
        self.add()
        bad = ledger_check.check(online=True, get=self.explorer(self.root, other='blockstream'))
        self.assertTrue(any('explorers disagree' in b for b in bad), bad)

    def test_pending_proof_is_refused(self):
        make_proof(os.path.join(self.tmp, 'pending.ots'), b'other', attested=False)
        with self.assertRaises(SystemExit) as e:
            ledger_check.add(os.path.join(self.tmp, 'pending.ots'), '2026-12-09T14:27Z')
        self.assertIn('no Bitcoin attestation', str(e.exception))

    def test_proof_for_another_file_fails(self):
        self.add()
        make_proof(os.path.join(ledger_check.LEDGER_DIR, 'proofs', f'{self.sha}.ots'), b'something else')
        bad = ledger_check.check()
        self.assertTrue(any('different file' in b for b in bad), bad)

    def test_row_with_title_like_extra_column_fails(self):
        open(ledger_check.LEDGER, 'a').write(f'{self.sha},2026-12-09T14:27Z,proofs/{self.sha}.ots,900000,,Study 1\n')
        self.assertTrue(any('columns' in b for b in ledger_check.check()))


STUDY = {
    'id': '1', 'slug': 'does-anyone-price-in-bitcoin', 'title': 'Does anyone price in bitcoin?', 'version': '1.0',
    'date': '2027-01-15', 'question': 'Do on-chain amounts look chosen in dollars or in bitcoin?',
    'short_answer': 'Mostly dollars for small amounts.', 'territory': 'Human economic behaviour', 'claim_type': 'descriptive',
    'limitations': ['Outputs are not payments.'], 'concept_doi': '10.5281/zenodo.100', 'doi': '10.5281/zenodo.101',
    'references': [{'citation': 'BitMEX Research (2020). Output precision', 'url': 'https://example.org/a'},
                   {'citation': 'Baquero and Menezes (2026)', 'arxiv': '2605.21316'},
                   {'citation': 'Kristoufek (2021)', 'doi': '10.1000/xyz'},
                   {'citation': 'Yermack (2013)', 'url': 'https://www.nber.org/papers/w19747'}],
    'sources': [{'name': 'Kraken OHLC', 'url': 'https://example.org/ohlc'}],
    'provenance': {'repo_commit': 'abc1234'},
}


class Zenodo(unittest.TestCase):
    def test_revised_study_is_cited_by_its_superseded_doi_until_the_new_one_exists(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'a-study'))
            with open(os.path.join(d, 'a-study', 'study.json'), 'w', encoding='utf-8') as f:
                json.dump({'supersedes': [{'version': '1.2', 'doi': '10.5281/zenodo.7'},
                                          {'version': '1.1', 'doi': '10.5281/zenodo.3'}]}, f)
            self.assertEqual(zenodo_meta._citable_doi({'slug': 'a-study', 'doi': ''}, d), '10.5281/zenodo.7')
            self.assertEqual(zenodo_meta._citable_doi({'slug': 'a-study', 'doi': '10.5281/zenodo.9'}, d), '10.5281/zenodo.9')
            self.assertEqual(zenodo_meta._citable_doi({'slug': 'no-such-study', 'doi': ''}, d), '')

    def test_standard_fields(self):
        m = json.loads(zenodo_meta.zenodo(STUDY))
        self.assertEqual(m['creators'], [{'name': 'The Economic Node'}])
        self.assertEqual(m['title'], 'Does anyone price in bitcoin? (v1.0)')
        self.assertEqual(m['doi'], '10.5281/zenodo.101')
        rel = {(r['relation'], r['identifier']) for r in m['related_identifiers']}
        self.assertIn(('isVariantFormOf', 'https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/'), rel)
        self.assertIn(('isVersionOf', 'https://doi.org/10.5281/zenodo.100'), rel)
        self.assertIn(('cites', 'https://doi.org/10.1000/xyz'), rel)
        self.assertIn(('cites', 'https://doi.org/10.48550/arXiv.2605.21316'), rel)  # arXiv's DataCite DOI
        self.assertIn(('cites', 'https://doi.org/10.3386/w19747'), rel)  # NBER working paper DOI by rule
        self.assertIn(('cites', 'https://example.org/a'), rel)  # no DOI: the URL, so the citation is still recorded
        self.assertIn(('isDerivedFrom', 'https://example.org/ohlc'), rel)
        self.assertIn(('isCompiledBy', 'https://github.com/theeconomicnode/theeconomicnode/tree/abc1234/studies/does-anyone-price-in-bitcoin'), rel)
        self.assertIn(('isSupplementedBy', 'https://theeconomicnode.com/data/does-anyone-price-in-bitcoin/v1/datapackage.json'), rel)
        self.assertEqual(len(m['references']), 4)
        self.assertIn('arXiv:2605.21316. https://doi.org/10.48550/arXiv.2605.21316', m['references'][1])
        self.assertIn('not peer review', m['notes'])

    def test_plain_deposit_applies_only_to_versions_revised_from_the_cutoff(self):
        prior = dict(STUDY, date='2026-12-11')
        old = json.loads(zenodo_meta.zenodo(prior))
        self.assertFalse(zenodo_meta.plain_deposit(prior))
        self.assertIn('frozen protocol with its timestamp proof', old['description'])
        sj = dict(STUDY, finding_sentence='Small on-chain amounts were round in dollars far more often than in bitcoin.',
                  reader_question='Are small amounts round in dollars?', does_not_show='It does not show what anyone priced.',
                  limitations=['Spends, not people.', 'Percentile fee rates are not what users paid.'], period='2016-2024',
                  changelog=[{'date': zenodo_meta.PLAIN_DEPOSIT_FROM, 'version': '1.1', 'type': 'revision', 'text': 'x'}])
        self.assertTrue(zenodo_meta.plain_deposit(sj))
        m = json.loads(zenodo_meta.zenodo(sj))
        self.assertTrue(m['description'].startswith('<p>Small on-chain amounts were round in dollars'))
        for bad in ('frozen protocol', 'timestamp proof'):
            self.assertNotIn(bad, m['description'])
        self.assertNotIn('Percentile', m['description'])      # jargon limitations stay in the full study
        self.assertIn('Spends, not people.', m['description'])
        self.assertIn('not peer review', m['notes'])
        self.assertIn('Small on-chain amounts', zenodo_meta.cff(sj))

    def test_description_and_abstract_lead_with_the_finding(self):
        # Founder, Dec 19, 2026: from FINDING_LED_FROM the deposit and citation lead with the standalone finding sentence
        sj = dict(STUDY, finding_sentence='Small on-chain amounts were round in dollars far more often than in bitcoin.')
        self.assertIn('<p>Small on-chain amounts were round in dollars', json.loads(zenodo_meta.zenodo(sj))['description'])
        self.assertIn('abstract: "Small on-chain amounts were round in dollars', zenodo_meta.cff(sj))
        old = dict(sj, date='2026-12-11')   # earlier studies keep their signed metadata until their next version
        self.assertIn('<p>Mostly dollars for small amounts.</p>', json.loads(zenodo_meta.zenodo(old))['description'])

    def test_related_entries_name_studies(self):
        # study.json related holds {"study": id, "relation": ...} entries; an earlier study of ours with a DOI is referenced
        reg = {'studies': [{'id': 8, 'slug': 'fees', 'date': '2026-12-11', 'doi': '10.5281/zenodo.8'},
                           {'id': 9, 'slug': 'later', 'date': '2027-02-01', 'doi': '10.5281/zenodo.9'}]}
        sj = dict(STUDY, related=[{'study': '8', 'relation': 'provides_context'}, {'study': '9', 'relation': 'builds_on'}])
        old = zenodo_meta.REG
        zenodo_meta.REG = reg
        try:
            rel = {(r['relation'], r['identifier']) for r in json.loads(zenodo_meta.zenodo(sj))['related_identifiers']}
        finally:
            zenodo_meta.REG = old
        self.assertIn(('references', 'https://doi.org/10.5281/zenodo.8'), rel)
        self.assertNotIn(('references', 'https://doi.org/10.5281/zenodo.9'), rel)  # later: added live by the deposit sync

    def test_minimal_study_has_no_empty_identifiers(self):
        sj = {k: v for k, v in STUDY.items() if k not in ('concept_doi', 'doi', 'references', 'sources', 'provenance')}
        m = json.loads(zenodo_meta.zenodo(sj))
        rels = [r['relation'] for r in m['related_identifiers']]
        # the page, the code folder (no commit recorded) and the dataset links (this study has data); nothing empty
        self.assertEqual(rels[:2], ['isVariantFormOf', 'isCompiledBy'])
        self.assertEqual(set(rels[2:]), {'isSupplementedBy'})
        self.assertTrue(all(r['identifier'] for r in m['related_identifiers']))
        self.assertNotIn('references', m)
        self.assertNotIn('doi', m)

    def test_check_detects_stale_files(self):
        tmp = tempfile.mkdtemp()
        try:
            json.dump(STUDY, open(os.path.join(tmp, 'study.json'), 'w'))
            self.assertEqual(len(zenodo_meta.check(tmp)), 2)
            zenodo_meta.main([tmp])
            self.assertEqual(zenodo_meta.check(tmp), [])
            json.dump(dict(STUDY, version='1.1'), open(os.path.join(tmp, 'study.json'), 'w'))
            self.assertTrue(all('out of date' in b for b in zenodo_meta.check(tmp)))
        finally:
            shutil.rmtree(tmp)

    def test_citation_cff_is_valid_yaml_shape(self):
        text = zenodo_meta.cff(STUDY)
        self.assertIn('cff-version: 1.2.0', text)
        self.assertIn('doi: "10.5281/zenodo.101"', text)
        self.assertIn('  - name: "The Economic Node"', text)



class FreshnessMissing(unittest.TestCase):
    """release_check 12 without a freshness block (Dec 18, 2026)."""
    def setUp(self):
        import release_check
        self.f = release_check.freshness_missing

    def test_new_study_without_block_fails(self):
        self.assertEqual(self.f({'id': 'F99'})[0], 'FAIL')

    def test_pending_with_reason_warns(self):
        lvl, msg = self.f({'id': 'F99', 'freshness_pending': {'reason': 'frozen code needs the 10,000+ BTC cohort input',
                                                               'needs': 'the Monday refresh to extend p016'}})
        self.assertEqual(lvl, 'WARN'); self.assertIn('p016', msg)

    def test_pending_without_reason_fails(self):
        self.assertEqual(self.f({'id': 'F99', 'freshness_pending': {'reason': 'later'}})[0], 'FAIL')

    def test_study_from_before_the_rule_warns(self):
        self.assertEqual(self.f({'id': '9'})[0], 'WARN')


class DoiCheck(unittest.TestCase):
    """release_check 28: a live study carries a DOI once the grace days are over."""
    def setUp(self):
        import datetime, release_check
        self.f, self.today = release_check.doi_status, datetime.date(2026, 12, 16)

    def reg(self, **row):
        return {'studies': [dict({'id': '20', 'published': True, 'date': '2026-12-10', 'doi': None}, **row)]}

    def test_unpublished_passes(self):
        self.assertEqual(self.f({'id': '20'}, {'studies': []}, self.today)[0], 'PASS')

    def test_live_without_doi_fails_after_grace(self):
        self.assertEqual(self.f({'id': '20'}, self.reg(), self.today)[0], 'FAIL')

    def test_just_published_warns(self):
        self.assertEqual(self.f({'id': '20'}, self.reg(date='2026-12-15'), self.today)[0], 'WARN')

    def test_matching_doi_passes_and_mismatch_fails(self):
        d = '10.5281/zenodo.1'
        self.assertEqual(self.f({'id': '20', 'doi': d}, self.reg(doi=d), self.today)[0], 'PASS')
        self.assertEqual(self.f({'id': '20', 'doi': d}, self.reg(), self.today)[0], 'FAIL')


class Layer1Wording(unittest.TestCase):
    """release_check 15: no process or audit wording in layer 1."""
    def setUp(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        self.f = release_check.layer1_errors

    def test_story_passes_and_collapsed_audit_is_ignored(self):
        page = ('<main><p class="outcome">Research outcome <b>Confirmed, narrower.</b> Tested against predictions fixed before '
                'the results were examined.</p><p>Token protocols may matter.</p><details class="layer" id="evidence"><summary>L2'
                '</summary><p>The protocol was timestamped; an AI red team reviewed it.</p><details><summary>x</summary></details>'
                '<p>Confirmatory run.</p></details></main>')
        self.assertEqual(self.f(page), [])

    def test_audit_wording_in_article_fails(self):
        for text in ('Confirmed under the frozen protocol, then reviewed.', 'An AI red team answered.', 'both pre-registered checks',
                     'the confirmatory scan re-read'):
            self.assertTrue(self.f(f'<main><p>{text}</p></main>'), text)


class MentionLinks(unittest.TestCase):
    """release_check 16: named sources are linked wherever mentioned."""
    META = {'mentions': [{'name': 'B', 'text': ['Vijay Boyapati', 'Boyapati'], 'url': 'https://example.org/b'}],
            'references': [{'citation': 'B (2018)', 'url': 'https://example.org/b'}]}

    def setUp(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        self.f = release_check.mention_errors

    def test_linked_everywhere_passes(self):
        page = '<main><p>An essay by <a href="https://example.org/b">Vijay Boyapati</a> argues.</p><li>See <a href="https://example.org/b">Boyapati</a>.</li></main>'
        self.assertEqual(self.f(self.META, page), [])

    def test_unlinked_mention_fails(self):
        page = '<main><p>An essay by <a href="https://example.org/b">Vijay Boyapati</a>.</p><p>Boyapati again, unlinked.</p></main>'
        self.assertTrue(self.f(self.META, page))

    def test_missing_list_or_reference_url_fails(self):
        self.assertTrue(self.f({}, '<main></main>'))
        self.assertTrue(self.f({**self.META, 'references': [{'citation': 'X'}]}, '<main></main>'))


class OpenLinks(unittest.TestCase):
    """release_check 17: no links that need a sign-in."""
    def setUp(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        self.f = release_check.link_errors

    def test_site_links_pass(self):
        self.assertEqual(self.f('<a href="/research/s/materials/#reviews">r</a> <a href="https://github.com/o/r/releases/download/x/a.mp3">a</a>'), [])

    def test_private_and_browse_links_fail(self):
        self.assertTrue(self.f('<a href="https://github.com/theeconomicnode/research/blob/main/x.md">x</a>'))
        self.assertTrue(self.f('<a href="https://github.com/theeconomicnode/theeconomicnode/tree/main/studies/s/reviews">x</a>'))

class Relations(unittest.TestCase):
    """release_check 18: themes and typed relations."""
    SITE = {'research_relations': {'_note': 'x', 'builds_on': 'Builds on', 'provides_context': 'Provides context', 'qualifies': 'Qualifies'},
            'finding_kinds': {'observation': 'Observation'}, 'finding_statuses': {'supported': 'Supported'},
            'research_themes': {'questions': ['How Bitcoin functions as money']}}
    REG = {'studies': [{'id': '1', 'slug': 'a'}, {'id': '8', 'slug': 'b'}]}
    TH = {'question': 'How Bitcoin functions as money', 'mechanism': ['unit of account'], 'measurement': ['round amounts']}
    BASE = {'measures': ['fee-burden'], 'open_questions': [{'id': 'next-one', 'text': 'A question?'}], 'what_it_adds': 'A first count.',
            'findings': [{'id': 'F1', 'kind': 'observation', 'status': 'supported', 'text': 'Something counted.',
                          'basis': {'evidence': 'confirmatory', 'test': 'T1'}}]}
    def setUp(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        self.f = lambda m: release_check.relation_errors(dict(self.BASE, **m), self.SITE, self.REG)

    def test_explorer_theme(self):
        import json, shutil, tempfile
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        d = tempfile.mkdtemp()
        try:
            with open(os.path.join(d, 'explorer-themes.json'), 'w') as f:
                json.dump({'themes': [{'name': 'Unit of account', 'question': 'How Bitcoin functions as money'}],
                           'studies': {'a': 'Unit of account', 'b': 'Gone'}}, f)
            g = lambda slug, q='How Bitcoin functions as money': release_check.explorer_theme_errors(
                {'slug': slug, 'themes': {'question': q}}, d)
            self.assertEqual(g('a'), [])
            self.assertTrue(g('a', 'Something else'))   # theme under another big question
            self.assertTrue(g('b'))                     # theme not in the list
            self.assertTrue(g('c'))                     # no theme
        finally:
            shutil.rmtree(d)

    def test_measures_and_question_ids(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        g = lambda m: release_check.relation_errors(dict({'id': '1', 'themes': self.TH, 'related': []}, **m), self.SITE, self.REG)
        self.assertTrue(g({'open_questions': []}))                                   # no measures
        self.assertTrue(g({'measures': ['no-such-measure'], 'open_questions': []}))
        self.assertTrue(g({'measures': ['fee-burden'], 'open_questions': [{'id': 'Bad Id', 'text': 'x'}]}))
        self.assertEqual(g(dict(self.BASE, open_questions=[])), [])

    def test_findings_and_changelog(self):
        self.assertTrue(self.f({'id': '1', 'themes': self.TH, 'related': [], 'findings': [{'id': 'f-1', 'kind': 'observation', 'status': 'supported', 'text': 'x'}]}))
        self.assertTrue(self.f({'id': '1', 'themes': self.TH, 'related': [], 'findings': [{'id': 'F1', 'kind': 'guess', 'status': 'supported', 'text': 'x'}]}))
        fb = lambda b: self.f({'id': '1', 'themes': self.TH, 'related': [], 'findings': [dict(self.BASE['findings'][0], basis=b)]})
        self.assertTrue(fb({'evidence': 'confirmed'}))                              # not one of the three labels
        self.assertTrue(fb({'evidence': 'confirmatory'}))                           # confirmatory must name its test
        self.assertEqual(fb({'evidence': 'interpretive'}), [])
        self.assertEqual([x[:4] for x in fb(None)], ['WARN'])                       # missing basis is a warning
        self.assertTrue(self.f({'id': '1', 'themes': self.TH, 'related': [], 'changelog': [{'date': '2026-12-10', 'type': 'correction', 'text': 'x'}]}))
        self.assertTrue(self.f({'id': '1', 'themes': self.TH, 'related': [{'study': 'b', 'relation': 'builds_on', 'note': 'Reuses the same size classes on fees.', 'findings': ['F1']}]}))

    def test_explicit_none_and_typed_pass(self):
        self.assertEqual(self.f({'id': '1', 'themes': self.TH, 'related': []}), [])
        self.assertTrue(all(e.startswith('WARN') for e in self.f({'id': '1', 'themes': self.TH, 'related': [{'study': '99', 'relation': 'builds_on', 'note': 'Not published yet but planned.'}]})))
        self.assertEqual(self.f({'id': '1', 'themes': self.TH, 'related': [{'study': 'b', 'relation': 'builds_on', 'note': 'Reuses the same size classes on fees.'}]}), [])

    def test_missing_bare_or_bad_fail(self):
        self.assertTrue(self.f({'id': '1', 'themes': self.TH}))
        self.assertTrue(self.f({'id': '1', 'themes': self.TH, 'related': ['8']}))
        self.assertTrue(self.f({'id': '1', 'themes': self.TH, 'related': [{'study': '8', 'relation': 'similar', 'note': 'Reuses the same size classes on fees.'}]}))
        self.assertTrue(self.f({'id': '1', 'themes': dict(self.TH, question='Other'), 'related': []}))

class WhatItAdds(unittest.TestCase):
    """release_check 18: what_it_adds sits in layer 2 under "What this adds to earlier work", with earlier work linked."""
    M = {'what_it_adds': 'A first side-by-side count.'}
    def page(self, sec):
        return f'<main><p>Article.</p><details class="layer" id="evidence"><section>{sec}</section></details></main>'
    def test_in_layer2_with_link_passes(self):
        import release_check as rc
        self.assertEqual(rc.adds_errors(self.M, self.page('<h3>What this adds to earlier work</h3><p>A first side-by-side count.</p><p><a href="https://example.org/p">Earlier paper</a></p>')), [])
    def test_only_in_layer1_fails(self):
        import release_check as rc
        pg = '<main><p>A first side-by-side count.</p><details class="layer" id="evidence"><section><h3>Definitions</h3></section></details></main>'
        self.assertTrue(rc.adds_errors(self.M, pg))
    def test_older_study_in_layer1_warns(self):
        import release_check as rc
        pg = '<main><p>A first side-by-side count.</p><details class="layer" id="evidence"><section><h3>Definitions</h3></section></details></main>'
        r = rc.adds_errors(dict(self.M, date='2026-12-10'), pg)
        self.assertTrue(r and all(x.startswith('WARN ') for x in r))
    def test_no_link_fails(self):
        import release_check as rc
        self.assertTrue(rc.adds_errors(self.M, self.page('<h3>What this adds to earlier work</h3><p>A first side-by-side count.</p>')))


if __name__ == '__main__':
    unittest.main()


class PriorWorkGate(unittest.TestCase):
    """release_check 13: publication is blocked while any prior-work source is unread."""
    def setUp(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        self.f = release_check.prior_work_errors

    def test_all_read_passes(self):
        meta = {'prior_work': [{'citation': 'A (2020)', 'status': 'read', 'how': 'full text'}]}
        self.assertEqual(self.f(meta, '<p>Closest prior work is A (2020).</p>'), [])

    def test_missing_list_fails(self):
        self.assertTrue(self.f({}, ''))

    def test_unread_source_fails(self):
        meta = {'prior_work': [{'citation': 'B (2026)', 'status': 'unread', 'how': ''}]}
        errs = self.f(meta, '')
        self.assertTrue(any('B (2026)' in e for e in errs))

    def test_page_saying_still_to_read_fails(self):
        meta = {'prior_work': [{'citation': 'A', 'status': 'read', 'how': 'full text'}]}
        for text in ('<p><b>Still to read before publishing.</b></p>', 'We haven\u2019t yet read it.', 'two papers have not been read'):
            self.assertTrue(self.f(meta, text), text)

class ReadingStructure(unittest.TestCase):
    """release_check 14: finding, "In 30 seconds", layers menu; technical summary opens layer 2; layers collapsed."""
    GOOD = ('<main><p class="lede">q</p><h2>The finding in one sentence</h2><p>f</p><h2>In 30 seconds</h2><ul><li>r</li></ul>'
            '<nav class="layers"></nav><p>article</p><!-- where-next --><details class="layer" id="evidence"><summary class="layer-h">L2</summary>'
            '<h3 id="technical-summary">Technical summary <span>m</span></h3><p>x</p></details>'
            '<details class="layer" id="materials"><summary class="layer-h">L3</summary></details></main>')

    def setUp(self):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import release_check
        self.f = release_check.structure_errors

    def test_standard_page_passes(self):
        self.assertEqual(self.f(self.GOOD), [])

    def test_open_layer_fails(self):
        self.assertTrue(self.f(self.GOOD.replace('id="evidence"', 'id="evidence" open')))

    def test_missing_marker_or_wrong_place_fails(self):
        self.assertTrue(self.f(self.GOOD.replace('<!-- where-next -->', '')))
        moved = self.GOOD.replace('<!-- where-next -->', '').replace('</main>', '<!-- where-next --></main>')
        self.assertTrue(self.f(moved))

    def test_outcome_line_or_layers_menu_before_finding_fails(self):
        self.assertTrue(self.f(self.GOOD.replace('<main>', '<main><p class="outcome">Research outcome</p>')))
        self.assertTrue(self.f(self.GOOD.replace('<main>', '<main><nav class="layers"></nav>')))

    def test_technical_summary_in_article_fails(self):
        moved = self.GOOD.replace('<h3 id="technical-summary">Technical summary <span>m</span></h3><p>x</p>', '')
        self.assertTrue(self.f(moved))
        self.assertTrue(self.f(moved.replace('<nav class="layers">', '<details class="tech" id="technical-summary"><summary>Technical summary</summary></details><nav class="layers">')))

    def test_repeated_summaries_fail(self):
        self.assertTrue(self.f(self.GOOD.replace('<h2>In 30 seconds</h2>', '<h3>In plain language</h3><p>p</p><h2>In 30 seconds</h2>')))
        self.assertTrue(self.f(self.GOOD.replace('<p class="lede">q</p>', '<p class="lede">q</p><p class="lede">answer</p>')))
        self.assertTrue(self.f(self.GOOD.replace('<p class="lede">q</p>', '<p class="lede"><b>The reader\'s question: q?</b></p>')))
        self.assertTrue(self.f(self.GOOD.replace('<p class="lede">q</p>', '<p class="lede">This study looks at q.</p>')))
        self.assertTrue(self.f(self.GOOD.replace('<main>', '<main><h1>Does it?</h1>').replace('<p class="lede">q</p>', '<p class="lede">Does it? We look.</p>')))
        self.assertEqual(self.f(self.GOOD.replace('<p class="lede">q</p>', '')), [])
        self.assertTrue(self.f(self.GOOD.replace('<h2>In 30 seconds</h2>', '<h2>Key results</h2>')))
        self.assertTrue(self.f(self.GOOD.replace('<nav class="layers"></nav>', '').replace('<h2>The finding', '<nav class="layers"></nav><h2>The finding')))


class SearchTitleTests(unittest.TestCase):
    def test_rules(self):
        import release_check as rc
        self.assertEqual(rc.search_title_errors({'title': 'Does anyone price in bitcoin?', 'search_title': 'Do people price in bitcoin or dollars? Payment evidence'}), [])
        self.assertTrue(rc.search_title_errors({'title': 'Does anyone price in bitcoin?'}))
        self.assertTrue(rc.search_title_errors({'title': 'x', 'search_title': 'y' * 61}))
        self.assertTrue(rc.search_title_errors({'title': 'Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed', 'search_title': 'ok'}))


class SearchDescriptionTests(unittest.TestCase):
    def test_rules(self):
        import release_check as rc
        self.assertTrue(rc.search_description_errors({}))
        ok = "In 2025–26, small bitcoin amounts were round in dollars more often than in 10,000-sat units. Rounding isn't proof of pricing."
        self.assertEqual(rc.search_description_errors({'search_description': ok}), [])
        self.assertTrue(rc.search_description_errors({'search_description': 'Too short.'}))
        method = 'Are small bitcoin amounts round in dollars? Every block since 2010, tested with predictions frozen before the data was opened.'
        self.assertTrue(rc.search_description_errors({'search_description': method}))



class RerunFiles(unittest.TestCase):
    def _pkg(self, d, date):
        os.makedirs(os.path.join(d, 'outputs', 'sub'))
        for f in ('b.svg', 'a.csv', os.path.join('sub', 'c.svg')):
            open(os.path.join(d, 'outputs', f), 'w').close()
        sj = {'slug': 'a-study', 'title': 'A "quoted" title: with a colon', 'version': '1.0', 'date': date, 'doi': '10.5281/zenodo.1',
              'charts': [{'file': 'b.svg', 'caption': 'What b shows.'}]}
        json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
        return sj

    def test_files_list_every_output_and_check_catches_drift(self):
        with tempfile.TemporaryDirectory() as d:
            sj = self._pkg(d, rerun_meta.RERUN_FILES_FROM)
            self.assertTrue(rerun_meta.applies(sj))
            self.assertEqual(len(rerun_meta.check(d)), 2)                      # both missing
            self.assertEqual(rerun_meta.main([d]), 0)
            self.assertEqual(rerun_meta.check(d), [])
            y = open(os.path.join(d, 'codecheck.yml')).read()
            self.assertTrue(y.startswith('---\nversion: https://codecheck.org.uk/spec/config/1.0/\nmanifest:\n'))
            self.assertLess(y.index('outputs/a.csv'), y.index('outputs/b.svg'))
            self.assertIn('outputs/sub/c.svg', y)
            self.assertIn('comment: "Chart: What b shows."', y)
            self.assertIn('title: "A \\"quoted\\" title: with a colon"', y)
            self.assertNotIn('zenodo', y)                                      # a DOI written later must not make the files stale
            r = open(os.path.join(d, 'README.md')).read()
            self.assertIn('writes 3 files', r)
            self.assertNotIn('zenodo.1', r)
            open(os.path.join(d, 'outputs', 'new.csv'), 'w').close()
            self.assertEqual(len(rerun_meta.check(d)), 2)                      # a new output makes both out of date

    def test_older_packages_are_left_as_signed(self):
        with tempfile.TemporaryDirectory() as d:
            sj = self._pkg(d, '2026-12-24')
            self.assertFalse(rerun_meta.applies(sj))
            self.assertEqual(rerun_meta.main(['--if-applies', d]), 0)
            self.assertFalse(os.path.exists(os.path.join(d, 'README.md')))
            sj['changelog'] = [{'date': '2027-01-02', 'version': '1.1'}]
            json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
            self.assertEqual(rerun_meta.main(['--if-applies', d]), 0)
            self.assertTrue(os.path.exists(os.path.join(d, 'codecheck.yml')))

if __name__ == '__main__':
    unittest.main()
