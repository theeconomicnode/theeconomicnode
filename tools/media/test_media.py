"""Offline tests for the narration tools. Run: python3 -m unittest discover -s tools/media -p 'test_*.py'"""
import json, os, sys, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import narration as N  # noqa: E402
import make_media as M  # noqa: E402

PAGE = '''<!DOCTYPE html><html><head><title>t</title></head><body><nav><a>Menu</a></nav><main>
<h1>A study title</h1><p class="lede">The lede, with a <a href="/x/">link</a>.</p>
<h2>Findings</h2><p>First sentence. Second sentence with 0.5% and e.g. an example.</p>
<ul><li>Item one;</li><li>Item two<ul><li>Nested item.</li></ul></li></ul>
<pre><code>sha256sum protocol.md</code></pre><table><tr><td>cell</td></tr></table>
<div data-audio="skip"><p>Skipped paragraph.</p></div><section class="pubmeta"><h2>About</h2><p>Template text.</p></section>
</main><footer><p>Footer.</p></footer></body></html>'''


class Extraction(unittest.TestCase):
    def test_reads_article_text_in_order_and_skips_non_prose(self):
        blocks = N.extract(PAGE)
        self.assertEqual(blocks, [('title', 'A study title'), ('para', 'The lede, with a link.'), ('heading', 'Findings'),
                                  ('para', 'First sentence. Second sentence with 0.5% and e.g. an example.'),
                                  ('para', 'Item one;'), ('para', 'Item two'), ('para', 'Nested item.')])

    def test_sentences(self):
        self.assertEqual(N.split_sentences('One is 0.5% here, e.g. two. Three? "Four."'),
                         ['One is 0.5% here, e.g. two.', 'Three?', '"Four."'])

    def test_speak_changes_pronunciation_only(self):
        self.assertEqual(N.speak('Fees in sat/vB rose 2016–2020, e.g. at #3 (SHA-256).'),
                         'Fees in sats per virtual byte rose 2016 to 2020, for example, at number 3 (S H A 256).')


class Script(unittest.TestCase):
    def src(self, root, body):
        os.makedirs(os.path.join(root, 'studies', 's'))
        open(os.path.join(root, 'studies', 's', 'index.html'), 'w').write(body)
        return {'id': 's-v1.0', 'slug': 's', 'kind': 'study', 'title': 'T', 'description': 'D', 'date': '2027-01-14',
                'version': '1.0', 'path': '/research/s/', 'file': 'studies/s/index.html', 'study_dir': 'studies/s'}

    def test_disclosure_opens_and_closes_and_text_is_verbatim(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            b = N.script(self.src(root, PAGE))
        self.assertIn('AI-generated voice', b[0]['text'])
        self.assertIn('AI-generated voice', b[-1]['text'])
        self.assertIn('frozen protocol', b[-1]['text'])
        self.assertEqual(b[1], {'kind': 'title', 'text': 'A study title'})
        page_text = ' '.join(t for _, t in N.extract(PAGE))
        for x in b[2:-1]:
            self.assertIn(x['text'], page_text)

    def test_refuses_a_page_with_an_address_or_peer_review_claim(self):
        bad = PAGE.replace('First sentence.', 'This was peer reviewed.')
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            with self.assertRaises(SystemExit):
                N.script(self.src(root, bad))

    TOP = '''<html><body><main><h1>A study title</h1>
<section><h2>The finding in one sentence</h2><p>The finding.</p></section>
<section><h2>In 30 seconds</h2><ul><li>Point one.</li><li>Point two.</li></ul></section>
<h2>What we measured</h2><p>Long method text.</p><h3>A sub-question</h3><p>More.</p>
<h2>What it means</h2><p>The meaning.</p><h2>What we can't tell</h2><p>Caveats.</p>
<h2>Questions</h2><h3>Why?</h3><p>Because.</p></main></body></html>'''

    def test_video_top_cut_accepts_the_renamed_what_this_means_section(self):
        page = self.TOP.replace('<h2>What it means</h2>', '<h2>What this means for you</h2>')
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            top = N.script(self.src(root, page), 'top')
        self.assertEqual([b['text'] for b in top[-3:-1]], ['What this means for you', 'The meaning.'])

    def test_video_reads_only_the_page_top_and_podcast_the_whole_article(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            src = self.src(root, self.TOP)
            full, top = N.script(src), N.script(src, 'top')
        self.assertEqual([b['text'] for b in top[1:-1]],
                         ['A study title', 'The finding in one sentence', 'The finding.', 'In 30 seconds', 'Point one.',
                          'Point two.', 'What it means', 'The meaning.'])
        self.assertIn('AI-generated voice', top[0]['text']); self.assertIn('AI-generated voice', top[-1]['text'])
        self.assertIn('Caveats.', [b['text'] for b in full])
        self.assertIn({'kind': 'heading', 'text': 'A sub-question'}, full)   # h3 still read as a heading in the podcast

    HOOKED = TOP.replace('<h2>The finding in one sentence</h2>', '<p>When a plane has fewer seats, tickets cost more.</p><h2>The finding in one sentence</h2>') \
        .replace('<li>Point two.</li>', "<li>What it doesn't show: who chose it.</li>")

    def test_a_published_hook_gives_the_short_video_and_a_podcast_cold_open(self):
        # video/audio audit Dec 20, 2026: comparison first, no spoken notice first, a 3-sentence video, a cold-open podcast
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            src = self.src(root, self.HOOKED)
            json.dump({'hook': 'When a plane has fewer seats, tickets cost more.'}, open(os.path.join(root, 'studies', 's', 'study.json'), 'w'))
            full, short = N.script(src), N.script(src, 'top')
        self.assertEqual([b['text'] for b in short[:-1]], ['When a plane has fewer seats, tickets cost more.', 'The finding.',
                                                           "What it doesn't show: who chose it."])
        self.assertEqual([b['kind'] for b in short], ['para', 'para', 'para', 'outro'])
        self.assertIn('AI-generated voice', short[-1]['text'])
        self.assertEqual([b['text'] for b in full[:2]], ['When a plane has fewer seats, tickets cost more.', 'The finding.'])
        self.assertEqual(full[2]['kind'], 'intro')

    def test_a_hook_that_is_not_on_the_page_is_ignored(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            src = self.src(root, self.TOP)
            json.dump({'hook': 'Not on the page.'}, open(os.path.join(root, 'studies', 's', 'study.json'), 'w'))
            self.assertEqual(N.script(src)[0]['kind'], 'intro')
            self.assertIn('AI-generated voice', N.script(src, 'top')[0]['text'])

    def test_year_ranges_are_spoken_in_full_and_ear_trips_are_flagged(self):
        self.assertEqual(N.speak('In 2014–19 and 2023–25.'), 'In 2014 to 2019 and 2023 to 2025.')
        w = N.audio_warnings([{'kind': 'para', 'text': 'It was round beyond chance.'}])
        self.assertTrue(any('beyond chance' in x for x in w))

    def test_video_falls_back_to_the_full_text_without_a_page_top(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root):
            src = self.src(root, PAGE)
            self.assertEqual(N.script(src, 'top'), N.script(src))

    def test_old_full_length_video_is_stale(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(N, 'ROOT', root), \
                mock.patch.object(N, 'MEDIA', os.path.join(root, 'media')):
            src = self.src(root, self.TOP)
            import tts
            ep = {'script_sha256': N.script_sha(N.script(src)), 'voice': {'voice': tts.VOICE},
                  'assets': {'audio.mp3': {}, 'video.mp4': {}}}
            os.makedirs(os.path.join(root, 'media', src['id']))
            f = os.path.join(root, 'media', src['id'], 'episode.json')
            json.dump(ep, open(f, 'w'))
            self.assertEqual(N.state(src), 'stale')
            ep['video'] = {'script_sha256': N.script_sha(N.script(src, 'top'))}
            json.dump(ep, open(f, 'w'))
            self.assertEqual(N.state(src), 'current')

    def test_methods_notes_are_not_narrated(self):
        ids = [s['id'] for s in N.sources()]
        self.assertNotIn('why-we-timestamp-protocols', ids)


class Subtitles(unittest.TestCase):
    def test_chunks_fit_two_lines_and_cover_the_sentence_time(self):
        s = 'word ' * 60
        cues = M.chunk_cues([(1.0, 21.0, s.strip())])
        self.assertTrue(all(len(t) <= M.CAPTION_CHARS for _, _, t in cues))
        self.assertAlmostEqual(cues[0][0], 1.0); self.assertAlmostEqual(cues[-1][1], 21.0, places=2)
        self.assertEqual(' '.join(t for _, _, t in cues), s.strip())

    def test_no_one_word_tail(self):
        cues = M.chunk_cues([(0, 10, 'Apart from this introduction and a closing note, what follows is the published text, without additions.')])
        self.assertTrue(min(len(t) for _, _, t in cues) > 30)

    def test_vtt_and_srt(self):
        self.assertEqual(M.vtt([(0, 1.5, 'Hi.')]), 'WEBVTT\n\n00:00:00.000 --> 00:00:01.500\nHi.\n\n')
        self.assertEqual(M.srt([(61, 62, 'Hi.')]), '1\n00:01:01,000 --> 00:01:02,000\nHi.\n\n')

    def test_chapters_need_three_of_ten_seconds(self):
        marks = [(0, 'intro', ''), (20, 'heading', 'A'), (25, 'heading', 'B'), (60, 'heading', 'C'), (100, 'outro', '')]
        self.assertEqual([c['title'] for c in M.chapters(marks, 120)], ['Introduction', 'A', 'C', 'About this narration'])
        self.assertEqual(len(M.chapters(marks[:2], 30)), 1)


class ShortsLayout(unittest.TestCase):
    def test_captions_sit_in_their_own_band_below_the_words_and_chart(self):
        # Founder, Dec 26, 2026: a burned-in caption covered a chart's source line. Two caption lines (58 px type, an
        # 18 px box edge) must fit between the content area and the caption's bottom edge.
        import shorts
        caption_top = shorts.H - shorts.CAPTION_MARGIN_V - (2 * 58 * 1.25 + 2 * 18)
        self.assertLessEqual(shorts.CONTENT_BOTTOM, caption_top)
        self.assertIn(f',{shorts.CAPTION_MARGIN_V},1', shorts.ass([(0, 1, 'x')]))

    def test_pacing_check_flags_a_picture_that_stays_unchanged_over_ten_seconds(self):
        # Dec 28, 2026: no static talking or static card for 10+ seconds (a warning, not a block; today's one-frame Shorts all trip it).
        import shorts
        long_sc = {'lines': [('word ' * 30, None)], 'outro': shorts.OUTRO}
        short_sc = {'lines': [('three short words', None)], 'outro': shorts.OUTRO}
        self.assertTrue(any('line 1' in w for w in shorts.pacing_warnings(long_sc)))
        self.assertEqual(shorts.pacing_warnings(short_sc), [])
        # Dec 29, 2026: the picture changes with every spoken line, so several short lines no longer trip the check.
        many = {'lines': [('six short words on this line', None)] * 5, 'outro': shorts.OUTRO_HOOK}
        self.assertEqual([w for w in shorts.pacing_warnings(many) if w.startswith('line')], [])

    def test_each_line_gets_its_own_picture_and_a_focus_box_dims_the_rest(self):
        import shorts
        sj = {'slug': 'x', 'title': 'A title'}
        sc = {'heading': 'The finding', 'lines': [('First line.', None), ('Second line, a little longer.', None)],
              'chart': None, 'opens_plain': True, 'focus': [[], [0.5, 0.1, 0.9, 0.8]]}
        a, b = shorts.frame(sj, '.', sc, step=0), shorts.frame(sj, '.', sc, step=1)
        self.assertIn('First line.', a)
        self.assertNotIn('Second line', a)
        self.assertIn('Second line, a little longer.', b)
        self.assertEqual(a.count('min-height:'), b.count('min-height:'))   # same reserved height, so the chart does not jump
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'outputs'))
            open(os.path.join(d, 'outputs', 'c.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 400"></svg>')
            sc['chart'] = {'file': 'c.svg'}
            self.assertEqual(shorts.picture_ratio(os.path.join(d, 'outputs', 'c.svg')), 0.25)
            self.assertNotIn('rgba(255,255,255,.72)', shorts.frame(sj, d, sc, step=0))
            doc = shorts.frame(sj, d, sc, step=1)
            self.assertIn('left:50.00%', doc)
            # A tall chart is held above the caption band: its drawn height never passes the room left under the words.
            import re
            hgt = int(re.search(r'position:relative;width:\d+px;height:(\d+)px;line-height:0', doc).group(1))
            self.assertLess(260 + hgt, shorts.CONTENT_BOTTOM)

    def test_every_chart_frame_carries_the_article_link_and_the_limits_short_has_a_chart(self):
        import shorts
        sj = {'slug': 'would-new-bitcoin-signatures-cost-more-than-small-coins-hold', 'title': 'T'}
        sc = {'heading': 'The limits', 'lines': [('One limit.', None)], 'chart': {'file': 'c.svg'}, 'opens_plain': False, 'focus': []}
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'outputs')); open(os.path.join(d, 'outputs', 'c.svg'), 'w').write('<svg/>')
            doc = shorts.frame(sj, d, sc, step=0)
        self.assertIn('theeconomicnode.com/', doc)
        self.assertIn('c.svg', doc)

    def test_the_chart_follows_the_words_and_stops_at_the_content_band(self):
        import shorts
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'outputs')); open(os.path.join(d, 'outputs', 'c.svg'), 'w').write('<svg/>')
            doc = shorts.frame({'title': 'T', 'slug': 's'}, d, {'chart': {'file': 'c.svg'}, 'lines': [('x', None)], 'heading': 'The finding'})
        self.assertIn(f'bottom:{shorts.H - shorts.CONTENT_BOTTOM}px', doc)
        self.assertIn('max-height:100%', doc)
        self.assertNotIn('top:640px;width:1000px', doc)


class Feed(unittest.TestCase):
    def test_feed_parses_and_discloses(self):
        sys.path.insert(0, os.path.join(N.ROOT))
        import importlib, xml.etree.ElementTree as ET
        build = importlib.import_module('build')
        ep = {'id': 'x', 'kind': 'methods-note', 'title': 'A & B', 'description': 'Desc.', 'source': '/methods/notes/x/',
              'date': '2026-12-09', 'duration_s': 361.2, 'release': 'media-x-12345678',
              'assets': {'audio.mp3': {'bytes': 123, 'sha256': '0' * 64}}, 'chapters': [[0, 'Introduction'], [30, 'A'], [90, 'B']]}
        with mock.patch.object(build, 'EPISODES', [ep]):
            xml = build.podcast_feed()
        ch = ET.fromstring(xml).find('channel')
        self.assertIn('AI-generated voice', ch.findtext('description'))
        it = ch.find('item')
        self.assertEqual(it.find('enclosure').get('length'), '123')
        self.assertTrue(it.find('enclosure').get('url').endswith('/releases/download/media-x-12345678/audio.mp3'))
        self.assertIn('AI-generated voice', it.findtext('description'))
        self.assertIn('0:30 A', it.findtext('description'))
        ns = {'itunes': 'http://www.itunes.com/dtds/podcast-1.0.dtd'}
        self.assertEqual(ch.find('itunes:owner/itunes:email', ns).text, build.S['contact_email'])


class ZenodoHold(unittest.TestCase):
    """Zenodo archives every non-draft release while its GitHub switch is On, so media drafts wait until it is Off."""
    def _publish(self, switch):
        ep = {'id': 'x', 'release': 'media-x-1', 'assets': {'audio.mp3': {'bytes': 3, 'sha256': 'a'}}}
        rel = {'id': 7, 'draft': True, 'assets': [{'name': 'audio.mp3', 'size': 3}]}
        with tempfile.TemporaryDirectory() as d:
            sw = os.path.join(d, 'zenodo-github.json')
            if switch: json.dump({'repository_switch': switch}, open(sw, 'w'))
            with mock.patch.object(M, 'ZENODO_SWITCH', sw), mock.patch.object(M, 'MEDIA', d), \
                    mock.patch.object(M, 'LIVE', os.path.join(d, 'live.json')), \
                    mock.patch.object(M, 'episodes', return_value=[ep]), \
                    mock.patch.object(M, 'find_release', return_value=rel), mock.patch.object(M, 'gh') as gh:
                M.publish()
                return gh.call_args_list, json.load(open(os.path.join(d, 'live.json')))

    def test_drafts_wait_while_switch_on_or_unknown(self):
        for switch in ('on', None):
            calls, live = self._publish(switch)
            self.assertEqual(calls, []); self.assertEqual(live, [])

    def test_drafts_publish_once_switch_off(self):
        calls, live = self._publish('off')
        self.assertEqual(calls[0].args[0], 'PATCH'); self.assertEqual(live, ['x'])

    def test_an_unreadable_github_stops_the_deploy(self):
        """Dec 29, 2026: one cut-off answer took the podcast page and feed down for seven minutes."""
        import http.client, io
        ok = lambda: io.BytesIO(b'[]')
        cut = mock.Mock(read=mock.Mock(side_effect=http.client.IncompleteRead(b'x', 5)))
        cut.__enter__ = lambda s: cut; cut.__exit__ = lambda s, *a: False
        boom = lambda code, says=b'no': M.urllib.error.HTTPError('u', code, 'm', {}, io.BytesIO(says))
        with mock.patch.dict(os.environ, {'GITHUB_TOKEN': 't'}), mock.patch.object(M.time, 'sleep') as nap:
            for first in (cut, boom(502), boom(403, b'secondary rate limit'), M.urllib.error.URLError('down')):
                with mock.patch.object(M.urllib.request, 'urlopen', side_effect=[first, ok()]):
                    self.assertEqual(M.gh('GET', '/x'), [])
            for method, err, calls in (('GET', boom(502), 4), ('GET', boom(403), 1), ('POST', boom(502), 1)):
                with mock.patch.object(M.urllib.request, 'urlopen', side_effect=[err] * 4) as u, self.assertRaises(SystemExit):
                    M.gh(method, '/x')
                self.assertEqual(u.call_count, calls)
            with mock.patch.object(M.urllib.request, 'urlopen', side_effect=boom(404)):
                self.assertIsNone(M.gh('GET', '/x'))
        with open(os.path.join(M.ROOT, '.github', 'workflows', 'pages.yml'), encoding='utf-8') as f:
            self.assertNotIn("echo '[]'", f.read())

    def test_committed_switch_is_valid(self):
        self.assertIn(json.load(open(M.ZENODO_SWITCH))['repository_switch'], ('on', 'off'))


class ReleaseTiming(unittest.TestCase):
    """Dec 21, 2026: a release pull request narrates its new page once the study is signed; held pages are never narrated."""
    def test_hold_file_is_valid_and_skips_pending(self):
        self.assertIsInstance(M.held(), dict)
        src = {'id': 'a-v1', 'slug': 'a', 'file': 'studies/a/index.html'}
        with mock.patch.object(M, 'held', return_value={'a': 'why'}), mock.patch.object(M.N, 'sources', return_value=[src]), \
                mock.patch.object(M.N, 'state', return_value='missing') as st:
            self.assertEqual(M.pending(), []); st.assert_not_called()

    def test_changed_only_new_page_needs_signature(self):
        import subprocess
        with tempfile.TemporaryDirectory() as d:
            run = lambda *a: subprocess.run(a, cwd=d, check=True, capture_output=True)
            run('git', 'init', '-q', '-b', 'main'); run('git', 'config', 'user.email', 'a@b'); run('git', 'config', 'user.name', 'a')
            run('git', 'commit', '-q', '--allow-empty', '-m', 'base'); run('git', 'checkout', '-q', '-b', 'rel')
            os.makedirs(os.path.join(d, 'studies', 'new'))
            open(os.path.join(d, 'studies', 'new', 'index.html'), 'w').write('x')
            run('git', 'add', '.'); run('git', 'commit', '-q', '-m', 'page')
            src = {'id': 'new-v1', 'slug': 'new', 'file': 'studies/new/index.html', 'study_dir': 'studies/new'}
            with mock.patch.object(M, 'ROOT', d):
                self.assertEqual(M.changed_only([('missing', src)], 'main'), [])          # unsigned: text not final
                open(os.path.join(d, 'studies', 'new', 'SHA256SUMS.sig'), 'w').write('s')
                run('git', 'add', '.'); run('git', 'commit', '-q', '-m', 'sign')
                self.assertEqual(M.changed_only([('missing', src)], 'main'), [('missing', src)])

    def test_ready_reports_held_missing_and_current(self):
        src = {'id': 'a-v1', 'slug': 'a'}
        ep = {'release': 'media-a', 'assets': {'audio.mp3': {'bytes': 3}}}
        with mock.patch.object(M.N, 'sources', return_value=[src]), mock.patch.object(M.N, 'episode', return_value=ep):
            with mock.patch.object(M, 'held', return_value={'a': 'w'}): self.assertFalse(M.ready(['a']))
            with mock.patch.object(M, 'held', return_value={}), mock.patch.object(M.N, 'state', return_value='stale'):
                self.assertFalse(M.ready(['a']))
            with mock.patch.object(M, 'held', return_value={}), mock.patch.object(M.N, 'state', return_value='current'):
                with mock.patch.object(M, 'find_release', return_value=None): self.assertFalse(M.ready(['a']))
                rel = {'draft': True, 'assets': [{'name': 'audio.mp3', 'size': 3}]}
                with mock.patch.object(M, 'find_release', return_value=rel): self.assertTrue(M.ready(['a']))


if __name__ == '__main__':
    unittest.main()
