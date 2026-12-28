import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claim_check as cc


def study(**kw):
    d = tempfile.mkdtemp()
    sj = {'date': '2026-12-28', 'findings': [{'text': 'In 2025, 3.9% were round in dollars and 5.6% in bitcoin.'}], 'reviews': [{'file': 'reviews/r.md'}]}
    sj.update(kw)
    json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
    return d


def fails(d): return [m for l, m in cc.check_study(d) if l == 'FAIL']


class Claims(unittest.TestCase):
    def test_tie_phrase_fails_without_a_recorded_test(self):
        d = study(finding_sentence='Small coins were just as often round in bitcoin.')
        self.assertTrue(any('claims a tie' in m for m in fails(d)))
        d = study(finding_sentence='Small coins were just as often round in bitcoin.', recorded_ties=[{'phrase': 'just as often', 'test': 'T3'}])
        self.assertFalse(any('claims a tie' in m for m in fails(d)))

    def test_ratio_is_not_a_tie(self):
        self.assertFalse(any('claims a tie' in m for m in fails(study(finding_sentence='Big coins were spent 39 times as often as small ones.'))))

    def test_figure_must_be_in_the_record(self):
        self.assertFalse(any('figure' in m for m in fails(study(finding_sentence='3.9% were round in dollars.'))))
        self.assertTrue(any('figure 17.1' in m for m in fails(study(finding_sentence='17.1% were round in dollars.'))))

    def test_csv_commas_do_not_glue_cells(self):
        d = study(finding_sentence='12 of them.')
        os.makedirs(os.path.join(d, 'outputs')); open(os.path.join(d, 'outputs', 'tests.csv'), 'w').write('a,b\n0.5,12\n')
        self.assertFalse(any('figure 12' in m for m in fails(d)))
        d = study(finding_sentence='1,234 coins and 234 more.', findings=[])
        os.makedirs(os.path.join(d, 'outputs')); open(os.path.join(d, 'outputs', 'tests.csv'), 'w').write('n\n1,234\n')
        self.assertFalse(any('figure 1234' in m for m in fails(d)))

    def test_small_percentages_are_checked(self):
        self.assertTrue(any('figure 4.1' in m for m in fails(study(finding_sentence='4.1% were round in dollars.'))))

    def test_changed_finding_after_stamp_fails(self):
        d = study(finding_sentence='3.9% were round in dollars.')
        sj = json.load(open(os.path.join(d, 'study.json')))
        sj['reviews'][0]['finding_sha256'] = cc.finding_hash(sj)
        json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
        self.assertFalse(fails(d))
        sj['finding_sentence'] = '5.6% were round in bitcoin.'
        json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
        self.assertTrue(any('changed since' in m for m in fails(d)))

    def test_new_study_needs_a_stamp(self):
        self.assertTrue(any('finding_sha256' in m for m in fails(study(finding_sentence='3.9% were round.'))))

    def test_old_study_without_stamp_only_warns(self):
        d = study(date='2026-12-10', finding_sentence='Small coins were just as often round in bitcoin.')
        self.assertFalse(fails(d))


if __name__ == '__main__':
    unittest.main()
