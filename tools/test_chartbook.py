"""Tests for tools/chartbook.py: monthly chartbook editions and the public release calendar."""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chartbook as CB


def study(root, slug, version, title='T', snap=None):
    d = os.path.join(root, 'studies', slug); os.makedirs(os.path.join(d, 'outputs'), exist_ok=True)
    json.dump({'title': title, 'version': version, 'reader_question': 'Q?', 'period': '2014 to 2025; base 2013 (x; y)',
               'key_chart': {'file': 'k.svg', 'caption': 'cap', 'alt': 'a long enough alt text here'}}, open(os.path.join(d, 'study.json'), 'w'))
    if snap:
        v, date = snap
        o = os.path.join(root, 'versions', slug, v); os.makedirs(os.path.join(o, 'outputs'), exist_ok=True)
        open(os.path.join(o, 'outputs', 'k.svg'), 'w').write('<svg/>')
        json.dump({'title': title + ' old', 'version': v, 'key_chart': {'file': 'k.svg', 'caption': 'old'}}, open(os.path.join(o, 'study.json'), 'w'))
        json.dump({'slug': slug, 'version': v, 'snapshot_date': date}, open(os.path.join(o, 'SNAPSHOT.json'), 'w'))


class Editions(unittest.TestCase):
    def test_ids(self):
        self.assertEqual(CB.edition_ids(dt.date(2026, 12, 15)), [])
        self.assertEqual([i[0] for i in CB.edition_ids(dt.date(2026, 12, 31))], ['2026-12'])
        self.assertEqual(CB.edition_ids(dt.date(2026, 12, 19))[0][2], dt.date(2026, 12, 19))   # live: grows daily
        self.assertEqual(CB.edition_ids(dt.date(2027, 1, 20))[0][2], dt.date(2026, 12, 31))    # then final
        ids = CB.edition_ids(dt.date(2027, 2, 1))
        self.assertEqual([i[0] for i in ids], ['2027-01', '2026-12'])
        self.assertEqual(ids[0][2], dt.date(2027, 1, 31))

    def test_every_study_before_this_month_is_in_an_edition(self):
        # Founder, Dec 19, 2026 (release-process audit item 14; PR 590 fixed a December cut-off that left a study out):
        # on any day, every study published before the current month is in the newest edition, and December 2026's
        # live edition also holds every study published so far that month. A study published this month (from
        # January 2027) waits for its month's edition, issued on the 1st of the next month.
        day = dt.date(2026, 12, 16)
        while day <= dt.date(2028, 1, 10):
            ids = CB.edition_ids(day)
            newest_cutoff = ids[0][2]
            month_start = day.replace(day=1)
            covered = day if day <= CB.FIRST[2] else month_start - dt.timedelta(days=1)
            self.assertGreaterEqual(newest_cutoff, covered, day)
            self.assertEqual(len({i[0] for i in ids}), len(ids), day)   # one edition per month
            day += dt.timedelta(days=1)

    def test_cutoff_new_and_versions(self):
        with tempfile.TemporaryDirectory() as root:
            study(root, 'a', '2', snap=('1', '2027-01-10'))
            study(root, 'b', '1')
            reg = {'studies': [{'slug': 'a', 'title': 'A', 'published': True, 'date': '2026-12-10', 'territory': 'X'},
                               {'slug': 'b', 'title': 'B', 'published': True, 'date': '2027-01-20', 'territory': 'X'},
                               {'slug': 'c', 'title': 'C', 'published': False, 'date': '2026-12-11'}]}
            eds = CB.editions(root, reg, dt.date(2027, 3, 2))
            self.assertEqual([e['id'] for e in eds], ['2027-02', '2027-01', '2026-12'])
            dec, jan, feb = eds[2], eds[1], eds[0]
            self.assertEqual([i['slug'] for i in dec['items']], ['a'])
            self.assertEqual(dec['items'][0]['version'], '1')            # replaced on Jan 10, after the Dec 16 cut-off
            self.assertTrue(dec['items'][0]['superseded'])
            self.assertEqual(dec['items'][0]['img'], '/research/a/v1/outputs/k.svg')
            self.assertEqual({i['slug']: i['new'] for i in jan['items']}, {'a': False, 'b': True})
            self.assertEqual({i['slug']: i['version'] for i in feb['items']}, {'a': '2', 'b': '1'})
            self.assertEqual(feb['items'][0]['period'], '2014 to 2025')

    def test_first_clause(self):
        self.assertEqual(CB.first_clause('2010 to 2026 (blocks 0 to 9; 2026 partial)'), '2010 to 2026 (blocks 0 to 9; 2026 partial)')
        self.assertEqual(CB.first_clause('2016–2024 (test); 2025 descriptive'), '2016–2024 (test)')


class Releases(unittest.TestCase):
    def test_only_scheduled_and_upcoming(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, 'distribution'))
            open(os.path.join(root, 'distribution', 'releases.toml'), 'w').write(
                '[[release]]\nslug = "old"\ntitle = "Old"\ndate = 2026-12-10\nstatus = "scheduled"\n\n'
                '[[release]]\nslug = "done"\ntitle = "Done"\ndate = 2026-12-20\nstatus = "released"\n\n'
                '[[release]]\nslug = "next"\ntitle = "Next, with; commas"\ndate = 2026-12-21\nstatus = "scheduled"\nquestion = "Why?"\n\n'
                '[[release]]\nslug = "today"\ntitle = "Today"\ndate = 2026-12-17\nstatus = "scheduled"\n')
            rel = CB.releases(root, dt.date(2026, 12, 17))
            self.assertEqual([r['slug'] for r in rel], ['today', 'next'])
            self.assertEqual(rel[1]['question'], 'Why?')
            cal = CB.ics(rel, 'https://x.org', 'x.org', 'N', '20261217T000000Z')
            self.assertIn('DTSTART;TZID=America/New_York:20261221T090000', cal)
            self.assertIn('SUMMARY:New study: Next\\, with\; commas', cal)
            self.assertTrue(all(len(l.encode()) <= 75 for l in cal.split('\r\n')))
            self.assertIn('<item>', CB.rss(rel, 'https://x.org', 'N', dt.date(2026, 12, 17)))
            extra = [{'slug': 'pr', 'title': 'From a PR', 'date': '2026-12-19', 'status': 'scheduled', 'reader_question': 'RQ?'},
                     {'slug': 'next', 'title': 'Dup', 'date': '2026-12-30', 'status': 'scheduled'}]
            rel = CB.releases(root, dt.date(2026, 12, 17), extra)
            self.assertEqual([r['slug'] for r in rel], ['today', 'pr', 'next'])   # main wins for a slug it books
            self.assertEqual(rel[1]['question'], 'RQ?')


if __name__ == '__main__':
    unittest.main()
