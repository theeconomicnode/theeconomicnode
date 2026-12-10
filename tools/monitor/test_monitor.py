"""Offline tests for the monitoring tools. Run: python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import discovery, impact, site_health  # noqa: E402

B = 'https://theeconomicnode.com'
PAGE = ('<title>T</title><meta name="description" content="d"><link rel="canonical" href="{u}">'
        '<meta property="og:image" content="' + B + '/og.png"><script type="application/ld+json">{{}}</script>'
        '<a href="/about/">a</a><a href="{link}">x</a>')


class SiteHealthTests(unittest.TestCase):
    def setUp(self):
        # Offline: an empty register, so the real published studies are not fetched from the fake site.
        self.tmp = tempfile.TemporaryDirectory()
        with open(os.path.join(self.tmp.name, 'studies.json'), 'w') as f:
            json.dump({'studies': []}, f)
        self.root, site_health.ROOT = site_health.ROOT, self.tmp.name

    def tearDown(self):
        site_health.ROOT = self.root
        self.tmp.cleanup()

    def site(self, broken=False):
        pages = {B + '/': PAGE.format(u=B + '/', link='/missing/' if broken else '/about/'),
                 B + '/about/': PAGE.format(u=B + '/about/', link='/')}
        files = {B + '/robots.txt': 'Sitemap: x', B + '/og.png': 'png', B + '/feed.xml': '<feed/>', B + '/llms.txt': '# x',
                 B + '/sitemap.xml': ''.join(f'<loc>{u}</loc>' for u in pages), **pages}
        return lambda url, method='GET': (200, url, files[url]) if url in files else (404, url, '')

    def test_clean_site_passes(self):
        _, _, fails, _ = site_health.run(B, self.site())
        self.assertEqual(fails, [])

    def test_broken_link_fails(self):
        _, _, fails, _ = site_health.run(B, self.site(broken=True))
        self.assertTrue(any('/missing/' in f for f in fails))


class ImpactTests(unittest.TestCase):
    STUDY = [{'slug': 's', 'title': 'T', 'doi': '10.5281/zenodo.123', 'url': B + '/research/s/', 'data': ['s_daily.csv']}]

    def fake(self, stars=5):
        self.posted = []

        def get(url, token=None, method='GET', body=None):
            if method == 'POST':
                self.posted.append((url, body))
                return {'html_url': 'https://github.com/other/repo/issues/1'}
            if 'openalex.org/works/doi' in url:
                return {'id': 'https://openalex.org/W1'}
            if 'filter=cites' in url:
                return {'results': [{'display_name': 'A paper', 'publication_year': 2027, 'doi': 'https://doi.org/10.1/x'}]}
            if 'openalex.org/works?search' in url:
                return {'results': []}
            if 'zenodo.org' in url:
                return {'stats': {'unique_views': 10, 'unique_downloads': 3}}
            if 'search/code' in url and 'filename' in url:
                return {'items': [{'repository': {'full_name': 'other/repo'}}]}
            if 'search/code' in url:
                return {'items': []}
            if url.endswith('/repos/other/repo'):
                return {'stargazers_count': stars}
            if 'issues?labels=challenge' in url:
                return []
            raise AssertionError(url)
        return get

    def test_requests_off_by_default(self):
        with tempfile.TemporaryDirectory() as st:
            R = impact.run(self.STUDY, '2027-01-01', st, self.fake(), {'GITHUB_TOKEN': 't', 'BOT_GITHUB_TOKEN': 'b'})
            self.assertEqual(len(R['citations']), 1)
            self.assertEqual(R['uncredited'][0]['repo'], 'other/repo')
            self.assertEqual(self.posted, [])

    def test_one_request_then_escalation(self):
        env = {'GITHUB_TOKEN': 't', 'BOT_GITHUB_TOKEN': 'b', 'ATTRIBUTION_REQUESTS_ENABLED': 'true'}
        with tempfile.TemporaryDirectory() as st:
            impact.run(self.STUDY, '2027-01-01', st, self.fake(stars=500), env)
            self.assertEqual(len(self.posted), 1)
            impact.run(self.STUDY, '2027-01-01', st, self.fake(stars=500), env)
            self.assertEqual(self.posted, [])                       # never asked twice, not yet 60 days
            p = os.path.join(st, 'monitor', 'attribution.json')
            s = json.load(open(p))
            s['requests']['other/repo']['date'] = (dt.date.today() - dt.timedelta(days=61)).isoformat()
            json.dump(s, open(p, 'w'))
            R = impact.run(self.STUDY, '2027-01-01', st, self.fake(stars=500), env)
            self.assertEqual(len(R['escalations']), 1)
            self.assertIn('escalation', self.posted[0][1]['labels'])
            impact.run(self.STUDY, '2027-01-01', st, self.fake(stars=500), env)
            self.assertEqual(self.posted, [])                       # escalated once only

    def test_small_repo_not_escalated(self):
        env = {'GITHUB_TOKEN': 't', 'BOT_GITHUB_TOKEN': 'b', 'ATTRIBUTION_REQUESTS_ENABLED': 'true'}
        with tempfile.TemporaryDirectory() as st:
            impact.run(self.STUDY, '2027-01-01', st, self.fake(), env)
            p = os.path.join(st, 'monitor', 'attribution.json')
            s = json.load(open(p))
            s['requests']['other/repo']['date'] = '2020-01-01'
            json.dump(s, open(p, 'w'))
            R = impact.run(self.STUDY, '2027-01-01', st, self.fake(), env)
            self.assertEqual(R['escalations'], [])

    def test_report_without_studies(self):
        self.assertIn('No published studies yet', impact.report(impact.run([], '2027-01-01', tempfile.mkdtemp(), self.fake(), {}), [], '2027-01-01', '2027-01', False))


class DiscoveryTests(unittest.TestCase):
    def test_parsers(self):
        xml = ('<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/1</id><title>Bitcoin  fees</title>'
               '<published>2027-01-10T00:00:00Z</published></entry><entry><id>x</id><title>Old</title>'
               '<published>2020-01-01T00:00:00Z</published></entry></feed>')
        self.assertEqual(discovery.arxiv('2027-01-01', lambda u: xml), [('2027-01-10', 'Bitcoin fees', 'http://arxiv.org/abs/1', 'arXiv')])
        oa = json.dumps({'results': [{'publication_date': '2027-01-05', 'display_name': 'P', 'doi': 'd',
                                      'primary_location': {'source': {'display_name': 'J'}}}]})
        self.assertEqual(discovery.openalex('2027-01-01', lambda u: oa), [('2027-01-05', 'P', 'd', 'J')])


if __name__ == '__main__':
    unittest.main()
