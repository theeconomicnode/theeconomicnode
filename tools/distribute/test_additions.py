"""Offline tests for the December 10, 2026 additions: weekly digest, weekly slots and launch precedence, editorial
formats, Shorts scripts and the outside post review gate. Run: python3 -m unittest discover -s tools/distribute -p 'test_*.py'"""
import datetime as dt, hashlib, json, os, re, sys, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'media'))
import postqueue as q  # noqa: E402
import digest  # noqa: E402

UTC = dt.timezone.utc


def study_root(root, slug='s', date='2027-01-14', extra=None, page=None):
    sd = os.path.join(root, 'studies', slug)
    os.makedirs(os.path.join(sd, 'outputs'), exist_ok=True)
    reg_p = os.path.join(root, 'studies.json')
    reg = json.load(open(reg_p)) if os.path.isfile(reg_p) else {'studies': [], 'corrections': []}
    reg['studies'].append({'id': slug, 'slug': slug, 'title': f'Study {slug}', 'published': True, 'date': date, 'version': '1.0',
                           'summary': 'Synthetic.', 'kind': 'study'})
    json.dump(reg, open(reg_p, 'w'))
    sj = {'slug': slug, 'version': '1.0', 'date': date, 'question': 'Does X rise?', 'short_answer': 'No confirmed rise in this synthetic test.',
          'finding_type': 'null', 'unit': 'outputs per day', 'population': 'all outputs', 'period': '2016 to 2025',
          'limitations': ['Synthetic data; says nothing about Bitcoin.'], **(extra or {})}
    json.dump(sj, open(os.path.join(sd, 'study.json'), 'w'))
    if page:
        open(os.path.join(sd, 'index.html'), 'w').write(f'<main><h1>Study {slug}</h1>{page}</main>')
    return sd


class DigestTests(unittest.TestCase):
    def test_one_email_for_the_week_then_never_again(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as st:
            study_root(root, 'a', '2027-01-11'); study_root(root, 'b', '2027-01-13'); study_root(root, 'old', '2026-11-01')
            sent = []
            env = {'DISTRIBUTION_ENABLED': 'true', 'EMAIL_ENABLED': 'true', 'BUTTONDOWN_API_KEY': 'k'}
            with mock.patch.object(q, 'ROOT', root), mock.patch.dict(os.environ, env, clear=True):
                rc = digest.main(['--state', st], approval=lambda p: (True, 'ok'),
                                 send=lambda s, b, c: sent.append((s, b)) or {'url': 'u', 'id': 'i'}, today=dt.date(2027, 1, 18))
                self.assertEqual(rc, 0)
                self.assertEqual(len(sent), 1)
                self.assertEqual(sent[0][0], 'Study b')     # newest leads; no count-only subject
                self.assertIn('2 new studies this week', sent[0][1]); self.assertNotIn('publication', sent[0][0] + sent[0][1])
                self.assertIn('Study a', sent[0][1]); self.assertIn('Study b', sent[0][1]); self.assertNotIn('Study old', sent[0][1])
                self.assertIn("What it doesn't show", sent[0][1])
                self.assertIn('**What we found.**', sent[0][1])
                self.assertNotIn('Result', sent[0][1]); self.assertNotIn('Does X rise?', sent[0][1])
                self.assertIn('By The Economic Node', sent[0][1])
                digest.main(['--state', st], approval=lambda p: (True, 'ok'),
                            send=lambda s, b, c: sent.append((s, b)) or {}, today=dt.date(2027, 1, 25))
                self.assertEqual(len(sent), 1)          # nothing new: no email

    def test_unapproved_item_left_out_and_disabled_is_dry(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as st:
            study_root(root, 'a', '2027-01-11')
            with mock.patch.object(q, 'ROOT', root), mock.patch.dict(os.environ, {}, clear=True):
                self.assertEqual(digest.main(['--state', st], send=lambda *a: self.fail('must not send'), today=dt.date(2027, 1, 18)), 0)
            env = {'DISTRIBUTION_ENABLED': 'true', 'EMAIL_ENABLED': 'true', 'BUTTONDOWN_API_KEY': 'k'}
            with mock.patch.object(q, 'ROOT', root), mock.patch.dict(os.environ, env, clear=True):
                rc = digest.main(['--state', st], approval=lambda p: (False, 'pushed to main'),
                                 send=lambda *a: self.fail('must not send'), today=dt.date(2027, 1, 18))
                self.assertEqual(rc, 1)

    def test_wording_rules(self):
        self.assertTrue(digest.check_text('This is the first ever study of it'))
        self.assertEqual(digest.check_text('A plain sentence.'), [])


def slot_post(root, pid, day, slot, platforms='["bluesky", "nostr"]'):
    d = os.path.join(root, pid); os.makedirs(d)
    open(os.path.join(d, 'post.toml'), 'w').write(
        f'id = "{pid}"\nkind = "announcement"\nscheduled = {day}T14:50:00Z\nplatforms = {platforms}\n\n[labels]\nslot = "{slot}"\n\n[[parts]]\ntext = "t"\n')


class SlotTests(unittest.TestCase):
    def test_release_days_and_one_a_day(self):
        with tempfile.TemporaryDirectory() as root:
            for i, d in enumerate(['2027-01-11', '2027-01-12', '2027-01-13', '2027-01-14', '2027-01-15']):
                slot_post(root, f'p{i}', d, 'launch')
            for k in range(3):
                slot_post(root, f'dup{k}', '2027-01-11', 'follow-up')           # four on one day: over the three-a-day cap
            slot_post(root, 'sun', '2027-01-17', 'follow-up')                   # smaller posts use the days between
            slot_post(root, 'yt', '2027-01-18', 'follow-up', '["youtube"]')    # YouTube only: outside the slots
            E = q.check_slots(q.load_all(root)[0], releases=[])
            self.assertTrue(any('p4: launch on 2027-01-15 (Friday)' in e for e in E), E)
            self.assertTrue(any('4 slot posts on one day' in e for e in E))
            self.assertFalse(any('sun' in e for e in E))
            self.assertTrue(any('p2: launch on 2027-01-13 (Wednesday)' in e for e in E))

    def test_follow_up_never_on_a_reserved_release_day(self):
        with tempfile.TemporaryDirectory() as root:
            slot_post(root, 'f', '2027-01-12', 'follow-up')
            rel = [{'slug': 'x', 'date': dt.date(2027, 1, 12), 'status': 'scheduled'}]
            self.assertTrue(any('reserved for a release' in e for e in q.check_slots(q.load_all(root)[0], releases=rel)))
            posts = q.load_all(root)[0]
            self.assertEqual(q.free_day(posts, dt.date(2027, 1, 12), releases=rel), dt.date(2027, 1, 12))   # midday and 4 PM stay free
            self.assertEqual(q.slot_time(posts, dt.date(2027, 1, 12), releases=rel), dt.time(12, 30))
            self.assertEqual(q.slot_time(posts, dt.date(2027, 1, 12), [dt.date(2027, 1, 12)], releases=rel), dt.time(16, 0))
            self.assertEqual(q.slot_time(posts, dt.date(2027, 1, 20), releases=[]), dt.time(9, 45))
            self.assertEqual(q.slot_time(posts, dt.date(2027, 1, 20), [dt.date(2027, 1, 20)] * 2, releases=[]), dt.time(16, 0))

    def test_next_release_day(self):
        with tempfile.TemporaryDirectory() as root:
            slot_post(root, 'l', '2027-01-11', 'launch')
            slot_post(root, 'f', '2027-01-12', 'follow-up')                    # a follow-up does not block a release
            rel = [{'slug': 'x', 'date': dt.date(2027, 1, 13), 'status': 'scheduled'}]
            posts = q.load_all(root)[0]
            self.assertEqual(q.next_release_day(posts, dt.date(2027, 1, 11), rel), dt.date(2027, 1, 14))   # Tue is no longer a release day from Jan 4 2027 (three a week: Mon, Thu, Sat)
            self.assertEqual(q.next_release_day(posts, dt.date(2027, 1, 12), [{'slug': 'x', 'date': dt.date(2027, 1, 12)}]), dt.date(2027, 1, 14))   # Wed is not a release day
            self.assertEqual(q.next_release_day(posts, dt.date(2027, 1, 15), rel), dt.date(2027, 1, 16))   # Fri -> Sat

    def test_check_releases(self):
        rel = [{'slug': 'a', 'date': dt.date(2027, 1, 15)}, {'slug': 'b', 'date': dt.date(2027, 1, 12)},
               {'slug': 'c', 'date': dt.date(2027, 1, 12)}, {'slug': 'd', 'date': dt.date(2027, 1, 4)},
               {'slug': 'e', 'date': dt.date(2027, 1, 4), 'status': 'released'}]
        E = q.check_releases(rel, today=dt.date(2027, 1, 10))
        self.assertTrue(any('a on 2027-01-15 (Friday)' in e for e in E))
        self.assertTrue(any('share 2027-01-12' in e for e in E))
        self.assertTrue(any('d was due 2027-01-04' in e for e in E))
        self.assertFalse(any(' e ' in e for e in E))

    def test_live_study_is_never_stale_scheduled(self):
        import tempfile, os
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'releases.toml')
            open(f, 'w').write('[[release]]\nslug = "live-one"\ntitle = "T"\ndate = 2026-12-26\nstatus = "scheduled"\n')
            with mock.patch.object(q, 'published_slugs', return_value={'live-one'}):
                self.assertEqual(q.load_releases(f)[0]['status'], 'released')
                self.assertEqual(q.check_releases(q.load_releases(f), today=dt.date(2027, 1, 10)), [])
            with mock.patch.object(q, 'published_slugs', return_value=set()):
                self.assertTrue(q.check_releases(q.load_releases(f), today=dt.date(2027, 1, 10)))

    def test_launch_moves_follow_ups(self):
        import package
        with tempfile.TemporaryDirectory() as root:
            for i, d in enumerate(['2027-01-11', '2027-01-12']):
                slot_post(root, f'l{i}', d, 'launch')
            slot_post(root, 'f', '2027-01-13', 'follow-up')
            posts = q.load_all(root)[0]
            moved = package.reschedule_for_launch(posts, dt.date(2027, 1, 13), set(), dt.datetime(2027, 1, 1, tzinfo=UTC))
            self.assertEqual(moved, [('f', dt.date(2027, 1, 13), dt.date(2027, 1, 14))])
            self.assertIn('2027-01-14T14:50:00Z', open(os.path.join(root, 'f', 'post.toml')).read())
            moved = package.reschedule_for_launch(q.load_all(root)[0], dt.date(2027, 1, 12), set(), dt.datetime(2027, 1, 1, tzinfo=UTC))
            self.assertEqual(moved, [])             # launches never move each other


class FormatTests(unittest.TestCase):
    PAGE = ('<p>Daily outputs did not rise.</p><p>The finer test went the other way.</p>'
            '<p>A rival explanation is wallet software.</p><p>Would it hold for fees?</p>'
            '<p>Exact round outputs fell from 21.5% to 6.7% of small outputs.</p>')
    ED = {'finding_sentence': 'Daily outputs did not rise.', 'surprise': {'text': 'The finer test went the other way.'},
          'counterargument': 'A rival explanation is wallet software.', 'next_questions': ['Would it hold for fees?'],
          'discovery': {'number': '21.5% → 6.7%', 'sentence': 'Exact round outputs fell from 21.5% to 6.7% of small outputs.'}}

    def test_all_formats_pass_check_and_slots(self):
        import package
        with tempfile.TemporaryDirectory() as root:
            sd = study_root(root, extra=self.ED, page=self.PAGE)
            with mock.patch.object(q, 'ROOT', root):
                package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--reason', 'test without media'])
                posts, errs = q.load_all(os.path.join(root, 'queue'))
                self.assertEqual(errs, [])
                self.assertEqual(sorted(p.labels['angle'] for p in posts), ['discovery', 'finding', 'next-question', 'surprise'])
                for p in posts:
                    self.assertEqual(q.check_post(p, {'s'})[0], [], p.id)
                    self.assertTrue(p.parts('bluesky')[-1]['text'].endswith('https://theeconomicnode.com/research/s/'), p.id)
                self.assertEqual(q.check_slots(posts), [])
                days = sorted(p.scheduled.date() for p in posts)
                self.assertGreaterEqual((days[1] - days[0]).days, 2)        # the discovery, two days after the launch
                self.assertTrue(all((b - a).days >= 3 for a, b in zip(days[1:], days[2:])))

    def test_editorial_field_must_be_on_the_page(self):
        import package
        with tempfile.TemporaryDirectory() as root:
            sd = study_root(root, extra={**self.ED, 'finding_sentence': 'Outputs soared.'}, page=self.PAGE)
            with mock.patch.object(q, 'ROOT', root), self.assertRaises(SystemExit):
                package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--reason', 'test without media'])


class CaveatTests(unittest.TestCase):
    DNS = 'It does not show why payers chose dollars.'

    def test_does_not_show_travels_with_every_piece(self):
        import package
        page = FormatTests.PAGE + f'<p>{self.DNS}</p>'
        with tempfile.TemporaryDirectory() as root:
            sd = study_root(root, extra={**FormatTests.ED, 'does_not_show': self.DNS}, page=page)
            with mock.patch.object(q, 'ROOT', root):
                package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--reason', 'test without media'])
                posts, errs = q.load_all(os.path.join(root, 'queue'))
                self.assertEqual(errs, [])
                for p in posts:
                    if p.labels['angle'] != 'next-question':        # that format carries the finding, not the caveat
                        self.assertIn(self.DNS, ' '.join(x['text'] for x in p.parts('bluesky')), p.id)
                    self.assertEqual(q.check_post(p, {'s'})[0], [], p.id)
                thread = next(p for p in posts if p.labels['angle'] == 'finding')
                raw = open(os.path.join(thread.dir, 'post.toml'), encoding='utf-8').read()
                self.assertIn("What it doesn't show: " + self.DNS, raw)        # Nostr article summary
            sd2 = study_root(root, slug='t', extra={'does_not_show': 'Not on the page.'}, page='<p>Other text.</p>')
            with mock.patch.object(q, 'ROOT', root), self.assertRaises(SystemExit):
                package.main([sd2, '--queue', os.path.join(root, 'queue2'), '--no-video', '--no-media', '--reason', 'test without media'])

    def test_press_package(self):
        sys.path.insert(0, os.path.join(HERE, '..'))
        import corpus
        with tempfile.TemporaryDirectory() as root:
            study_root(root, extra={'finding_sentence': 'Daily outputs did not rise.', 'does_not_show': self.DNS,
                                    'key_chart': {'file': 'k.png', 'caption': 'Outputs per day.', 'alt': 'A flat line.'}})
            reg = json.load(open(os.path.join(root, 'studies.json')))
            site = {'base_url': 'https://theeconomicnode.com', 'name': 'The Economic Node'}
            md = corpus.press(root, site, reg, reg['studies'][0])
            for want in ('## The finding', 'Daily outputs did not rise.', "## What it doesn't show", self.DNS,
                         'https://theeconomicnode.com/research/s/', 'CC BY 4.0', 'Suggested credit: The Economic Node (2027)',
                         'embed/k.svg'):
                self.assertIn(want, md)
            rec = corpus.study_record(root, site, reg, reg['studies'][0])
            self.assertEqual(rec['doesNotShow'], self.DNS)


class DiscoveryTests(unittest.TestCase):
    def test_required_and_checked_against_the_page(self):
        import package
        st = {'limitations': ['L.']}
        with self.assertRaises(SystemExit):
            package.discovery(st, 'page')
        with self.assertRaises(SystemExit):        # a figure that is not on the page
            package.discovery({**st, 'discovery': {'number': '30% → 6.7%', 'sentence': 'S.'}}, 'S. 6.7%')
        with self.assertRaises(SystemExit):        # sentence not on the page
            package.discovery({**st, 'discovery': {'number': '6.7%', 'sentence': 'Other.'}}, 'S. 6.7%')
        with self.assertRaises(SystemExit):        # a study name is never the bold line (founder, Dec 31, 2026)
            package.discovery({**st, 'title': 'Repeated bitcoin amounts', 'discovery': {'number': 'Repeated bitcoin amounts', 'sentence': 'S.'}}, 'S.')
        d = package.discovery({**st, 'discovery': {'number': '6.7%', 'sentence': 'S.'}}, 'S. 6.7%')
        parts = package.discovery_parts(st, 'https://theeconomicnode.com/research/s/', {}, d)
        self.assertTrue(parts[0].startswith('6.7%'))
        self.assertIn("What it doesn't show: L.", parts[1])
        self.assertTrue(parts[1].endswith('/research/s/'))

    def test_card_html(self):
        sys.path.insert(0, os.path.join(HERE, '..', 'cards'))
        import card
        doc, size, alt = card.discovery_card({'number': '21.5% → 6.7%', 'sentence': 'S.', 'caveat': 'C.', 'title': 'T',
                                              'url': 'https://theeconomicnode.com/research/s/'})
        self.assertEqual(size, (1200, 675))
        self.assertIn('21.5% → 6.7%', doc)
        self.assertIn("What it doesn't show: C.", alt)

    def test_link_shape_is_1200x630(self):
        """Founder Dec 28, 2026: link-preview cards are 1.91:1 so X, Facebook, LinkedIn and Bluesky crop nothing."""
        sys.path.insert(0, os.path.join(HERE, '..', 'cards'))
        import card
        doc, size, _ = card.discovery_card({'number': 'Repeated bitcoin amounts', 'sentence': 'S.', 'caveat': 'C.', 'title': 'T',
                                            'url': 'https://theeconomicnode.com/research/s/', 'shape': 'link'})
        self.assertEqual(size, (1200, 630))

    def test_link_cue_card(self):
        sys.path.insert(0, os.path.join(HERE, '..', 'cards'))
        import card
        doc, size, alt = card.discovery_card({'number': 'N', 'sentence': 'S.', 'caveat': 'C.', 'title': 'Why?', 'takeaway': 'A short takeaway.',
                                              'url': 'https://theeconomicnode.com/research/s/', 'shape': 'link'})
        self.assertEqual(size, (1200, 630))
        self.assertIn('Full study here', doc)
        self.assertIn('A short takeaway.', alt)
        self.assertIn("What it doesn't show: C.", alt)

    def test_card_never_cuts_text(self):
        """Chart design audit, Dec 20, 2026 (items 16, 17): a card shrinks text to a floor and then refuses; the phone
        share shape is 1080x1350 with no lettering under 32px; one optional boundary line sits under the title."""
        sys.path.insert(0, os.path.join(HERE, '..', 'cards'))
        import card, tempfile
        base = {'number': '6.7%', 'sentence': 'S.', 'caveat': 'C.', 'title': 'T', 'url': 'https://theeconomicnode.com/research/s/'}
        doc, size, _ = card.discovery_card({**base, 'shape': 'phone'})
        self.assertEqual(size, (1080, 1350))
        self.assertIn('data-min-type="32"', doc)
        self.assertIn('data-fit="text"', doc)
        with self.assertRaises(SystemExit):
            card.discovery_card({**base, 'shape': 'square'})
        spec = json.load(open(os.path.join(HERE, '..', 'cards', 'example-bar.json'), encoding='utf-8'))
        doc, size, _ = card.chart_card({**spec, 'shape': 'phone', 'boundary': 'This counts coins, not people or purchases.'})
        self.assertEqual(size, (1080, 1350))
        self.assertIn('This counts coins, not people or purchases.', doc)
        self.assertNotIn('font-size="17"', doc)                       # phone lettering is scaled above the minimum
        self.assertEqual(card.SERIES[:2], ['#c2571a', '#2f6fb3'])        # the one shared palette (tools/chart_palette.py)
        with self.assertRaises(SystemExit):                             # a share image shows a few bars, not a table
            card.chart_card({**spec, 'shape': 'phone', 'x': list('abcdefgh'), 'series': [{'name': 'n', 'values': list(range(1, 9))}]})
        four = {**spec, 'chart': 'line', 'x': [1, 2, 3], 'series': [{'name': f's{i}', 'values': [1, 2, 3 + i / 10]} for i in range(4)]}
        ys = [float(y) for y in re.findall(r'<text x="[\d.]+" y="([\d.]+)" font-size="20" font-weight="600"', card.chart_card(four)[0])]
        self.assertTrue(all(round(b - a) == 46 for a, b in zip(ys, ys[1:])), ys)   # end labels 46px apart, whatever the series count
        chrome = card.find_chrome()
        if not chrome:
            self.skipTest('no Chrome: the fit check runs where cards are rendered')
        with tempfile.TemporaryDirectory() as d:
            ok = os.path.join(d, 'ok.png')
            card.render(*card.discovery_card(base)[:2], ok)
            self.assertTrue(os.path.isfile(ok))
            for bad in ({**base, 'sentence': 'word ' * 150}, {**base, 'shape': 'phone', 'caveat': 'word ' * 200}):
                out = os.path.join(d, 'bad.png')
                with self.assertRaises(SystemExit):
                    card.render(*card.discovery_card(bad)[:2], out)
                self.assertFalse(os.path.exists(out))                 # refused: no picture with cut-off text is written
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300"><text x="590" y="100" font-size="20">'
                   'a label that runs far past the right edge</text></svg>')
            with self.assertRaises(SystemExit):
                card.render(*card.svg_card(svg), os.path.join(d, 'svg.png'))
            wide_label = {**spec, 'x': ['a category label far too long for the room beside the bars'] + spec['x'][1:]}
            with self.assertRaises(SystemExit):                         # clipped by the chart's own box, inside the card
                card.render(*card.chart_card(wide_label)[:2], os.path.join(d, 'label.png'))
            for shape in ('wide', 'phone'):                             # both shipped examples pass in both shapes
                for ex in ('example-bar.json', 'example-chart.json'):
                    e = json.load(open(os.path.join(HERE, '..', 'cards', ex), encoding='utf-8'))
                    card.render(*card.chart_card({**e, 'shape': shape, 'boundary': 'This counts coins, not people or purchases.'})[:2],
                                os.path.join(d, 'e.png'))

    def test_palette(self):
        sys.path.insert(0, os.path.join(HERE, '..'))
        import chart_palette as P
        self.assertEqual(len(P.ordered(3)), 3)
        self.assertEqual(P.ordered(8)[0], '#f6dcc9')
        for n in range(2, 9):                                           # light to dark, every step darker than the last
            lum = [sum(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in P.ordered(n)]
            self.assertEqual(lum, sorted(lum, reverse=True))
            self.assertEqual(len(set(lum)), n)                          # and no colour used twice
        with self.assertRaises(ValueError):
            P.ordered(9)
        self.assertNotIn(P.BRAND_ORANGE, P.SERIES)                      # the brand orange is never a mark colour


class DatasetMirrorTests(unittest.TestCase):
    def _root(self, root):
        sd = study_root(root, extra={'does_not_show': 'It does not show why.'})
        os.makedirs(os.path.join(sd, 'data'))
        open(os.path.join(sd, 'data', 'daily.csv'), 'w').write('day,n\n2020-01-01,3\n')
        open(os.path.join(sd, 'data', 'README.md'), 'w').write('# Data\n\n- daily.csv: day, n (outputs).\n')

    def test_off_by_default_then_uploads_once(self):
        import datasets as D
        calls = []
        ups = {'huggingface': lambda d, slug, env: calls.append(('hf', slug, sorted(os.listdir(d)))) or 'https://hf/x',
               'kaggle': lambda d, slug, env, first: calls.append(('kg', slug, first)) or 'https://kaggle/x'}
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            self._root(root)
            self.assertIn('not "true"', D.run(state, {}, root, uploaders=ups)[0][2])
            env = {'DATASETS_ENABLED': 'true', 'HF_TOKEN': 't', 'HF_NAMESPACE': 'n'}
            out = D.run(state, env, root, uploaders=ups)
            self.assertIn(('kaggle', '-', 'skipped: KAGGLE_API_TOKEN and KAGGLE_USERNAME not set'), out)
            self.assertEqual(calls, [('hf', 's', ['README.md', 'daily.csv', 'dataset-metadata.json'])])
            D.run(state, env, root, uploaders=ups)
            self.assertEqual(len(calls), 1)                         # unchanged: nothing re-sent
            env.update(KAGGLE_API_TOKEN='k', KAGGLE_USERNAME='u')
            D.run(state, env, root, uploaders=ups)
            self.assertEqual(calls[-1], ('kg', 's', True))

    def test_card_links_back_and_carries_caveat(self):
        import datasets as D
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as out:
            self._root(root)
            entry = D.published(root)[0]
            D.folder(root, entry, out)
            card = open(os.path.join(out, 'README.md')).read()
            for want in ('license: cc0-1.0', 'https://theeconomicnode.com/research/s/', 'It does not show why.',
                         'daily.csv: day, n', 'the study page is right'):
                self.assertIn(want, card)
            meta = json.load(open(os.path.join(out, 'dataset-metadata.json')))
            self.assertEqual(meta['licenses'], [{'name': 'CC0-1.0'}])
            self.assertTrue(6 <= len(meta['title']) <= 50 and len(meta['subtitle']) <= 80)

    def test_static_data_api(self):
        sys.path.insert(0, os.path.join(HERE, '..'))
        import corpus
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as dist:
            self._root(root)
            reg = json.load(open(os.path.join(root, 'studies.json')))
            top = corpus.data_api(root, {'base_url': 'https://theeconomicnode.com', 'name': 'The Economic Node'}, reg, dist)
            self.assertEqual(top['studies'][0]['index'], 'https://theeconomicnode.com/data/s/v1/index.json')
            rows = json.load(open(os.path.join(dist, 'data', 's', 'v1', 'daily.json')))
            self.assertEqual(rows, {'columns': ['day', 'n'], 'rows': [['2020-01-01', '3']]})
            idx = json.load(open(os.path.join(dist, 'data', 's', 'v1', 'index.json')))
            self.assertEqual(idx['doesNotShow'], 'It does not show why.')


class DigestItemTests(unittest.TestCase):
    def test_finding_chart_why_and_caveat_in_order(self):
        with tempfile.TemporaryDirectory() as root:
            study_root(root, slug='a', extra={'finding_sentence': 'F.', 'why_it_matters': 'W.', 'does_not_show': 'D.',
                                              'key_chart': {'file': 'k.png', 'alt': 'A chart.', 'caption': 'C.'}})
            items = digest.publications(root) if hasattr(digest, 'publications') else None
            if items is None:
                self.skipTest('digest has no publications() helper')
            _, body = digest.compose(items, dt.date(2027, 1, 15))
            order = [body.index(x) for x in ('**What we found.** F.', '![A chart.]', '**Why it matters.** W.', "**What it doesn't show.** D.")]
            self.assertEqual(order, sorted(order))


class DigestFrameTests(unittest.TestCase):
    """Founder, December 20, 2026 (simulated email journey): question subject, menu, appeal order, for_you line, promise."""
    def _root(self, root):
        study_root(root, slug='a', date='2027-01-11', extra={'reader_question': 'Do big coins move more?', 'finding_sentence': 'They do.',
                                                             'why_it_matters': 'W.', 'for_you': 'When you read this, check the size. Second sentence.',
                                                             'key_chart': {'file': 'k.png', 'alt': 'A.', 'caption': 'Faster blocks, cheaper fees'}})
        study_root(root, slug='b', date='2027-01-13', extra={'reader_question': 'Do fees rise when blocks slow?', 'finding_sentence': 'Yes.',
                                                             'why_it_matters': 'It matters.'})

    def test_subject_menu_order_and_for_you(self):
        with tempfile.TemporaryDirectory() as root:
            self._root(root)
            with mock.patch.object(q, 'ROOT', root):
                subject, body = digest.compose(digest.publications(root), dt.date(2027, 1, 15))
                self.assertEqual(subject, 'Do fees rise when blocks slow?')
                self.assertLess(body.index('1. Do fees rise when blocks slow?'), body.index('2. Do big coins move more?'))
                self.assertIn('**Why it matters.** W.', body)                   # written to stand alone, so it comes first (Dec 30, 2026)
                self.assertNotIn('Second sentence', body); self.assertNotIn('**What this means for you.**', body)
                self.assertIn('**Why it matters.** It matters.', body)
                self.assertNotIn('Faster blocks, cheaper fees', body)           # a caption that is only a chart title
                self.assertIn(digest.EMAIL_PROMISE, body); self.assertIn('/reading-paths/', body); self.assertIn('/glossary/', body)
                os.makedirs(os.path.join(root, 'distribution'))
                open(os.path.join(root, digest.ORDER_FILE), 'w').write('# appeal\na\n')
                subject, body = digest.compose(digest.publications(root), dt.date(2027, 1, 15))
                self.assertEqual(subject, 'Do big coins move more?')

    def test_long_question_gives_way_to_title_and_single_item(self):
        with tempfile.TemporaryDirectory() as root:
            study_root(root, slug='a', extra={'reader_question': 'Is it true that ' + 'very ' * 20 + 'big coins move more?', 'finding_sentence': 'F.'})
            with mock.patch.object(q, 'ROOT', root):
                subject, body = digest.compose(digest.publications(root), dt.date(2027, 1, 15))
            self.assertEqual(subject, 'Study a'); self.assertIn('One new study this week', body); self.assertNotIn('1. ', body)

    def test_menu_is_not_plain_checked_and_abbreviation_cut_falls_back(self):
        with tempfile.TemporaryDirectory() as root:
            study_root(root, slug='a', extra={'finding_sentence': 'F.', 'why_it_matters': 'It matters.', 'for_you': 'In the U.S. Treasury market this is known.'})
            study_root(root, slug='b', date='2027-01-13', extra={'finding_sentence': 'G.'})
            with mock.patch.object(q, 'ROOT', root):
                _, body = digest.compose(digest.publications(root), dt.date(2027, 1, 15))
            self.assertIn('**Why it matters.** It matters.', body); self.assertNotIn('**What this means for you.**', body)
            self.assertNotIn('1. ', digest.reader_text(body)); self.assertIn('2. Study b', body)

    def test_support_field_warnings(self):
        self.assertEqual(digest.study_email_warnings({'why_it_matters': 'One short sentence.', 'does_not_show': 'It is about coins.'}), [])
        w = digest.study_email_warnings({'why_it_matters': 'One. Two. Three.', 'does_not_show': ' '.join(['word'] * 30) + '.'})
        self.assertEqual(len(w), 2)


class WelcomePlainTests(unittest.TestCase):
    def test_welcome_must_be_plain(self):
        import welcome
        s, b = welcome.load()
        self.assertEqual(welcome.check(s, b), [])
        self.assertTrue(any('not plain' in e for e in welcome.check(s, b + '\nWe test each null hypothesis against a frozen protocol.\n')))


class DigestPlainTests(unittest.TestCase):
    """Founder, December 14, 2026: the email is built from the plain top of the page, never from protocol fields."""
    def test_reader_question_not_protocol_question_and_no_result_label(self):
        with tempfile.TemporaryDirectory() as root:
            study_root(root, slug='a', extra={'reader_question': 'Do big coins move more?', 'finding_sentence': 'They do.',
                                              'finding_type': 'supported (gradient); extreme-coin sensitivity not supported',
                                              'question': 'Does turnover rise with output size across eras?'})
            _, body = digest.compose(digest.publications(root), dt.date(2027, 1, 15))
            self.assertIn('**The question.** Do big coins move more?', body)
            self.assertNotIn('turnover', body); self.assertNotIn('supported', body); self.assertNotIn('version', body.lower())
            self.assertIn('New study', body)

    def test_technical_field_left_out_and_repeated_caption_dropped(self):
        with tempfile.TemporaryDirectory() as root:
            study_root(root, slug='a', extra={'reader_question': 'Q?', 'finding_sentence': 'Small coins are spent more often now.',
                                              'why_it_matters': 'The age mix drives velocity.', 'does_not_show': 'It is about coins, not people.',
                                              'key_chart': {'file': 'k.png', 'alt': 'Residual chart.', 'caption': 'Small coins are spent more often'}})
            _, body = digest.compose(digest.publications(root), dt.date(2027, 1, 15))
            self.assertNotIn('Why it matters', body); self.assertNotIn('*Small coins are spent more often*', body)
            self.assertIn('It is about coins, not people.', body)
            self.assertEqual(digest.plain_errors(digest.reader_text(body)), [])

    def test_plain_errors(self):
        self.assertTrue(digest.plain_errors('Result. supported (small-output count contrast); unresolved.'))
        self.assertTrue(digest.plain_errors('Confirmed, narrower than first stated.'))
        self.assertTrue(digest.plain_errors('How much of the fall in value-weighted spending velocity does the age mix predict?'))
        self.assertTrue(digest.plain_errors(' '.join(['word'] * 40) + '.'))
        self.assertEqual(digest.plain_errors('Big coins move more than small ones, but the gap has narrowed.'), [])

    def test_release_check_fields(self):
        self.assertEqual(digest.study_email_errors({'reader_question': 'Q?', 'finding_sentence': 'F.'}), [])
        self.assertTrue(digest.study_email_errors({'reader_question': 'Does turnover rise?', 'finding_sentence': 'F.'}))
        self.assertTrue(digest.study_email_errors({'finding_sentence': 'F.'}))


class LimitsShortOptInTests(unittest.TestCase):
    """Founder, Dec 30, 2026: the second Short is made only when the study's media file asks for it."""
    def test_only_the_flag_asks_for_it(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(q, 'MEDIA_DIR', d):
            self.assertFalse(q.limits_short('s'))
            p = os.path.join(d, 's.toml')
            open(p, 'w').write('[[shorts]]\nangle = "limits"\nlines = ["One."]\n')
            self.assertFalse(q.limits_short('s'))
            open(p, 'w').write('limits_short = true\n')
            self.assertTrue(q.limits_short('s'))

    def test_the_finding_does_not_need_a_limits_script(self):
        import shorts
        sj = {'slug': 's', 'title': 'T', 'question': 'Does X rise?', 'short_answer': 'No.', 'finding_type': 'null'}
        self.assertEqual(set(shorts.scripts(sj, '', ('finding',))), {'finding'})


class ShortsScriptTests(unittest.TestCase):
    def test_two_angles_from_published_text(self):
        import shorts
        sj = {'slug': 's', 'title': 'T', 'question': 'Does X rise?', 'short_answer': 'No.', 'finding_type': 'null',
              'limitations': ['First limit.', 'Second limit.'], 'counterargument': 'A rival.'}
        sc = shorts.scripts(sj, 'A rival.')
        self.assertEqual(set(sc), {'finding', 'limits'})
        self.assertEqual([x for x, _ in sc['limits']['lines']], ['First limit.', 'Second limit.', 'The strongest alternative explanation: A rival.'])
        self.assertIn('Result: Null result.', [x for x, _ in sc['finding']['lines']])

    def test_finding_short_opens_on_the_plain_line(self):
        # Dec 20, 2026 (social voice audit): plain line first, finding, what it doesn't show; no formal question
        import shorts
        from unittest import mock
        sj = {'slug': 's', 'title': 'T', 'question': 'Does X rise?', 'finding_sentence': 'X did not rise.', 'finding_type': 'null',
              'limitations': ['First limit.'], 'does_not_show': 'It cannot rule out small cases.'}
        with mock.patch.object(shorts, 'plain_line', return_value='We found no sign that X rises.'):
            sc = shorts.scripts(sj, 'X did not rise. It cannot rule out small cases.')['finding']
        self.assertEqual([x for x, _ in sc['lines']], ['We found no sign that X rises.', 'X did not rise.',
                                                       "What it doesn't show: It cannot rule out small cases."])
        self.assertTrue(sc['opens_plain'])

    def test_custom_lines_must_be_on_page_and_short(self):
        import shorts
        sj = {'slug': 's', 'title': 'T', 'question': 'Q?', 'short_answer': 'A.', 'finding_type': 'null', 'limitations': ['L.'],
              'shorts': [{'angle': 'finding', 'lines': ['Not on the page.']}]}
        with self.assertRaises(SystemExit):
            shorts.scripts(sj, 'Something else.')
        sj['shorts'] = [{'angle': 'finding', 'lines': ['word ' * 200]}]
        with self.assertRaises(SystemExit):
            shorts.scripts(sj, 'word ' * 200)


class ReviewGateTests(unittest.TestCase):
    def test_open_critical_and_major_findings_block_until_answered(self):
        with tempfile.TemporaryDirectory() as root:
            study_root(root)
            d = os.path.join(root, 'queue', 'p'); os.makedirs(d)
            open(os.path.join(d, 'post.toml'), 'w').write(
                'id = "p"\nkind = "study"\nscheduled = 2027-01-14T15:00:00Z\nplatforms = ["bluesky"]\n'
                'source = "https://theeconomicnode.com/research/s/"\n\n[[claims]]\nclaim = "c"\nsupport = "s"\n\n[[parts]]\ntext = "t"\n')
            sha = hashlib.sha256(open(os.path.join(d, 'post.toml'), 'rb').read()).hexdigest()
            rec = {'post_sha256': sha, 'findings': [{'id': 'F1', 'severity': 'critical', 'rule': 2, 'problem': 'scope expanded'},
                                                    {'id': 'F2', 'severity': 'major', 'rule': 2, 'problem': 'more context'}], 'responses': {}}
            json.dump(rec, open(os.path.join(d, 'review.json'), 'w'))
            with mock.patch.object(q, 'ROOT', root):
                post = q.load_all(os.path.join(root, 'queue'))[0][0]
                errs, warns = q.check_post(post, {'s'})
                self.assertTrue(any('outside review F1' in e for e in errs))
                self.assertTrue(any('outside review F2' in e for e in errs))      # founder, Dec 29, 2026: majors are fixed or answered
                rec['responses'] = {'F1': 'rejected: the caveat is in part 2', 'F2': 'rejected: true as it reads'}
                json.dump(rec, open(os.path.join(d, 'review.json'), 'w'))
                self.assertFalse(any('outside review' in e for e in q.check_post(post, {'s'})[0]))


class PostReviewBatchTests(unittest.TestCase):
    """Founder, Dec 17, 2026: nightly post reviews go through the Batch API (same model, effort and input; half price)."""
    def test_submit_then_collect_writes_review_at_batch_rate(self):
        import review_posts as RP
        sys.path.insert(0, os.path.join(HERE, '..', 'translate'))
        import review as TR
        with tempfile.TemporaryDirectory() as root:
            queue = os.path.join(root, 'queue'); d = os.path.join(queue, 'p'); os.makedirs(d)
            open(os.path.join(d, 'post.toml'), 'w').write(
                'id = "p"\nkind = "study"\nscheduled = 2027-01-14T15:00:00Z\nplatforms = ["bluesky"]\n'
                'source = "https://theeconomicnode.com/research/s/"\n\n[[claims]]\nclaim = "c"\nsupport = "s"\n\n[[parts]]\ntext = "t"\n')
            calls = []
            out = {'verdict': 'ok', 'findings': [{'severity': 'minor', 'rule': 1, 'problem': 'x', 'fix': 'y'}]}
            line = json.dumps({'custom_id': 'p0', 'response': {'status_code': 200, 'body': {
                'usage': {'prompt_tokens': 1_000_000, 'completion_tokens': 0},
                'choices': [{'message': {'content': json.dumps(out)}}]}}})
            def api(key, method, path, body=None, headers=None, raw=False):
                calls.append((method, path))
                if path == '/files': return {'id': 'file-1'}
                if path == '/batches': return {'id': 'batch_1'}
                if path == '/batches/batch_1': return {'status': 'completed', 'output_file_id': 'file-2'}
                if path == '/files/file-2/content': return line.encode()
                raise AssertionError(path)
            orig = q.load_all
            with mock.patch.object(q, 'QUEUE', queue), mock.patch.object(RP, 'STATE', os.path.join(queue, '_review_batch.json')), \
                 mock.patch.object(q, 'load_all', lambda queue=queue: orig(queue)), \
                 mock.patch.object(RP, 'source_text', lambda p: 'source'), mock.patch.object(RP, 'reuse_review', lambda p, b: False), \
                 mock.patch.object(TR, 'api', api), mock.patch.dict(os.environ, {'OPENAI_API_KEY': 'k'}):
                RP.main(['--batch'])
                self.assertTrue(os.path.isfile(RP.STATE))
                self.assertFalse(os.path.isfile(os.path.join(d, 'review.json')))
                self.assertNotIn(('POST', '/chat/completions'), calls)
                RP.main([])   # a synchronous run collects first and pays nothing more
                self.assertFalse(os.path.isfile(RP.STATE))
                rec = json.load(open(os.path.join(d, 'review.json')))
                self.assertEqual(rec['cost_usd'], RP.PRICE[0])   # the posts route's batch rate, not twice it
                self.assertEqual(len(rec['findings']), 1)
                self.assertNotIn(('POST', '/chat/completions'), calls)
                # outside audit R3-02 (Dec 29, 2026): the page changes while a batch is out, so its review is not used
                self.assertEqual(rec['round'], 1); self.assertTrue(rec['reviewed_at'].endswith('Z'))
                os.remove(os.path.join(d, 'review.json')); RP.main(['--batch']); RP._SOURCE_SHA.clear()
                with mock.patch.object(RP, 'source_text', lambda p: 'a corrected source'):
                    self.assertEqual(rec['findings'][0]['severity'], 'minor'); RP.main(['--collect'])
                    self.assertFalse(os.path.isfile(RP.STATE)); self.assertFalse(os.path.isfile(os.path.join(d, 'review.json')))
                    self.assertEqual([p.id for p in RP.todo(q.load_all()[0])], ['p'])
                RP._SOURCE_SHA.clear()

    def test_a_new_doi_does_not_throw_a_review_away(self):
        import review_posts as RP
        src = lambda doi, claim='c': lambda p: f'===== PAGE TEXT (x) =====\n{claim} {doi}\n\n===== study.json =====\n' + json.dumps({'title': claim, 'zenodo_doi': doi})
        def h(f):
            with mock.patch.object(RP, 'source_text', f): return RP.claims_sha(None)
        self.assertEqual(h(src('10.5281/zenodo.1')), h(src('10.5281/zenodo.22'))); self.assertNotEqual(h(src('')), h(src('', 'other')))

    def test_the_writer_counts_rounds_and_the_scheduler_stops_at_three(self):
        import review_posts as RP
        with tempfile.TemporaryDirectory() as root:
            queue = os.path.join(root, 'queue'); d = os.path.join(queue, 'p'); os.makedirs(d); orig = q.load_all
            bad = {'findings': [{'severity': 'major', 'problem': 'x'}]}
            def version(n):
                open(os.path.join(d, 'post.toml'), 'w').write(f'id = "p"\nkind = "study"\nscheduled = 2027-01-14T15:00:00Z\nplatforms = ["bluesky"]\n'
                                                              f'source = "https://theeconomicnode.com/research/s/"\n\n[[parts]]\ntext = "v{n}"\n')
                return RP.todo(orig(queue)[0])
            with mock.patch.object(RP, 'source_text', lambda p: 's'), mock.patch.object(q, 'REVIEWS', os.path.join(root, 'none')):
                for n in (1, 2, 3):
                    work = version(n); self.assertEqual(len(work), 1, n); RP.write(work[0], bad, RP.brief_sha(), True, 0.1, 1)
                    self.assertEqual(json.load(open(os.path.join(d, 'review.json')))['round'], n)
                self.assertEqual(version(4), [])
            RP._SOURCE_SHA.clear()


class MajorsBlockTests(unittest.TestCase):
    """Founder, Dec 29, 2026: a valid major is fixed before release; one that needs no change is answered with the reason."""
    def test_an_open_major_blocks_until_answered_and_only_from_the_date(self):
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'post.toml'); open(path, 'w').write('x'); sha = hashlib.sha256(b'x').hexdigest()
            def errors(day, **resp):
                post = q.Post(path, {'id': 'x', 'scheduled': day}); post.dir = d
                json.dump({'post_sha256': sha, 'findings': [{'id': 'F1', 'severity': 'major'}, {'id': 'F2', 'severity': 'minor'}], 'responses': resp},
                          open(os.path.join(d, 'review.json'), 'w'))
                with mock.patch.object(q, 'needs_review', return_value=True): return [len(x) for x in q.check_review(post)]
            new, old = dt.datetime(2026, 12, 30, 15, tzinfo=dt.timezone.utc), dt.datetime(2026, 12, 29, 15, tzinfo=dt.timezone.utc)
            self.assertEqual(errors(new), [1, 1]); self.assertEqual(errors(new, F1='rejected: true, and read 6 of 6'), [0, 1]); self.assertEqual(errors(old), [0, 2])


class RemadeVideoTests(unittest.TestCase):
    """Outside audit R3-03 (Dec 29, 2026): a re-made narrated video takes its length and chapters into the unsent post."""
    def test_text_follows_the_new_video(self):
        import package as P
        sys.path.insert(0, os.path.join(HERE, '..', 'media'))
        import make_media as M
        ep = {'release': 'new', 'source': 'studies/s/x', 'duration_s': 900, 'assets': {'video.mp4': {'sha256': 'b' * 64}},
              'video': {'duration_s': 174.29, 'chapters': [[0, 'Introduction'], [75.2, 'In 30 seconds'], [146.9, 'About "it"']]}}
        lines = lambda when: ['id = "p-s-narrated"', f'scheduled = {when}', '[video]', 'release = "old"', f'sha256 = "{"a" * 64}"',
                              'alt = """Narrated video, 1:54 long. A voice reads."""', '', '[[parts]]', 'text = """Lead.', '', 'Chapters', '0:00 Introduction', '0:40 What "fee" means', '1:26 About"""']
        for when, edit, moves in (('2099-01-01T15:00:00Z', False, True), ('2099-01-01T15:00:00Z', True, False), ('2020-01-01T15:00:00Z', False, False)):
            with tempfile.TemporaryDirectory() as root:
                d = os.path.join(root, 'distribution', 'queue', 'p-s-narrated'); os.makedirs(d); f = os.path.join(d, 'post.toml')
                text = P.generated_text(lines(when)); open(f, 'w').write(text.replace('Lead.', 'My lead.') if edit else text)
                with mock.patch.object(M, 'ROOT', root), mock.patch.object(M, 'package', lambda: P): M.repoint_narrated_posts(ep)
                t = open(f).read(); self.assertIn('release = "new"', t); self.assertIn('b' * 64, t)
                self.assertEqual('2:54 long' in t, moves); self.assertEqual('0:00 Introduction\n1:15 In 30 seconds\n2:26 About "it"' in t, moves)
                if moves: self.assertFalse(P.hand_edited(f)); self.assertNotIn('1:26', t)
                import tomllib; vid = {**tomllib.loads(t)['video'], 'alt': tomllib.loads(t)['video']['alt']}
                post = q.Post(f, {**tomllib.loads(t), 'platforms': ['youtube']})
                with mock.patch.object(q, 'release_episode', return_value=ep): self.assertEqual(len(q.stale_video_text(post, vid)), 0 if moves else 2)
                self.assertEqual(q.can_still_send(post), when > '2026')
                two = {**ep, 'video': {**ep['video'], 'chapters': ep['video']['chapters'][:2]}}
                if moves: self.assertNotIn('Chapters', M.retime(t, two, False)); tomllib.loads(M.retime(t, two, False))

    def test_the_reading_moves_with_the_chapter_times_only(self):
        sys.path.insert(0, os.path.join(HERE, '..', 'media')); sys.path.insert(0, os.path.join(HERE, '..', 'reader_sim'))
        import make_media as M, short_items as si
        P = lambda lead, t: f'[[parts]]\ntext = """{lead}\n\nChapters\n0:00 Introduction\n{t} About"""\n'
        S = lambda t: si.sha(si.post_text(__import__('tomllib').loads(t)['parts'][0]['text'])); long = 'This is a lead that newcomers read and could say back.'
        with tempfile.TemporaryDirectory() as root, mock.patch.object(M, 'ROOT', root):
            os.makedirs(os.path.join(root, 'content')); f = os.path.join(root, 'content', 'comprehension.json')
            json.dump({S(P(long, '1:00')): {'passed': True}}, open(f, 'w'))
            M.keep_reading(P(long, '1:00'), P(long, '2:00')); M.keep_reading(P(long, '1:00'), P('Another ' + long, '1:00')); r = json.load(open(f))
        self.assertEqual(set(r), {S(P(long, '1:00')), S(P(long, '2:00'))})


class JustInTimeReviewTests(unittest.TestCase):
    """Founder, Dec 17, 2026: posts are reviewed within a week of their slot; reviews of posts on main live in
    distribution/reviews/<id>/ and count like the post folder's own; a due post is never sent unreviewed."""
    def test_review_in_reviews_dir_counts_and_window(self):
        with tempfile.TemporaryDirectory() as root:
            queue = os.path.join(root, 'queue'); d = os.path.join(queue, 'p'); os.makedirs(d)
            far = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=20)).strftime('%Y-%m-%dT%H:%M:%SZ')
            open(os.path.join(d, 'post.toml'), 'w').write(
                f'id = "p"\nkind = "study"\nscheduled = {far}\nplatforms = ["bluesky"]\n'
                'source = "https://theeconomicnode.com/research/s/"\n\n[[claims]]\nclaim = "c"\nsupport = "s"\n\n[[parts]]\ntext = "t"\n')
            post = q.load_all(queue)[0][0]
            self.assertFalse(q.in_review_window(post))
            with mock.patch.object(q, 'REVIEWS', os.path.join(root, 'reviews')):
                self.assertIsNone(q.current_review(post)[1])
                rd = os.path.join(root, 'reviews', 'p'); os.makedirs(rd)
                sha = hashlib.sha256(open(post.path, 'rb').read()).hexdigest()
                json.dump({'post_sha256': sha, 'findings': [{'id': 'F1', 'severity': 'critical', 'problem': 'x'}]},
                          open(os.path.join(rd, 'review.json'), 'w'))
                self.assertIsNotNone(q.current_review(post)[1])
                self.assertTrue(any('outside review F1' in e for e in q.check_review(post)[0]))



class ReachScorecard(unittest.TestCase):
    """metrics.scorecard: before/after the Dec 18 posting standard (founder "All three", Dec 18, 2026)."""
    def rec(self, day, **counts):
        import datetime as dt
        return {'post': f'p{day}', 'platform': 'x', 'scheduled': dt.datetime(2026, 12, day, 14, tzinfo=dt.timezone.utc),
                'counts': counts, 'week1': counts, 'labels': {}}

    def test_splits_at_the_standard_and_rates_engagement(self):
        import metrics
        text = '\n'.join(metrics.scorecard([self.rec(17, likes=1, impressions=10), self.rec(20, likes=3, impressions=100)]))
        self.assertIn('| x | before | 1 (too few) | 1 | 10 | 10.0% |', text)
        self.assertIn('| x | after | 1 (too few) | 3 | 100 | 3.0% |', text)
        self.assertIn('Not connected', text)

    def test_visits_by_post_section(self):
        import metrics
        visits = {'this': {'Bluesky': 2}, 'prev': {}, 'campaigns': {'post-a': 3, 'post-b': 1}}
        text = '\n'.join(metrics.scorecard([self.rec(20, likes=3, impressions=100)], visits))
        self.assertIn('| post-a | 3 |', text)
        self.assertLess(text.index('| post-a | 3 |'), text.index('| post-b | 1 |'))
        none = '\n'.join(metrics.scorecard([self.rec(20, likes=3, impressions=100)], {'this': {}, 'prev': {}}))
        self.assertIn('No campaign-tagged visits', none)


class HookShortTests(unittest.TestCase):
    """Video/audio audit Dec 20, 2026 (rules 1 to 4): a study with a published hook gets comparison-first Shorts, 40 s at most,
    one limit, and a limits Short of the hook, "But what don't we know?" and one limit. Studies without a hook are unchanged."""
    SJ = {'slug': 's', 'title': 'T', 'question': 'Does X rise?', 'finding_sentence': 'X did not rise.', 'finding_type': 'null',
          'limitations': ['First limit.', 'Second limit.'], 'does_not_show': 'It cannot rule out small cases.',
          'hook': 'If all the runners agreed to jog, the race would be easier.'}
    PAGE = 'If all the runners agreed to jog, the race would be easier. X did not rise. It cannot rule out small cases.'

    def test_hook_first_one_limit_short_outro_never_a_result_line(self):
        import shorts
        sc = shorts.scripts(dict(self.SJ), self.PAGE)
        self.assertEqual([x for x, _ in sc['finding']['lines']],
                         [self.SJ['hook'], 'X did not rise.', "What it doesn't show: It cannot rule out small cases."])
        self.assertEqual([x for x, _ in sc['limits']['lines']],
                         [self.SJ['hook'], "But what don't we know?", 'It cannot rule out small cases.'])
        self.assertTrue(sc['finding']['opens_plain'] and sc['limits']['opens_plain'])
        self.assertEqual(sc['finding']['outro'], shorts.OUTRO_HOOK)

    def test_a_hook_not_on_the_page_changes_nothing(self):
        import shorts
        from unittest import mock
        with mock.patch.object(shorts, 'plain_line', return_value=''):
            sc = shorts.scripts(dict(self.SJ), 'X did not rise. It cannot rule out small cases.')
        self.assertEqual(sc['finding']['lines'][0][0], 'Does X rise?')
        self.assertEqual(sc['finding']['outro'], shorts.OUTRO)


class KaggleCreateFallback(unittest.TestCase):
    def test_existing_dataset_gets_a_version(self):
        import subprocess, datasets
        from unittest import mock
        calls = []
        def fake(cmd, **kw):
            calls.append(cmd[2])
            if cmd[2] == 'create':
                return subprocess.CompletedProcess(cmd, 1, '', 'The requested slug "x" is already in use by a dataset.')
            return subprocess.CompletedProcess(cmd, 0, '', '')
        with mock.patch('subprocess.run', fake):
            datasets.upload_kaggle('/tmp/x', 'a-study', {'KAGGLE_API_TOKEN': 't', 'KAGGLE_USERNAME': 'u'}, True)
        self.assertEqual(calls, ['create', 'version'])

    def test_other_errors_still_fail(self):
        import subprocess, datasets
        from unittest import mock
        calls = []
        def fake(cmd, **kw):
            calls.append(cmd[2])
            return subprocess.CompletedProcess(cmd, 1, '', '401 Unauthorized')
        with mock.patch('subprocess.run', fake):
            with self.assertRaises(subprocess.CalledProcessError):
                datasets.upload_kaggle('/tmp/x', 'a-study', {'KAGGLE_API_TOKEN': 't', 'KAGGLE_USERNAME': 'u'}, True)
        self.assertEqual(calls, ['create'])


class HeadlineAndWordsTest(unittest.TestCase):
    """Founder, Dec 31, 2026: a vague hedge is not a card headline; new text says blockchain, not record."""

    def _post(self, text, alt):
        import types
        part = {'text': text, 'images': [{'alt': alt}]}
        return types.SimpleNamespace(scheduled=dt.datetime(2027, 1, 5, tzinfo=dt.timezone.utc), kind='study', platforms=['x'],
                                     parts=lambda platform: [part])

    def test_vague_headline_and_record_word_warn(self):
        import check
        w = check.headline_and_words(self._post("The record shows amounts.", 'Picture card from The Economic Node. A few extra bitcoin amounts sat on round dollar figures. x'))
        self.assertEqual(len(w), 2)

    def test_figure_headline_and_blockchain_pass(self):
        import check
        w = check.headline_and_words(self._post('The blockchain shows amounts.', 'Picture card from The Economic Node. About 3 in 100 amounts sat on round figures. x'))
        self.assertEqual(w, [])

    def test_vague_picture_card_title_warns_even_with_a_dollar_figure(self):
        import postcards
        c = {'id': 'x', 'picture': 'bars', 'title': 'A few extra bitcoin amounts sat on round dollar figures, like $50'}
        self.assertTrue(any('vague hedge' in e for e in postcards.vague_title(c)))
        self.assertEqual(postcards.vague_title({'id': 'y', 'picture': 'bars', 'title': 'About 3 in 100 amounts sat on round figures'}), [])


if __name__ == '__main__':
    unittest.main()


def test_shared_links_keeps_only_public_youtube():
    """A study page links a narrated video only when YouTube says it is public (founder, Dec 29, 2026)."""
    import shared_links as sl
    res = {'a-narrated': {'youtube': 'https://youtube.com/watch?v=pub', 'x': 'https://x.com/1'},
           'b-narrated': {'youtube': 'https://youtube.com/watch?v=priv'}}
    kept, dropped = sl.keep_public(res, is_public=lambda u: u.endswith('pub'))
    assert kept == {'a-narrated': {'youtube': 'https://youtube.com/watch?v=pub', 'x': 'https://x.com/1'}}
    assert dropped == 1


def test_shared_links_drop_takes_the_date_too():
    import shared_links as sl
    res = {'b-narrated': {'youtube': 'https://youtube.com/watch?v=priv', 'youtube_at': '2026-12-20', 'x': 'https://x.com/2'}}
    kept, dropped = sl.keep_public(res, is_public=lambda u: False)
    assert kept == {'b-narrated': {'x': 'https://x.com/2'}} and dropped == 1


def test_watch_line_skips_a_video_older_than_the_latest_correction():
    """build.shared_line links a narrated video only if it went out on or after the study's latest correction."""
    sys.path.insert(0, os.path.join(HERE, '..', '..'))
    import build
    slug = 'which-currencies-do-bitcoin-amounts-round-to'   # corrected December 28, 2026
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'shared.json')
        for day, want in (('2026-12-23', False), ('2026-12-28', False), ('2026-12-30', True)):
            json.dump({f'2026-12-19-{slug}-narrated-v2': {'youtube': 'https://www.youtube.com/watch?v=x', 'youtube_at': day}},
                      open(p, 'w'))
            with mock.patch.dict(os.environ, {'SHARED_FILE': p}):
                assert ('youtube.com/watch?v=x' in build.shared_line(slug)) is want


class YouTubeNumbers(unittest.TestCase):
    """Weekly YouTube numbers (founder, Dec 29, 2026): yt_stats.py inside metrics.py's report."""

    def setUp(self):
        import yt_stats
        self.yt = yt_stats
        self.rec = {'post': '2026-12-22-s-short-finding', 'platform': 'youtube', 'ids': ['vid1'],
                    'urls': ['https://www.youtube.com/watch?v=vid1'], 'labels': {}, 'kind': 'video',
                    'scheduled': dt.datetime(2026, 12, 22, 15, tzinfo=dt.timezone.utc)}

    def fake_get(self, fail=()):
        def get(url, params, tok):
            m = params.get('metrics', '')
            if any(f in m for f in fail):
                raise RuntimeError('400')
            if url == self.yt.DATA:
                return {'items': [{'id': 'vid1', 'statistics': {'viewCount': '40', 'likeCount': '2'},
                                   'contentDetails': {'duration': 'PT40S'}}]}
            if 'averageViewDuration' in m:
                return {'columnHeaders': [{'name': n} for n in ('video', 'views', 'averageViewDuration', 'averageViewPercentage')],
                        'rows': [['vid1', 38, 12, 30.0]]}
            if 'videoThumbnailImpressions' in m:
                return {'columnHeaders': [{'name': n} for n in ('video', 'videoThumbnailImpressions', 'videoThumbnailImpressionsClickRate')],
                        'rows': [['vid1', 900, 4.2]]}
            if m == 'audienceWatchRatio':
                return {'columnHeaders': [{'name': 'elapsedVideoTimeRatio'}, {'name': 'audienceWatchRatio'}],
                        'rows': [[0.1, 1.1], [0.25, 0.7], [0.4, 0.45], [0.5, 0.4], [0.75, 0.2], [1.0, 0.1]]}
            return {'columnHeaders': [{'name': 'insightTrafficSourceType'}, {'name': 'views'}],
                    'rows': [['SHORTS', 30], ['YT_SEARCH', 8]]}
        return get

    def test_length_and_curve_helpers(self):
        self.assertEqual(self.yt.seconds('PT1M5S'), 65)
        self.assertEqual(self.yt.seconds(''), 0)
        curve = [(0.1, 1.1), (0.25, 0.7), (0.4, 0.45), (1.0, 0.1)]
        self.assertEqual(self.yt.at_points(curve)[0.5], 0.45)
        self.assertEqual(self.yt.half_left(curve), 0.4)
        self.assertIsNone(self.yt.half_left([(0.5, 0.9)]))

    def test_collect_and_section(self):
        extra = self.yt.collect([self.rec], get=self.fake_get(), token='t', today=dt.date(2026, 12, 29))
        y = self.rec['yt']
        self.assertEqual((y['views'], y['length_s'], y['impressions'], y['half_left_at']), (38, 40, 900, 0.4))
        self.assertEqual(extra['sources'][0], ('Shorts feed', 30))
        text = '\n'.join(self.yt.section([self.rec], extra))
        self.assertIn('| 40 s | 38 | 12 s | 30% | 70% | 40% | 20% | 10% | 40% (16 s) | 900 | 4% |', text)
        self.assertIn('| Shorts feed | 30 | 79% |', text)

    def test_missing_parts_do_not_fail(self):
        extra = self.yt.collect([self.rec], get=self.fake_get(fail=('videoThumbnailImpressions', 'audienceWatchRatio')),
                                token='t', today=dt.date(2026, 12, 29))
        self.assertNotIn('impressions', self.rec['yt'])
        self.assertEqual(len(extra['notes']), 2)
        self.assertIn('YouTube Studio', extra['notes'][0])

    def test_not_connected_says_so(self):
        self.assertFalse(self.yt.configured({}))
        self.assertIn('Not connected', '\n'.join(self.yt.section([], None, connected=False)))
        import metrics
        text = metrics.report([], '2026-12-29', None, None)
        self.assertIn('Not connected', text)

    def test_a_failed_read_keeps_its_note(self):
        text = '\n'.join(self.yt.section([self.rec], {'sources': [], 'notes': ['YouTube could not be read this week (X).']}))
        self.assertIn('could not be read', text)
        def boom(url, params, tok):
            raise RuntimeError('403')
        extra = self.yt.collect([self.rec], get=boom, token='t', today=dt.date(2026, 12, 29))
        self.assertTrue(extra['notes'])
