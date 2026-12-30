"""Pass marks for the voice read (tools/reader_sim/voice_marks.py)."""
import contextlib, io, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_marks as vm

def reader(ok=True, sounds='a curious person', another=True):
    return {'sayback_correct': ok, 'sounds_like': sounds, 'would_read_another': another}


def named(rows): return [dict(r, reader=f'R{i}') for i, r in enumerate(rows, 1)]


class VoiceMarks(unittest.TestCase):
    def test_all_four_pass(self):
        voice = named([reader()] * 10 + [reader(ok=False, sounds='a textbook', another=False)] * 2)
        new, old = named([{'wrong_belief': 'no'}] * 12), named([{'wrong_belief': 'yes'}] + [{'wrong_belief': 'no'}] * 11)
        self.assertTrue(all(p is True for _, p, _ in vm.marks(voice, new, old)))

    def test_wrong_beliefs_higher_misses(self):
        new = named([{'wrong_belief': 'Yes'}] * 4 + [{'wrong_belief': 'no'}] * 8)         # both groups of six, case ignored
        old = named([{'wrong_belief': 'yes'}] + [{'wrong_belief': 'no'}] * 11)
        self.assertIs(vm.marks(named([reader()] * 12), new, old)[-1][1], False)

    def test_without_stop_point_reads_is_not_a_pass(self):
        res = vm.marks(named([reader()] * 12))
        self.assertIsNone(res[-1][1])
        self.assertFalse(all(p is True for _, p, _ in res))

    def test_spelling_of_the_answer_does_not_change_the_count(self):
        self.assertIs(vm.marks(named([reader(sounds=' A curious  person')] * 12))[1][1], True)

    def test_wrong_file_is_refused(self):
        with self.assertRaises(ValueError): vm.marks(named([reader()] * 12), named([reader()] * 12), named([{'wrong_belief': 'no'}] * 12))
        with self.assertRaises(ValueError): vm.marks([])

    def test_incomplete_runs_are_refused(self):
        full, no = named([reader()] * 12), named([{'wrong_belief': 'no'}] * 12)
        other = [dict(r, reader=f'R{i}') for i, r in enumerate(no, 13)]
        for voice, new, old in ((full[:6], no, no), (full[:11] + [full[0]], no, no), (full, no[:6], no), (full, no, other),
                                ([dict(full[0], sayback_correct='yes')] + full[1:], no, no), ([dict(full[0], sounds_like='nice')] + full[1:], no, no)):
            with self.assertRaises(ValueError): vm.marks(voice, new, old)

    def test_a_broken_file_says_run_again(self):
        with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as o:
            f = os.path.join(t, 'v.json')
            with open(f, 'w') as h: h.write('[{"reader": "R1"')
            self.assertEqual(vm.main(['--voice', f]), 2)
        self.assertIn('run it again', o.getvalue())


if __name__ == '__main__':
    unittest.main()
