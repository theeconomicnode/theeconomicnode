"""The regrouped layers build.py makes on a study page: open blocks, labelled folds, nothing lost."""
import os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build

def WORDS(h):
    h = re.sub(r'<script>.*?</script>|<summary>.*?</summary>|<nav class="layer-toc".*?</nav>|<p class="layer-back".*?</p>', ' ', h, flags=re.S)
    return sorted(re.sub(r'<[^>]+>|<!--.*?-->', ' ', h).split())


def page():
    ev = ('<details class="layer" id="evidence"><summary class="layer-h"><span class="lt">Methods</span></summary>'
          '<section aria-label="Methods and full results">\n<h2 class="vh">Methods and full results</h2>'
          '<!--en-only--><h3 id="at-a-glance">Study at a glance</h3><div class="glance"><dl><dt>Question</dt><dd>q</dd></dl></div><!--/en-only-->'
          '<h3 id="technical-summary">Technical summary</h3><p>tech words</p>'
          '<h3 id="outcome">What the research outcome means</h3><p>outcome words</p>'
          '<h3 id="findings">Findings and their status</h3><p>findings words</p>'
          '<h3 id="e-definitions">Definitions</h3><p>defs words</p>'
          '<h3 id="e-what-we-tested-before-looking">What we tested, before looking</h3><p>tests words</p>'
          '<h3 id="what-survives">What survives the alternatives</h3><p>survive words</p>'
          '<h3 id="chart-notes">Chart notes in full</h3><p>notes words</p>'
          '<h3 id="limits">All limits</h3><p>limits words</p>'
          '<h3 id="e-what-this-adds-to-earlier-work">What this adds to earlier work</h3><p>prior words</p>'
          '</section><!--en-only--><div class="lit-std"><p>lit table</p></div><!--/en-only-->'
          '</details>')
    mat = ('<details class="layer" id="materials"><summary class="layer-h"><span class="lt">Materials</span></summary>'
           '<section aria-label="Research materials">\n<h2 class="vh">Research materials</h2>'
           '<h3 id="who-answers">Who answers for this study</h3><div class="glance">who</div>'
           '<h3 id="data-and-code">Data and code</h3><p>data</p>'
           '<!--tr-keep--><h3 id="how-to-cite">How to cite</h3><div class="cite note"><pre>cite</pre></div><!--/tr-keep-->'
           '<h3 id="set-in-advance">What was set in advance</h3><p>advance</p>'
           '<h3 id="how-checked">How this was checked</h3><p>An AI review.</p><table><tr><td>row</td></tr></table>'
           '<h3 id="measures-used">Measures used</h3><p>m</p>'
           '<h3 id="revisions">Revision log</h3><p>log</p></section>'
           '<!--en-only--><h3 id="signed-files">Signed files</h3><p>sig</p><!--/en-only-->'
           '<h3 id="archives">Independent copies</h3><p>copies</p></details>')
    return '<div id="article"><p>Story</p></div>' + ev + mat


class Regroup(unittest.TestCase):
    def setUp(self):
        self.src = build.layer_contents(page())
        self.out = build.regroup_layers(self.src)
        self.ev = self.out[self.out.index('id="evidence"'):self.out.index('id="materials"')]
        self.mat = self.out[self.out.index('id="materials"'):]

    def test_nothing_is_lost_or_added(self):
        lead = re.sub(r'<!--en-only--><p class="layer-lead">.*?</p><!--/en-only-->', '', self.out)   # the plain lead is the one added text
        self.assertEqual(WORDS(self.src), WORDS(lead))

    def test_plain_lead_is_english_only_and_first(self):
        for part, lid in ((self.ev, 'evidence'), (self.mat, 'materials')):
            m = re.search(r'<!--en-only--><p class="layer-lead">(.*?)</p><!--/en-only-->', part)
            self.assertTrue(m and m.group(1).strip(), lid)
            self.assertLess(part.index('class="layer-lead"'), part.index('class="layer-toc'))

    def test_open_blocks_before_folds(self):
        self.assertLess(self.ev.index('id="at-a-glance"'), self.ev.index('id="outcome"'))
        self.assertLess(self.ev.index('id="limits"'), self.ev.index('id="f-defs"'))
        self.assertNotIn('<details class="fold" id="f-defs" open', self.ev)
        # the open blocks sit outside any fold
        before_folds = self.ev[:self.ev.index('id="f-defs"')]
        for i in ('at-a-glance', 'outcome', 'findings', 'limits'): self.assertIn(f'id="{i}"', before_folds)

    def test_groups(self):
        def fold(fid): return self.ev[self.ev.index(f'id="{fid}"'):].split('</details>')[0]
        self.assertIn('defs words', fold('f-defs')); self.assertIn('tests words', fold('f-tests'))
        self.assertIn('survive words', fold('f-robust')); self.assertIn('lit table', fold('f-prior'))
        self.assertIn('notes words', fold('f-ref'))
        self.assertIn('tech words', self.ev[self.ev.index('id="technical-summary-fold"'):])

    def test_materials(self):
        self.assertLess(self.mat.index('id="who-answers"'), self.mat.index('id="data-and-code"'))
        self.assertLess(self.mat.index('id="how-checked"'), self.mat.index('id="f-files"'))
        files = self.mat[self.mat.index('id="f-files"'):].split('</details>')[0]
        for i in ('measures-used', 'signed-files', 'archives'): self.assertIn(f'id="{i}"', files)
        self.assertIn('id="revisions"', self.mat[self.mat.index('id="f-revisions"'):])
        self.assertIn('An AI review.', self.mat[:self.mat.index('id="f-files"')])   # the honesty line stays open
        self.assertIn('id="checklist-fold"', self.mat)

    def test_fold_titles_are_kept_in_english_for_translations(self):
        for s in re.findall(r'<summary>(.*?)</summary>', self.out, re.S): self.assertTrue(s.startswith('<!--tr-keep:inline-->') and s.endswith('<!--/tr-keep-->'))

    def test_second_pass_changes_nothing(self):
        self.assertEqual(build.regroup_layers(self.out), self.out)

    def test_unsplittable_layer_is_left_alone(self):
        # a comment pair that spans two headings cannot be moved safely: the layer stays as it was
        bad = self.src.replace('<h3 id="outcome">', '<!--en-only--><h3 id="outcome">', 1).replace('<h3 id="e-definitions">', '<!--/en-only--><h3 id="e-definitions">', 1)
        out = build.regroup_layers(bad)
        self.assertNotIn('id="f-defs"', out[out.index('id="evidence"'):out.index('id="materials"')])


class Edges(unittest.TestCase):
    def test_earlier_versions_line_survives(self):
        src = build.layer_contents(page()).replace('<section aria-label="Research materials">',
              '<!--en-only--><p class="earlier-versions">Earlier versions: v1.0.</p><!--/en-only--><section aria-label="Research materials">')
        self.assertIn('Earlier versions: v1.0.', build.regroup_layers(src))

    def test_an_unnamed_results_section_is_not_filed_under_the_article_repeat(self):
        src = build.layer_contents(page().replace('<h3 id="chart-notes">', '<h3 id="main-results">Main results</h3><p>mr words</p><h3 id="chart-notes">'))
        out = build.regroup_layers(src)
        fold = lambda fid: out[out.index(f'id="{fid}"'):].split('</details>')[0]
        self.assertIn('mr words', fold('f-tests'))

    def test_built_study_pages_keep_every_word(self):
        d = os.path.join(build.DIST, 'research')
        if not os.path.isdir(d): self.skipTest('site not built')
        pages = [os.path.join(d, x, 'index.html') for x in os.listdir(d) if os.path.isfile(os.path.join(d, x, 'index.html'))]
        for f in pages:
            h = open(f, encoding='utf-8').read()
            if 'id="evidence"' not in h: continue
            self.assertEqual(WORDS(build.regroup_layers(h)), WORDS(h), f)


if __name__ == '__main__':
    unittest.main()
