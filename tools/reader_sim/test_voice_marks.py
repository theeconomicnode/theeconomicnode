"""Pass marks for the voice read (tools/reader_sim/voice_marks.py)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_marks as vm

def reader(ok=True, sounds='a curious person', another=True):
    return {'reader': 'R1', 'sayback_correct': ok, 'sounds_like': sounds, 'would_read_another': another}


class VoiceMarks(unittest.TestCase):
    def test_all_four_pass(self):
        voice = [reader()] * 10 + [reader(ok=False, sounds='a textbook', another=False)] * 2
        new, old = [{'wrong_belief': 'no'}] * 12, [{'wrong_belief': 'yes'}] + [{'wrong_belief': 'no'}] * 11
        self.assertTrue(all(p is True for _, p, _ in vm.marks(voice, new, old)))

    def test_wrong_beliefs_higher_misses(self):
        new = [{'wrong_belief': 'Yes'}] * 4 + [{'wrong_belief': 'no'}] * 8          # both groups of six, case ignored
        old = [{'wrong_belief': 'yes'}] + [{'wrong_belief': 'no'}] * 11
        self.assertIs(vm.marks([reader()] * 12, new, old)[-1][1], False)

    def test_without_stop_point_reads_is_not_a_pass(self):
        res = vm.marks([reader()] * 12)
        self.assertIsNone(res[-1][1])
        self.assertFalse(all(p is True for _, p, _ in res))

    def test_spelling_of_the_answer_does_not_change_the_count(self):
        self.assertIs(vm.marks([reader(sounds=' A curious  person')] * 12)[1][1], True)

    def test_wrong_file_is_refused(self):
        with self.assertRaises(ValueError): vm.marks([reader()] * 12, [reader()] * 12, [{'wrong_belief': 'no'}] * 12)
        with self.assertRaises(ValueError): vm.marks([])


if __name__ == '__main__':
    unittest.main()
