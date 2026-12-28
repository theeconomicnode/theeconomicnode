import os, sys, tempfile, json, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_fix_check as rf


def study(response, page_text, date='2026-12-28'):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'reviews'))
    json.dump({'date': date, 'title': 'T'}, open(os.path.join(d, 'study.json'), 'w'))
    open(os.path.join(d, 'reviews', 'responses.md'), 'w').write(response)
    open(os.path.join(d, 'index.html'), 'w').write(f'<html><body><p>{page_text}</p></body></html>')
    return d


class Fixed(unittest.TestCase):
    def test_removed_wording_still_on_page_fails(self):
        d = study('| 1 | Fixed. "just as often round in bitcoin" removed everywhere. |', 'Small coins were just as often round in bitcoin.')
        self.assertEqual([l for l, _ in rf.check_study(d, d)], ['FAIL'])

    def test_removed_wording_gone_passes(self):
        d = study('| 1 | Fixed. "just as often round in bitcoin" removed everywhere. |', 'Small coins led on fine steps.')
        self.assertEqual(rf.check_study(d, d), [])

    def test_kept_or_described_quotes_are_not_read(self):
        d = study('| 2 | The reviewer wrote "just as often round in bitcoin". Kept as written. |', 'Small coins were just as often round in bitcoin.')
        self.assertEqual(rf.check_study(d, d), [])

    def test_verb_first_response_is_read(self):
        d = study('| 1 | Removed "just as often round in bitcoin" from the caption. |', 'Small coins were just as often round in bitcoin.')
        self.assertEqual([l for l, _ in rf.check_study(d, d)], ['FAIL'])

    def test_old_study_warns(self):
        d = study('| 1 | Fixed. "just as often round in bitcoin" removed. |', 'just as often round in bitcoin', '2026-12-10')
        self.assertEqual([l for l, _ in rf.check_study(d, d)], ['WARN'])


if __name__ == '__main__':
    unittest.main()
