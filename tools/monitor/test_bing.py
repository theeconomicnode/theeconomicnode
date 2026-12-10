"""Tests for bing.py and the citation trend in impact.py (no network)."""
import datetime as dt, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bing, impact  # noqa: E402

S = 'https://theeconomicnode.com/'


def fake(links=None, details=None, queries=None):
    def get(method, key, **p):
        if method == 'GetLinkCounts':
            return {'Links': [{'Url': u, 'Count': len(v)} for u, v in (links or {}).items()], 'TotalPages': 1}
        if method == 'GetUrlLinks':
            return {'Details': [{'Url': t, 'AnchorText': a} for t, a in (links or {}).get(p['link'], [])], 'TotalPages': 1}
        if method == 'GetQueryStats':
            return queries or []
        raise AssertionError(method)
    return get


class BingTests(unittest.TestCase):
    def test_no_key_is_not_a_failure(self):
        self.assertIn('Not set up', bing.run('/tmp', '/tmp', env={}))

    def test_links_new_broken_and_spam(self):
        L = {S + 'research/a/': [('https://blog.example/post', 'a study on round prices')],
             S + 'research/old-name/': [('https://news.example/x', 'study')],
             S + 'about/': [(f'https://farm.example/{i}', 'x') for i in range(25)] + [('https://spam.example/', 'best casino')]}
        with tempfile.TemporaryDirectory() as state, tempfile.TemporaryDirectory() as dist:
            open(os.path.join(dist, 'sitemap.xml'), 'w').write(
                f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{S}research/a/</loc></url>'
                f'<url><loc>{S}about/</loc></url></urlset>')
            text = '\n'.join(bing.links_section('k', state, dist, fake(L)))
            self.assertIn('2 links from other sites', text)
            self.assertIn('26 more look like spam', text)
            self.assertIn('First report', text)
            self.assertIn(S + 'research/old-name/: https://news.example/x', text)  # broken reference
            L[S + 'research/a/'].append(('https://uni.example/guide', 'reading list'))
            text = '\n'.join(bing.links_section('k', state, dist, fake(L)))
            self.assertIn('https://uni.example/guide links to', text)

    def test_many_views_few_clicks(self):
        ms = int(dt.datetime(2027, 3, 1, tzinfo=dt.timezone.utc).timestamp() * 1000)
        old = int(dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc).timestamp() * 1000)
        Q = [{'Query': 'bitcoin unit of account', 'Impressions': 120, 'Clicks': 1, 'AvgImpressionPosition': 6, 'Date': f'/Date({ms})/'},
             {'Query': 'clicked fine', 'Impressions': 120, 'Clicks': 20, 'AvgImpressionPosition': 3, 'Date': f'/Date({ms})/'},
             {'Query': 'too deep', 'Impressions': 500, 'Clicks': 0, 'AvgImpressionPosition': 45, 'Date': f'/Date({ms})/'},
             {'Query': 'too old', 'Impressions': 500, 'Clicks': 0, 'AvgImpressionPosition': 2, 'Date': f'/Date({old})/'}]
        text = '\n'.join(bing.queries_section('k', fake(queries=Q), today=dt.date(2027, 3, 10)))
        self.assertIn('"bitcoin unit of account": 120 impressions, 1 clicks', text)
        for q in ('clicked fine', 'too deep', 'too old'):
            self.assertNotIn(q, text)


class CitationTrendTests(unittest.TestCase):
    def test_change_since_last_month(self):
        studies = [{'slug': 'a', 'doi': '10.5281/zenodo.1'}, {'slug': 'b', 'doi': None}]
        counts = {'openalex': 3, 's2': 2}
        def get(url, *a, **k):
            return {'cited_by_count': counts['openalex']} if 'openalex' in url else {'citationCount': counts['s2']}
        with tempfile.TemporaryDirectory() as state:
            impact.citation_trend(studies, state, '2027-01', get)
            counts.update(openalex=5, s2=2)
            text = '\n'.join(impact.citation_trend(studies, state, '2027-02', get))
            self.assertIn('| a | 5 (+2) | 2 (+0) |', text)
            self.assertIn('No DOI yet', text)
            self.assertIn('2027-01', json.load(open(os.path.join(state, 'monitor', 'citations.json'))))


if __name__ == '__main__':
    unittest.main()
