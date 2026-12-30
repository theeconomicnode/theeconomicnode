"""Offline tests for the December 10, 2026 monitoring additions: Search Console recommendations, podcast feed health,
the indexing check and mention classes. Run: python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import impact, indexing, milestones, podcast_health, search  # noqa: E402

B = 'https://theeconomicnode.com'


class SearchTests(unittest.TestCase):
    def pages(self):
        return {B + '/research/fees/': {'title': 'Are Bitcoin fees regressive?', 'description': 'Fee burden by payment size', 'inlinks': set()},
                B + '/research/price/': {'title': 'Does anyone price in bitcoin?', 'description': 'Round amounts in dollars or bitcoin',
                                         'inlinks': {B + '/a/', B + '/b/', B + '/c/'}},
                B + '/methods/': {'title': 'How our methods work', 'description': 'Protocols', 'inlinks': {B + '/a/'}}}

    def test_recommendations(self):
        rows = [('are bitcoin fees regressive', B + '/research/fees/', 2, 40, 12.0),
                ('bitcoin fees regressive', B + '/methods/', 0, 30, 25.0),
                ('lightning channel liquidity', B + '/methods/', 0, 25, 40.0)]
        link_to, wrong, near, gaps = search.recommend(rows, self.pages())
        fees = next(x for x in link_to if x[0] == B + '/research/fees/')   # demand, no in-text links
        self.assertIn(B + '/methods/', fees[4])                           # ranks for the same search: can link to it
        self.assertNotIn(B + '/research/price/', [x[0] for x in link_to])  # no search demand
        self.assertEqual(wrong[0][2:], (B + '/methods/', B + '/research/fees/'))
        self.assertEqual(near[0][0], B + '/research/fees/')
        self.assertEqual(gaps[0][0], 'lightning channel liquidity')
        self.assertIn('Questions no page answers', search.section(rows, self.pages(), 'sc-domain:x'))

    def test_snippet_candidates(self):
        rows = [('bitcoin fee burden by size', B + '/research/fees/', 1, 200, 3.0),     # 0.5% where about 10% is usual
                ('are bitcoin fees regressive', B + '/research/fees/', 0, 100, 3.0),
                ('cheap bitcoin fees', B + '/research/fees/', 0, 50, 3.0),
                ('bitcoin pricing unit', B + '/research/price/', 30, 100, 3.0),          # 30%: fine
                ('tiny page', B + '/methods/', 0, 5, 3.0)]                                # too few impressions
        c = search.snippet_candidates(rows, self.pages())
        self.assertEqual([x[0] for x in c], [B + '/research/fees/'])
        self.assertIn('cheap', c[0][6])                                                   # a word searchers used and the page lacks
        self.assertNotIn('fees', c[0][6])                                                 # words the page already has are not
        text = search.section(rows, self.pages(), 'sc-domain:x')
        self.assertIn('Reread the title and description', text)
        self.assertIn('SEARCH-METADATA.md', text)
        self.assertIsNone(search.typical_ctr(40.0))                                       # no benchmark past page two

    def test_numbers_and_indexing(self):
        rows = [('bitcoin fees', B + '/research/fees/', 3, 100, 9.0), ('bitcoin fees', B + '/methods/', 1, 100, 11.0)]
        t = search.top_searches(rows)
        self.assertIn('| bitcoin fees | 4 | 200 | 2.0% | 10.0 |', t)
        ins = {B + '/a/': ('PASS', 'Submitted and indexed', '2027-01-02'),
               B + '/b/': ('NEUTRAL', 'Discovered - currently not indexed', '')}
        x = search.indexing_section([('https://theeconomicnode.com/sitemap.xml', '2027-01-03', 0, 0, False)], ins, 3)
        self.assertIn('Checked 2 of 3 sitemap pages: 1 indexed.', x)
        self.assertIn('- Discovered - currently not indexed: 1 page(s)', x)
        self.assertNotIn(B + '/a/', x)

    def test_run_with_token_and_indexing(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, 'sitemap.xml'), 'w').write(f'<urlset><url><loc>{B}/</loc></url></urlset>')
            open(os.path.join(d, 'index.html'), 'w').write('<title>Home</title><main></main>')
            out = search.run('2027-01-01', '2027-01-31', d, env={'GSC_ACCESS_TOKEN': 't'},
                             fetch=lambda *a: ('sc-domain:x', [('q', B + '/', 0, 5, 3.0)]),
                             index=lambda prop, urls: ([], {u: ('PASS', 'Submitted and indexed', '') for u in urls}))
            self.assertIn('Top searches', out)
            self.assertIn('every checked page is indexed', out)
        self.assertEqual(search.access({'GSC_ACCESS_TOKEN': ' abc '}), 'abc')
        self.assertFalse(search.check(env={})[0])

    def test_not_set_up(self):
        self.assertIn('Not set up', search.run('2027-01-01', '2027-01-31', '/nonexistent', env={}))

    def test_site_pages_counts_links_in_main_only(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'a')); os.makedirs(os.path.join(d, 'b'))
            open(os.path.join(d, 'a', 'index.html'), 'w').write('<title>A | X</title><nav><a href="/b/">b</a></nav><main><p>x</p></main>')
            open(os.path.join(d, 'b', 'index.html'), 'w').write('<title>B</title><main><a href="/a/">a</a></main>')
            p = search.site_pages(d)
            self.assertEqual(p[B + '/a/']['inlinks'], {B + '/b/'})
            self.assertEqual(p[B + '/b/']['inlinks'], set())


FEED = '''<?xml version="1.0"?><rss xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"><channel>
<title>The Economic Node</title><description>Read by an AI-generated voice.</description><language>en</language>
<itunes:image href="{b}/podcast/cover.jpg"/><itunes:category text="Science"/><itunes:explicit>false</itunes:explicit>
<itunes:owner><itunes:name>x</itunes:name><itunes:email>research@theeconomicnode.com</itunes:email></itunes:owner>
<item><title>Episode one</title><guid>g1</guid><pubDate>Wed, 09 Dec 2026 00:00:00 +0000</pubDate>
<enclosure url="https://github.com/x/a.mp3" length="100" type="audio/mpeg"/></item></channel></rss>'''.format(b=B)


class PodcastTests(unittest.TestCase):
    def get(self, spotify_titles=('Episode one',), audio_len='100'):
        nd = json.dumps({'props': {'pageProps': {'state': {'data': {'entity': {'trackList': [
            {'uri': 'spotify:episode:1', 'title': t} for t in spotify_titles]}}}}}})
        def get(url, method='GET', headers=None):
            if url.endswith('/podcast/feed.xml'):
                return 200, url, FEED, {}
            if url.endswith('cover.jpg'):
                return 200, url, '', {}
            if url.endswith('a.mp3'):
                return 200, url, '', {'Content-Length': audio_len}
            if 'itunes.apple.com/lookup' in url:
                return 200, url, json.dumps({'results': [{'wrapperType': 'podcastEpisode', 'trackName': t} for t in spotify_titles]}), {}
            if 'open.spotify.com/embed/show/' in url:
                return 200, url, f'<script id="__NEXT_DATA__" type="application/json">{nd}</script>', {}
            return 404, url, '', {}
        return get

    def test_healthy(self):
        p, c, _ = podcast_health.run(dt.date(2026, 12, 20), self.get(), episodes=[{'id': 'e', 'title': 'Episode one', 'date': '2026-12-09'}])
        self.assertEqual((p, c), ({}, {}))

    def test_missing_on_spotify_and_wrong_length(self):
        p, _, _ = podcast_health.run(dt.date(2026, 12, 20), self.get(spotify_titles=('Other',), audio_len='99'), episodes=[])
        self.assertTrue(any(k.startswith('Spotify-') for k in p))
        self.assertTrue(any(k.startswith('item-length') for k in p))

    def test_spotify_embed_shows_only_newest(self):
        # Dec 17, 2026: the embed page listed the two newest of four episodes; older ones count as listed
        two = FEED.replace('</channel>', '<item><title>Episode two</title><guid>g2</guid><pubDate>Fri, 11 Dec 2026 00:00:00 +0000</pubDate>'
                           '<enclosure url="https://github.com/x/a.mp3" length="100" type="audio/mpeg"/></item></channel>')
        base = self.get(spotify_titles=('Episode two',))
        def get(url, method='GET', headers=None):
            return (200, url, two, {}) if url.endswith('/podcast/feed.xml') else base(url, method, headers)
        p, _, _ = podcast_health.run(dt.date(2026, 12, 20), get, episodes=[])
        self.assertFalse(any(k.startswith('Spotify-') for k in p))
        # the newest one missing is still a problem
        base = self.get(spotify_titles=('Episode one',))
        p, _, _ = podcast_health.run(dt.date(2026, 12, 20), get, episodes=[])
        self.assertIn('Spotify-episode two', p)

    def test_merged_episode_missing_from_feed(self):
        p, _, _ = podcast_health.run(dt.date(2026, 12, 20), self.get(), episodes=[{'id': 'n', 'title': 'New one', 'date': '2026-12-15'}])
        self.assertIn('missing-n', p)

    def test_alert_once_then_weekly_and_cant_read_needs_three_runs(self):
        st = {}
        a, st = podcast_health.decide({'x': 'bad'}, {}, st, dt.date(2027, 1, 1)); self.assertEqual(a, ['bad'])
        a, st = podcast_health.decide({'x': 'bad'}, {}, st, dt.date(2027, 1, 2)); self.assertEqual(a, [])
        a, st = podcast_health.decide({'x': 'bad'}, {}, st, dt.date(2027, 1, 8)); self.assertEqual(a, ['bad'])
        st = {}
        for i in range(2):
            a, st = podcast_health.decide({}, {'Spotify': 'unreadable'}, st, dt.date(2027, 1, 1 + i)); self.assertEqual(a, [])
        a, st = podcast_health.decide({}, {'Spotify': 'unreadable'}, st, dt.date(2027, 1, 3)); self.assertEqual(len(a), 1)


class IndexingTests(unittest.TestCase):
    S = {'slug': 's', 'title': 'Does anyone price in bitcoin?', 'date': '2027-01-14', 'version': '1.0', 'doi': '10.5281/zenodo.5'}

    def get(self, openalex=200, creator='The Economic Node', related=True, files=True, s2=200, openaire=1):
        page = ''.join(f'<meta name="{t}" content="x">' for t in indexing.SCHOLAR_TAGS + ('citation_doi',))
        def get(url, method='GET'):
            if url == B + '/research/s/':
                return 200, page
            if 'openalex' in url:
                return (openalex, json.dumps({'display_name': self.S['title']})) if openalex == 200 else (openalex, '')
            if 'semanticscholar' in url:
                return s2, '{}'
            if 'openaire' in url:
                return 200, json.dumps({'header': {'numFound': openaire}})
            if 'base-search' in url:
                return 200, f'<a href="https://doi.org/{self.S["doi"]}">'
            if 'datacite' in url:
                return 200, json.dumps({'data': {'attributes': {'titles': [{'title': self.S['title'] + ' (v1.0)'}],
                    'creators': [{'name': creator}], 'publicationYear': 2027,
                    'relatedIdentifiers': [{'relatedIdentifier': B + '/research/s/'}] if related else []}}})
            if 'zenodo.org/api' in url:
                return 200, json.dumps({'files': [1] if files else [], 'metadata': {'license': {'id': 'cc-by-4.0'}, 'version': '1.0',
                    'related_identifiers': [{'identifier': 'https://github.com/theeconomicnode/theeconomicnode/tree/abc', 'relation': 'isSupplementTo'}]}})
            if url.startswith('https://github.com/'):
                return 200, ''
            raise AssertionError(url)
        return get

    def test_clean(self):
        P, _ = indexing.check_study(self.S, dt.date(2027, 3, 1), self.get())
        self.assertEqual(P, [])

    def test_problems_reported(self):
        P, _ = indexing.check_study(self.S, dt.date(2027, 3, 30), self.get(openalex=404, creator='Someone', related=False, files=False))
        text = ' '.join(P)
        for want in ('OpenAlex', 'creator', 'related identifier', 'no files'):
            self.assertIn(want, text)

    def test_openalex_grace(self):
        P, N = indexing.check_study(self.S, dt.date(2027, 1, 20), self.get(openalex=404))
        self.assertEqual(P, []); self.assertTrue(any('OpenAlex' in n for n in N))

    def test_semantic_scholar_missing_after_grace(self):
        P, _ = indexing.check_study(self.S, dt.date(2027, 3, 30), self.get(s2=404))
        self.assertTrue(any('Semantic Scholar' in p for p in P))

    def test_openaire_missing_after_grace(self):
        P, _ = indexing.check_study(self.S, dt.date(2027, 3, 30), self.get(openaire=0))
        self.assertTrue(any('OpenAIRE' in p for p in P))

    def test_missing_doi_after_seven_days(self):
        no_doi = {k: v for k, v in self.S.items() if k != 'doi'}
        P, N = indexing.check_study(no_doi, dt.date(2027, 1, 18), self.get())
        self.assertEqual(P, []); self.assertTrue(any('no DOI yet' in n for n in N))
        P, _ = indexing.check_study(no_doi, dt.date(2027, 1, 22), self.get())
        self.assertTrue(any('no DOI 8 days' in p for p in P))


class ClassifyTests(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(impact.classify('direct citation', ''), ('direct citation', False))
        self.assertEqual(impact.classify('uncited mention', 'Our results are consistent with prior on-chain work.')[0], 'independent corroboration')
        self.assertEqual(impact.classify('direct citation', 'Contrary to earlier claims, we find...')[0], 'contradiction or competing explanation')
        self.assertEqual(impact.classify('direct citation', 'This proves bitcoin is a unit of account.', {'finding_type': 'null'}),
                         ('possible misrepresentation', True))
        self.assertEqual(impact.abstract({'abstract_inverted_index': {'world': [1], 'Hello': [0]}}), 'Hello world')


class MilestoneTests(unittest.TestCase):
    def test_opens_once_at_eight(self):
        calls = []
        def call(method, path, token, body=None):
            calls.append((method, path, body))
            return [] if method == 'GET' else {'html_url': 'https://github.com/x/issues/1'}
        env = {'GITHUB_TOKEN': 't', 'GITHUB_REPOSITORY': 'o/r'}
        self.assertIn('not yet', milestones.run(7, env, call)[0][1])
        self.assertEqual(calls, [])
        self.assertIn('opened', milestones.run(8, env, call)[0][1])
        posted = [c[2]['labels'] for c in calls if c[0] == 'POST']
        self.assertEqual(posted, [['reading-paths'], ['podcast-outreach'], ['research-challenge'], ['mcp-server'], ['timely-commentary'], ['list-submissions'], ['glossary'], ['measures-glossary'], ['people-list'], ['footprint-report']])  # research-map waits for 20
        self.assertIn('already', milestones.run(9, env, lambda m, p, t, b=None: [{'number': 1}])[0][1])

    def test_research_map_at_twenty(self):
        env = {'GITHUB_TOKEN': 't', 'GITHUB_REPOSITORY': 'o/r'}
        posts = []
        def call(method, path, token, body=None):
            if method == 'POST':
                posts.append(body['labels'][0]); return {'html_url': 'u'}
            return []
        milestones.run(19, env, call); self.assertNotIn('research-map', posts)
        milestones.run(20, env, call); self.assertIn('research-map', posts)
        m = next(x for x in milestones.MILESTONES if x['label'] == 'research-map')
        self.assertIn('Hacker News', m['body']); self.assertNotIn('LAUNCH_APPROVED', m['body'])  # the map launch left this checkpoint on December 28, 2026

    def test_annual_synthesis_has_evidence_sections(self):
        b = next(x for x in milestones.MILESTONES if x['label'] == 'annual-synthesis')['body']
        for h in ('What we changed our mind about', 'What was replicated or challenged', 'Where studies contradict',
                  'How the state of evidence changed'):
            self.assertIn(h, b)
        self.assertIn('not a list of articles', b)

    def test_moat_indicators(self):
        with tempfile.TemporaryDirectory() as root:
            d = os.path.join(root, 'studies', 's'); os.makedirs(os.path.join(d, 'protocol')); os.makedirs(os.path.join(d, 'data'))
            open(os.path.join(d, 'protocol', 'p.md.ots'), 'w').write('x')
            json.dump({'version': '1.0', 'protocol': {'file': 'protocol/p.md'}, 'provenance': {'data_sha256': 'h'},
                       'related': [{'study': '2', 'relation': 'retests'}, {'study': '3', 'relation': 'provides_context'}],
                       'changelog': [{'date': '2027-01-01', 'type': 'correction', 'text': 'x'}]}, open(os.path.join(d, 'study.json'), 'w'))
            open(os.path.join(d, 'data', 't.csv'), 'w').write('day,n\n2015-01-01,1\n2026-01-01,2\n')
            reg = {'studies': [{'slug': 's', 'title': 'S', 'published': True}], 'corrections': [{'x': 1}]}
            L = '\n'.join(impact.moat(root, reg, {'citations': [1, 2], 'classified': [], 'credited': ['r']}))
            for want in ('timestamped protocol (OpenTimestamps proof): 1 of 1', 'versioned evidence (version plus data hash): 1 of 1',
                         '11 years (S)', 'cross-study relations: 2', 'qualifications between studies: 1', 'this window: 2',
                         'classified reuse): 1', 'Corrections documented: 2', 'Indicators, not targets', '## Guiding questions',
                         'taken up by a later published study: 0'):
                self.assertIn(want, L)

    def test_annual_synthesis_waits_for_its_date(self):
        env = {'GITHUB_TOKEN': 't', 'GITHUB_REPOSITORY': 'o/r'}
        posts = []
        def call(method, path, token, body=None):
            if method == 'POST':
                posts.append(body['labels'][0])
                return {'html_url': 'u'}
            return []
        out = dict(milestones.run(3, env, call, now=dt.datetime(2027, 11, 30, tzinfo=dt.timezone.utc)))
        self.assertIn('due from 2027-12-01', out['annual-synthesis'])
        self.assertEqual(posts, [])
        milestones.run(3, env, call, now=dt.datetime(2027, 12, 1, tzinfo=dt.timezone.utc))
        self.assertEqual(posts, ['annual-synthesis'])

    def test_reading_paths_never_claims_what_is_known(self):
        body = milestones.MILESTONES[0]['body']
        self.assertIn('not a statement of what is known', body)
        self.assertNotIn('knowledge map', body.lower())

    def test_podcast_campaign_repeats_twice_a_year(self):
        now = dt.datetime(2027, 6, 1, tzinfo=dt.timezone.utc)
        env = {'GITHUB_TOKEN': 't', 'GITHUB_REPOSITORY': 'o/r'}
        def call_with(created):
            def call(method, path, token, body=None):
                if method == 'GET':
                    return [{'number': 1, 'created_at': created}]
                return {'html_url': 'https://github.com/x/issues/2'}
            return call
        out = dict(milestones.run(10, env, call_with('2027-01-15T08:00:00Z'), now=now))
        self.assertIn('next in', out['podcast-outreach'])
        self.assertIn('already', out['reading-paths'])
        out = dict(milestones.run(10, env, call_with('2026-11-30T08:00:00Z'), now=now))
        self.assertIn('opened', out['podcast-outreach'])
        self.assertIn('already', out['reading-paths'])      # reading paths never repeat


class AiAnswersTests(unittest.TestCase):
    FACTS = {'title': 'Does anyone price in bitcoin?', 'finding': 'Small amounts are now more often round in dollars.'}
    Q = [{'id': 'g1', 'text': 'q1', 'study': None}, {'id': 's1', 'text': 'q2', 'study': 'does-anyone-price-in-bitcoin'}]

    def test_scores_citations_accuracy_and_modes(self):
        import ai_answers as A
        def ask_cited(q, env):
            return ('See The Economic Node.', ['https://www.theeconomicnode.com/research/does-anyone-price-in-bitcoin/', 'https://example.org/x'])
        def ask_not(q, env):
            return ('Nothing here.', ['https://example.org/y'])
        def ask_fail(q, env):
            raise TimeoutError()
        graded = []
        def grader(q, text, urls, facts, env):
            graded.append(facts.get('title', 'general'))
            return {'accurate': 'yes', 'evidence_kept_apart': 'yes', 'definitions': 'n.a.', 'other_research': 'yes', 'invented': []}
        engines = [('A', 'KA', 'search', ask_cited), ('B', 'KB', 'search', ask_not), ('C', 'KC', 'search', ask_fail),
                   ('D', 'KD', 'search', ask_cited), ('A', 'KA', 'memory', ask_not)]
        L, t = A.run({'KA': 'x', 'KB': 'x', 'KC': 'x', 'OPENAI_API_KEY': 'k'}, questions=self.Q, engines=engines, n_published=1,
                     grader=grader, facts_for=lambda slug: self.FACTS)
        self.assertEqual((t['A (search)']['cited'], t['A (search)']['right'], t['A (search)']['accurate'], t['A (search)']['study_qs']), (2, 1, 1, 1))
        self.assertEqual(t['B (search)']['cited'], 0)
        self.assertEqual(t['A (memory)']['mentioned'], 0)
        self.assertEqual(sorted(graded), ['Does anyone price in bitcoin?', 'general'])   # graded only when cited or named
        text = '\n'.join(L)
        self.assertIn('error: TimeoutError', text)
        self.assertIn('Not configured (KD is not set)', text)
        self.assertIn('example.org (2)', text)
        self.assertLess(text.index('AI search and research assistants'), text.index('Models answering from memory'))
        L, t = A.run({'KA': 'x'}, questions=['q'], engines=engines, n_published=0)
        self.assertEqual(t, {})
        self.assertIn('nothing to cite', '\n'.join(L))

    def test_wrong_or_invented_is_not_accurate_and_is_flagged(self):
        import ai_answers as A
        def ask(q, env):
            return ('The Economic Node proved people price in dollars.', ['https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/'])
        def grader(q, text, urls, facts, env):
            return {'accurate': 'no', 'evidence_kept_apart': 'no', 'definitions': 'n.a.', 'other_research': 'no',
                    'invented': ['proved people price in dollars'], 'note': 'Study says it does not show pricing.'}
        L, t = A.run({'K': 'x', 'OPENAI_API_KEY': 'k'}, questions=self.Q[1:], engines=[('E', 'K', 'search', ask)], n_published=1,
                     grader=grader, facts_for=lambda slug: self.FACTS)
        self.assertEqual((t['E (search)']['right'], t['E (search)']['accurate'], t['E (search)']['invented']), (1, 0, 1))
        text = '\n'.join(L)
        self.assertIn('"proved people price in dollars"', text)
        self.assertIn('Study says it does not show pricing.', text)

    def test_right_study_needs_link_or_named_title(self):
        import ai_answers as A
        self.assertTrue(A.right_study('', ['https://theeconomicnode.com/data/s/v1/x.csv'], {}, 's'))
        self.assertFalse(A.right_study('', ['https://theeconomicnode.com/research/other/'], {}, 's'))
        self.assertTrue(A.right_study('The Economic Node asked: does anyone price in bitcoin', [], self.FACTS, 's'))
        self.assertFalse(A.right_study('Does anyone price in bitcoin? Few do.', [], self.FACTS, 's'))   # title alone, no name

    def test_question_set_and_urls(self):
        import ai_answers as A
        res = {'output': [{'type': 'message', 'content': [{'annotations': [{'url': 'https://theeconomicnode.com/a'}]}]},
                          {'type': 'search_results', 'results': [{'url': 'https://b.org/'}]}]}
        self.assertEqual(sorted(A.domain(u) for u in A.urls_in(res)), ['b.org', 'theeconomicnode.com'])
        qs = json.load(open(A.QUESTION_FILE, encoding='utf-8'))['questions']
        self.assertEqual(len({q['id'] for q in qs}), len(qs))
        self.assertTrue(all('economic node' not in q['text'].lower() and 'theeconomicnode' not in q['text'].lower() for q in qs))
        reg = json.load(open(os.path.join(A.ROOT, 'studies.json'), encoding='utf-8'))
        slugs = {s['slug'] for s in reg['studies']}
        self.assertTrue(all(q['study'] is None or q['study'] in slugs for q in qs))


if __name__ == '__main__':
    unittest.main()
