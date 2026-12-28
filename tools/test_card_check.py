import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import card_check as cc


def study(date='2026-12-28'):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'cards')); os.makedirs(os.path.join(d, 'outputs'))
    json.dump({'date': date, 'title': 'T', 'discovery': {'sentence': 'S'}}, open(os.path.join(d, 'study.json'), 'w'))
    open(os.path.join(d, 'outputs', 'a.svg'), 'w').write('<svg>1</svg>')
    open(os.path.join(d, 'cards', 'a.png'), 'wb').write(b'png')
    return d


class Cards(unittest.TestCase):
    def test_no_record_fails_for_new_and_warns_for_old(self):
        self.assertEqual([l for l, _ in cc.check_study(study())], ['FAIL'])
        self.assertEqual([l for l, _ in cc.check_study(study('2026-12-10'))], ['WARN'])

    def test_stamped_card_passes_until_its_source_changes(self):
        d = study(); cc.stamp(d)
        self.assertEqual(cc.check_study(d), [])
        open(os.path.join(d, 'outputs', 'a.svg'), 'w').write('<svg>2</svg>')
        self.assertTrue(any('stale' in m for _, m in cc.check_study(d)))

    def test_repo_prints_no_none_link(self):
        self.assertEqual(cc.none_links(), [])


if __name__ == '__main__':
    unittest.main()
