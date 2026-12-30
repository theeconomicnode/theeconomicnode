"""The "Check a claim" box (tools/claim_box.py): off by default, counts behind a second switch, nothing typed sent."""
import glob, json, os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claim_box as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUGS = [os.path.basename(f)[:-5] for f in sorted(glob.glob(os.path.join(C.DATA, '*.json')))]
DOC = '<details class="layer" id="materials"><h2 class="vh">M</h2><h3 id="check-claim">Check this claim</h3><div class="glance"><dl><dt>a</dt><dd>b</dd></dl></div></details>'
ON = {'claim_box': {'enabled': True, 'counts': False, 'studies': SLUGS}}


class Box(unittest.TestCase):
    def test_site_json_counts_stay_off_until_the_privacy_line(self):
        s = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))['claim_box']
        self.assertIs(s['counts'], False)   # the box itself is on (founder, Dec 27); taps are counted only once the Privacy page says so
        self.assertEqual(sorted(s['studies']), SLUGS); self.assertEqual(len(SLUGS), 10)

    def test_off_changes_nothing(self):
        for S in ({}, {'claim_box': {'enabled': False, 'counts': True, 'studies': SLUGS}}):
            self.assertEqual(C.add(DOC, S, SLUGS[0]), DOC)
        self.assertEqual(C.add(DOC, {'claim_box': {'enabled': True, 'studies': ['other']}}, SLUGS[0]), DOC)

    def test_claim_files_valid(self):
        for s in SLUGS: self.assertEqual(C.validate(C.load(s)), [], s)

    def test_nothing_is_sent(self):
        out = C.add(DOC, ON, SLUGS[0])
        self.assertLess(out.index('id="check-claim"'), out.index('id="claim-box"'))
        self.assertEqual(C.add(out, ON, SLUGS[0]), out)
        self.assertNotIn('<form', out); self.assertNotIn('name=', out)
        js = C.JS
        for bad in ('fetch(', 'XMLHttpRequest', 'sendBeacon', 'location', 'localStorage', 'sessionStorage', 'document.cookie', 'innerHTML'):
            self.assertNotIn(bad, js)
        self.assertNotIn('inp.value', re.sub(r'var t=inp\.value[^;]*;', '', js))   # the typed text is read once, never passed on
        self.assertNotRegex(js, r"gc\([^)]*\b(t|inp)\b")                          # never into a count

    def test_counts_are_a_second_switch(self):
        self.assertIn('data-counts="0"', C.add(DOC, ON, SLUGS[0]))
        self.assertIn('data-counts="1"', C.add(DOC, {'claim_box': {**ON['claim_box'], 'counts': True}}, SLUGS[0]))

    def test_four_result_classes_and_refusals(self):
        d = C.load('does-anyone-price-in-bitcoin')['claims']
        self.assertEqual(C.match('are small amounts round in dollars these days', d)['id'], 1)
        self.assertEqual(C.match('has bitcoin got less round over the years', d)['id'], 2)
        self.assertEqual(C.match('the moon is made of cheese', d), None)
        self.assertEqual({c['cls'] for s in SLUGS for c in C.load(s)['claims']}, set(C.CLASSES))
        for t in ('will bitcoin go up', 'should I buy', 'what is the price next year', 'did Saylor cause it', 'is it worth $5'):
            self.assertTrue(C.refused(t), t)
        for t in ('are small amounts round in dollars', 'do miners delay blocks'): self.assertFalse(C.refused(t), t)

    def test_own_claims_reachable_and_whole_words(self):
        for sl in SLUGS:
            for c in C.load(sl)['claims']:
                self.assertFalse(C.refused(c['text']), c['text'])
                self.assertEqual(C.match(c['text'], C.load(sl)['claims'])['id'], c['id'], c['text'])
        m = C.load('no-sign-of-miners-gaming-bitcoins-difficulty-clock')['claims']
        self.assertIsNone(C.match('do miners know about the money', m))

    def test_null_study_carries_its_reading_note(self):
        self.assertIn('does not show that nobody tried', C.load('no-sign-of-miners-gaming-bitcoins-difficulty-clock')['null_note'])

    def test_box_sits_in_the_open_article_and_odd_typed_claims_get_the_plain_answer(self):
        doc = '<h2 id="s-what-we-can-t-tell">x</h2><p>t</p><h2 id="s-what-comes-next">n</h2>' + DOC
        out = C.add(doc, ON, SLUGS[0])
        self.assertLess(out.index('id="claim-box"'), out.index('id="s-what-comes-next"'))
        self.assertLess(out.index('id="s-what-we-can-t-tell"'), out.index('id="claim-box"'))
        d = C.load('small-bitcoin-coins-are-spent-more-often')['claims']
        self.assertIsNone(C.match('people are hodling bitcoin more than ever', d))      # half the word groups: not on our list
        self.assertEqual(C.match('small coins are spent more now', d)['id'], 1)
        m = C.load('no-sign-of-miners-gaming-bitcoins-difficulty-clock')['claims']
        self.assertTrue(all(c.get('plain') for c in m if c['cls'] == 'tested'))

class Faults(unittest.TestCase):
    """Dec 29, 2026 code review: three faults in the live box."""
    def test_no_thanks_line_while_counts_are_off(self):
        off = C.add(DOC, ON, SLUGS[0])
        self.assertNotIn('We count the tap', off); self.assertNotIn('Did this help', off)
        on = C.add(DOC, {'claim_box': {**ON['claim_box'], 'counts': True}}, SLUGS[0])
        self.assertIn('We count the tap', on); self.assertIn('Did this help', on)

    def test_a_dollar_sign_alone_is_not_a_price_question(self):
        d = C.load('which-currencies-do-bitcoin-amounts-round-to')['claims']
        self.assertFalse(C.refused('amounts are often round like $50'))
        self.assertFalse(C.refused('are amounts round in $ more than in euros'))
        self.assertIsNotNone(C.match('Bitcoin amounts land on round $ figures more often than on euro or yen', d))
        for t in ('will it hit $100k', 'bitcoin to $1m', 'is it $100000 soon', 'is it worth $5'):
            self.assertTrue(C.refused(t), t)

    def test_keys_with_a_dot_or_hyphen_can_match(self):
        claims = [{'id': 1, 'cls': 'tested', 'text': 't', 'keys': [['under 0.01'], ['low-fee', 'cheap']]}]
        self.assertEqual(C.match('coins under 0.01 with a low-fee', claims)['id'], 1)
        self.assertEqual(C.match('coins under 0.01 that are cheap', claims)['id'], 1)
        self.assertEqual(C.norm('$50'), 'dollar 50')
        for sl in SLUGS:
            for c in C.load(sl)['claims']:
                for g in c['keys']:
                    for w in g: self.assertTrue(C.norm(w), (sl, w))
        self.assertIn('function nm(', C.JS)   # the page script normalizes keys the same way as typed text



if __name__ == '__main__': unittest.main()
