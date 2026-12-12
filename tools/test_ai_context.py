"""Tests for "Ask your AI about this study" (tools/ai_context.py)."""
import os, sys, unittest
from urllib.parse import unquote
sys.path.insert(0, os.path.dirname(__file__))
import ai_context as A

SITE = {'name': 'The Economic Node', 'base_url': 'https://theeconomicnode.com'}
FACTS = {'title': 'A "quoted" study', 'source': 'https://theeconomicnode.com/research/x/', 'version': '1.0', 'published': '2026-12-10',
         'finding': 'Found 3.9% & more.', 'limitations': ['Outputs, not payments.'],
         'findings': [{'id': 'F1', 'text': 'Share was 3.9%.', 'kind': 'observation', 'status': 'supported', 'evidence': 'confirmatory',
                       'test': 'T2', 'url': 'https://theeconomicnode.com/research/x/#finding-F1'},
                      {'id': 'I1', 'text': 'A reading.', 'kind': 'interpretation', 'status': 'unresolved', 'evidence': 'interpretive',
                       'url': 'https://theeconomicnode.com/research/x/#finding-I1'}],
         'method': {'evidenceKinds': {'confirmatory': 'tested', 'exploratory': 'found', 'interpretive': 'a reading'}},
         'citation': 'The Economic Node (2026). X.'}
PAGE = ('<h2>What we measured</h2><figure class="fig" id="chart-a"><p class="ctitle">Title A</p><p class="csub">Sub</p></figure>'
        '<details class="layer" id="evidence"><h3 id="findings">Findings and their status</h3><table><tr><th>Year</th><th>Share</th></tr></table></details>'
        '<details class="layer" id="materials"><h3 id="revisions">Revision log</h3></details>'
        '<h2 id="support-h">Support The Economic Node</h2><h3>Card — monthly</h3>')


class T(unittest.TestCase):
    def test_context_quotes_and_labels(self):
        c = A.context(SITE, FACTS, {'open_questions': [{'id': 'q1', 'text': 'Open?'}]}, PAGE, ['outputs/tests.md'])
        self.assertIn('F1 [confirmatory; observation; supported; test T2]: Share was 3.9%.', c)
        self.assertIn('I1 [interpretive; interpretation; unresolved]', c)
        self.assertIn('My own reading, not The Economic Node', c)
        self.assertIn('#q-q1', c)
        self.assertIn('Chart: "Title A. Sub"', c)
        self.assertIn('Layer 2', c); self.assertIn('#revisions', c)
        self.assertNotIn('Card —', c)  # the support box is not part of the study
        self.assertNotIn('github.com', c)

    def test_unsourced_numbers(self):
        self.assertEqual(A.unsourced_numbers('Share was 3.9% in 2025.', 'Share was 3.9% in 2025.'), set())
        self.assertEqual(A.unsourced_numbers('Share was 4.2%.', 'Share was 3.9%.'), {'4.2'})

    def test_menu_prompt_points_to_context(self):
        m = A.menu(SITE, FACTS)
        self.assertIn('class="ask-ai"', m)
        self.assertIn('https://chatgpt.com/?q=', m); self.assertIn('https://claude.ai/new?q=', m)
        self.assertIn('Copy prompt', m)
        self.assertIn('https://theeconomicnode.com/research/x/ai-context.md', A.prompt(SITE, FACTS))
        q = m.split('https://claude.ai/new?q=')[1].split('"')[0]
        self.assertIn('ai-context.md', unquote(q))
        self.assertLess(len(m.split('href="https://chatgpt.com/?q=')[1].split('"')[0]), 2000)


if __name__ == '__main__':
    unittest.main()
