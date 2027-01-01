"""Tests for the content bank (bank.py, PLAYBOOK.md section 7d)."""
import copy, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bank as B  # noqa: E402
sys.path.insert(0, os.path.join(B.HERE, '..', 'reader_sim'))

REAL = os.path.join(B.BANK, 'does-anyone-price-in-bitcoin.toml')


@unittest.skipUnless(os.path.isfile(REAL), 'study #1 bank not present')
class BankTests(unittest.TestCase):
    def setUp(self):
        self.b = B.load(REAL)
        self.page = B.page_text(self.b['slug'])

    def errs(self, b):
        return B.check(b, page=self.page, ann='')

    def test_study_one_bank_passes(self):
        self.assertEqual(self.errs(self.b), [])

    def test_figure_not_on_page_is_refused(self):
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x['id'] == 'size-paradox')
        p['text'] = 'About 12.9% were round. ' + p['text']   # its own false figure, so rewording the live bank cannot break this test
        self.assertTrue(any('not on the published page: 12.9%' in e for e in self.errs(b)))

    def test_card_figures_checked(self):
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x['id'] == 'definition')
        p['card']['series'][0]['values'] = [3.9, 2.0, 7.7]
        self.assertTrue(any('card has figures' in e for e in self.errs(b)))

    def test_counts_enforced(self):
        b = copy.deepcopy(self.b)
        for p in b['post']:
            if p.get('use') != 'announcement':
                p['status'] = 'initial'
        self.assertTrue(any('marked initial' in e for e in self.errs(b)))
        b['post'] = b['post'] + [dict(copy.deepcopy(b['post'][0]), id=f'extra-{i}') for i in range(8)]
        self.assertTrue(any('candidates' in e for e in self.errs(b)))

    def test_no_minimum(self):
        """Founder, Dec 30, 2026: an empty slot is better than a weak post."""
        b = copy.deepcopy(self.b)
        b['post'] = [dict(p, status='reserve') for p in b['post'] if p.get('use') != 'announcement'][:1]
        self.assertFalse([e for e in self.errs(b) if 'candidates' in e or 'marked initial' in e])

    def test_repetition_refused(self):
        b = copy.deepcopy(self.b)
        a, c = [x for x in b['post'] if x.get('text')][:2]
        c['text'] = a['text']
        self.assertTrue(any('overlap' in e for e in self.errs(b)))
        self.assertTrue(any('repeats the announcement' in e for e in B.check(self.b, page=self.page, ann=a['text'])))

    def test_link_required_and_x_without_link(self):
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x['id'] == 'definition')
        p['text'] = p['text'].rsplit('\n', 1)[0]
        p['x_text'] += ' https://theeconomicnode.com/'
        e = self.errs(b)
        self.assertTrue(any('must end with the study link' in x for x in e))
        self.assertTrue(any('x_text goes without the link' in x for x in e))

    def test_fill_includes_today_before_the_window(self):
        import datetime as dt
        utc = dt.timezone.utc
        self.assertEqual(B.first_fill_day(dt.datetime(2026, 12, 12, 9, 50, tzinfo=utc)), dt.date(2026, 12, 12))
        self.assertEqual(B.first_fill_day(dt.datetime(2026, 12, 12, 19, 0, tzinfo=utc)), dt.date(2026, 12, 13))   # 2 PM New York

    def test_post_times_follow_new_york_across_daylight_saving(self):
        import datetime as dt, postqueue as q
        self.assertEqual(q.ny_stamp(dt.date(2027, 3, 13), q.LAUNCH_TIME), '2027-03-13T14:45:00Z')   # EST
        self.assertEqual(q.ny_stamp(dt.date(2027, 3, 15), q.LAUNCH_TIME), '2027-03-15T13:45:00Z')   # EDT from Mar 14
        self.assertEqual(q.ny_stamp(dt.date(2027, 3, 15), q.DAILY_POST_TIME), '2027-03-15T20:00:00Z')

    def test_numbers_ignores_small_counting_digits(self):
        self.assertEqual(B.numbers('3 checks found 10.9% in 2025'), ['10.9%', '2025'])


    # Release-process audit, item 1 (founder, Dec 19, 2026): post text rules and the standards stamp on the bank itself.
    def upcoming_bank(self):
        import datetime as dt
        b = copy.deepcopy(self.b)
        b['standard'] = B.standard_hash()
        return b, dt.date(2020, 1, 1)   # "today" before the study's date: the launch is still ahead

    def test_rules_block_before_launch(self):
        b, before = self.upcoming_bank()
        p = next(x for x in b['post'] if x.get('text') and x.get('type') not in B.NOT_STANDALONE and x.get('use') not in B.CARRIED)
        mine = lambda: [e for e in B.check_rules(b, today=before)[0] if e.startswith(f'{b["slug"]}/{p["id"]}:')]
        self.assertFalse(any('pointing back' in e for e in mine()))
        p['text'] = 'But the share fell. ' + p['text']
        self.assertTrue(any('pointing back' in e for e in mine()))

    def test_rules_only_warn_after_launch(self):
        import datetime as dt
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x.get('text') and x.get('type') not in B.NOT_STANDALONE and x.get('use') not in B.CARRIED)
        p['text'] = 'But this proves it. ' + p['text']
        E, W = B.check_rules(b, today=dt.date(2099, 1, 1))
        self.assertEqual(E, [])
        self.assertTrue(any('not blocking' in w for w in W))

    def test_stamp_required_and_must_be_current(self):
        b, before = self.upcoming_bank()
        del b['standard']
        self.assertTrue(any('no standards stamp' in e for e in B.check_rules(b, today=before)[0]))
        b['standard'] = '000000000000'
        self.assertTrue(any('writing rules changed' in e for e in B.check_rules(b, today=before)[0]))

    def test_no_date_counts_as_ahead_and_force(self):
        import datetime as dt
        self.assertTrue(B.check_rules({**copy.deepcopy(self.b), 'standard': 'x'}, today=dt.date(2099, 1, 1), force_ahead=True)[0])
        b = copy.deepcopy(self.b)
        p = next(x for x in b['post'] if x.get('text') and x.get('type') not in B.NOT_STANDALONE and x.get('use') not in B.CARRIED)
        p['alt'] = 'A chart that proves it, and a guarantee'
        b['standard'] = B.standard_hash()
        self.assertTrue(any('"guarantee"' in e for e in B.check_rules(b, force_ahead=True)[0]))

    def test_stamp_writes_current_hash(self):
        import tempfile
        with tempfile.NamedTemporaryFile('w', suffix='.toml', delete=False) as f:
            f.write('slug = "x"\n\n[[post]]\nid = "a"\n')
        try:
            B.stamp(f.name)
            self.assertEqual(B.load(f.name)['standard'], B.standard_hash())
            B.stamp(f.name)   # restamping replaces, never adds a second line
            self.assertEqual(open(f.name).read().count('standard ='), 1)
        finally:
            os.unlink(f.name)

class ReaderFloorTests(unittest.TestCase):
    """Founder, Dec 30, 2026: a supporting post needs 3 of 6 newcomers; below that it is dropped, and the better read goes first."""
    def setUp(self):
        import short_items as si
        self.reads = {si.sha(si.post_text(t)): {'readers_ok': n} for t, n in (('Two said it back here.', 2), ('Three said it back here.', 3), ('Six said it back here.', 6))}
        old = B._READS
        B._READS = self.reads
        self.addCleanup(setattr, B, '_READS', old)

    def post(self, text, **kw):
        return {'id': 'a', 'type': 'main-finding', 'priority': 'high', 'chart': 'k.svg', 'text': text, **kw}

    def test_floor_and_order(self):
        self.assertFalse(B.sendable(self.post('Two said it back here.')))
        self.assertFalse(B.sendable(self.post('Six said it back here.', x_text='Two said it back here.')))
        self.assertTrue(B.sendable(self.post('Three said it back here.')))
        import short_items as si
        self.reads[si.sha('One of six misread this one.')] = {'readers_ok': 5, 'would_misread': 1}
        self.assertFalse(B.sendable(self.post('One of six misread this one.')))
        self.assertTrue(B.sendable(self.post('Nobody has read this one yet.')))
        self.assertLess(B.strength(self.post('Six said it back here.')), B.strength(self.post('Three said it back here.')))
        self.assertLess(B.strength(self.post('Three said it back here.', priority='essential')), B.strength(self.post('Six said it back here.')))

    def test_check_blocks_a_queued_bank_post_only(self):
        import check
        class P:
            platforms = ['bluesky']
            def __init__(self, id, slug='s'): self.id = id; self.data = {'source': f'https://theeconomicnode.com/research/{slug}/'}
            def parts(self, pl): return [{'text': 'Two said it back here.'}]
        slug = 'do-central-bank-days-move-bitcoin'
        self.assertEqual(check.bank_floor_block(P(f'2027-02-01-{slug}-thread', slug)), [])
        self.assertIn('drop it', check.bank_floor_block(P(f'2027-02-01-{slug}-bank-a', slug))[0])
        self.assertIn('opt-in', check.limits_short_block(P('2027-01-01-no-such-study-short-limits'))[0])
        self.assertEqual(check.limits_short_block(P('2027-01-01-no-such-study-short-finding')), [])
        self.assertIn('drop it', check.bank_floor_block(P('2027-01-01-s-bank-a'))[0])
        self.assertEqual(check.bank_floor_block(P('2027-01-01-s-discovery')), [])


class NoTextOnlyBankTests(unittest.TestCase):
    """Founder, December 28, 2026: no text-only posts. The bank queues only posts that name a chart or a card."""

    def test_has_graphic(self):
        self.assertTrue(B.has_graphic({'chart': 'x.svg'}))
        self.assertTrue(B.has_graphic({'card': {'kind': 'bar'}}))
        self.assertFalse(B.has_graphic({'text': 'words only'}))

class ToolLinkTests(unittest.TestCase):
    """A tool post (PLAYBOOK 12e) may link only an approved tool page that exists."""
    def test_approved_tool_page_passes(self):
        self.assertEqual(B.tool_link_error('https://theeconomicnode.com/tools/bitcoin-dust-and-quantum-signatures/'), '')

    def test_other_urls_fail(self):
        self.assertIn('must be', B.tool_link_error('https://theeconomicnode.com/research/x/'))
        self.assertIn('does not exist', B.tool_link_error('https://theeconomicnode.com/tools/no-such-tool/'))


if __name__ == '__main__':
    unittest.main()


class ChartWarningTests(unittest.TestCase):
    """A bank post attaches only a simple picture, never a page_only chart (warnings only; Dec 20, 2026)."""
    def bank(self, td, chart, svg, page_only=False):
        import json
        sd = os.path.join(td, 'studies', 's'); os.makedirs(os.path.join(sd, 'outputs'))
        json.dump({'slug': 's', 'charts': [{'file': chart, 'page_only': page_only}], 'key_chart': {'file': 'key.svg'}},
                  open(os.path.join(sd, 'study.json'), 'w'))
        open(os.path.join(sd, 'outputs', chart), 'w').write(svg)
        return {'slug': 's', 'post': [{'id': 'p', 'chart': chart}], 'announcement': {'part': [{'text': 't'}]}}, sd

    def run_w(self, chart, svg, page_only=False):
        import tempfile
        from unittest import mock
        with tempfile.TemporaryDirectory() as td:
            b, sd = self.bank(td, chart, svg, page_only)
            with mock.patch.object(B, 'study_dir', return_value=sd):
                return B.chart_warnings(b)

    BARS = '<svg viewBox="0 0 600 400"><text>Dollar amounts: 3 in 100</text>' + ''.join(
        f'<rect x="{i * 50}" y="10" width="30" height="{50 + i}" fill="#c2571a"/>' for i in range(3)) + '</svg>'

    def test_simple_bars_pass(self):
        self.assertEqual(self.run_w('a.svg', self.BARS), [])

    def test_scatter_warns(self):
        svg = '<svg viewBox="0 0 600 400">' + '<circle cx="1" cy="1" r="2"/>' * 60 + '</svg>'
        W = self.run_w('a.svg', svg)
        self.assertEqual(len(W), 1); self.assertIn('not a simple picture', W[0])

    def test_page_only_warns(self):
        W = self.run_w('a.svg', self.BARS, page_only=True)
        self.assertEqual(len(W), 1); self.assertIn('page_only', W[0])


class OpeningHookTests(unittest.TestCase):
    """hooks.opening_kind reads the FIRST sentence (audit of the creative learning loop, Jan 1 2027)."""
    def test_number_later_is_not_a_number_hook(self):
        import hooks
        t = 'With cash, small notes get spent and big ones get saved. Bitcoin did not work that way: 62% of small coins moved.'
        self.assertEqual(hooks.opening_kind(t), 'comparison')
        self.assertEqual(hooks.opening_kind('Small coins move more often. In 2025, 62% of them moved.'), 'finding')

    def test_forms(self):
        import hooks
        self.assertEqual(hooks.opening_kind('Did anyone price in bitcoin? We counted.'), 'question')
        self.assertEqual(hooks.opening_kind('You would expect big coins to move slowly. They did not.'), 'expectation')
        self.assertEqual(hooks.opening_kind('Fees took 12% of small payments in 2025.'), 'number')
        self.assertEqual(hooks.opening_kind(''), 'finding')


class FreshConfirmTests(unittest.TestCase):
    def test_pilot_uses_only_versioned_followup_posts_in_window(self):
        import datetime as dt, improve
        d0 = dt.datetime(2027, 1, 6, tzinfo=dt.timezone.utc)
        mk = lambda v, n, slot='follow-up', ver=1, day=0: {'sent': d0 + dt.timedelta(days=day), 'scheduled': d0, 'label_version': ver,
                                                            'labels': {'opening': v, 'slot': slot}, 'week1': {'likes': n}}
        rows = [mk('comparison', 5 + i % 3) for i in range(10)] + [mk('finding', i % 2) for i in range(10)]
        r = improve.pilot_report(rows, 'bluesky')
        self.assertEqual((r['n_a'], r['n_b']), (10, 10))
        self.assertTrue(r['meets_effect'])
        junk = [mk('comparison', 9, ver=None), mk('comparison', 9, slot='launch'), mk('comparison', 9, day=-10), mk('comparison', 9, day=40)]
        self.assertEqual(improve.pilot_report(rows + junk, 'bluesky')['n_a'], 10)
        self.assertIsNone(improve.pilot_report(junk, 'bluesky'))

    def test_length_buckets(self):
        import hooks
        self.assertTrue(hooks.length_kind('word ' * 20).startswith('short'))
        self.assertTrue(hooks.length_kind('word ' * 70).startswith('long'))
