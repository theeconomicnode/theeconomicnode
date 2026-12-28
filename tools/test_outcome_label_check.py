import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outcome_label_check as ol


def study(**kw):
    d = tempfile.mkdtemp(); sj = {'date': '2026-12-28', 'finding_type': 'confirmed', 'outcome': 'Held'}; sj.update(kw)
    json.dump(sj, open(os.path.join(d, 'study.json'), 'w')); return d


def lv(d): return [l for l, _ in ol.check_study(d)]


class Labels(unittest.TestCase):
    def test_confirmed_with_a_failed_test_fails(self):
        self.assertEqual(lv(study(preset_tests=[{'id': 'T2', 'met': True}, {'id': 'T3', 'met': False}])), ['FAIL'])

    def test_confirmed_with_all_met_passes(self):
        self.assertEqual(lv(study(preset_tests=[{'id': 'T2', 'met': True}])), [])

    def test_narrower_must_name_the_unmet_test(self):
        pt = [{'id': 'T2', 'met': True}, {'id': 'T3', 'met': False}]
        self.assertEqual(lv(study(finding_type='confirmed-narrower', preset_tests=pt)), ['FAIL'])
        self.assertEqual(lv(study(finding_type='confirmed-narrower', preset_tests=pt, outcome='T2 held; T3 failed')), [])

    def test_no_declaration_fails_new_warns_old(self):
        self.assertEqual(lv(study()), ['FAIL'])
        self.assertEqual(lv(study(date='2026-12-10')), ['WARN'])

    def test_other_labels_are_not_read(self):
        self.assertEqual(lv(study(finding_type='supported')), [])


if __name__ == '__main__':
    unittest.main()
