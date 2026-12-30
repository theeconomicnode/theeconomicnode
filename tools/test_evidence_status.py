import os, sys, unittest
sys.path.insert(0, os.path.dirname(__file__))
import corpus


class EvidenceStatus(unittest.TestCase):
    def test_basis_maps(self):
        for ev, want in (('confirmatory', 'protocol-tested'), ('exploratory', 'exploratory'), ('interpretive', 'interpretation')):
            self.assertEqual(corpus.evidence_status({}, {'id': 'F1', 'basis': {'evidence': ev}}), want)
        self.assertEqual(corpus.evidence_status({}, {'id': 'F1'}), 'not-recorded')

    def test_outside_checks_and_superseded(self):
        f = {'id': 'F1', 'basis': {'evidence': 'confirmatory'}}
        self.assertEqual(corpus.evidence_status({'outside_checks': [{'kind': 'reproduced'}]}, f), 'independently-reproduced')
        self.assertEqual(corpus.evidence_status({'outside_checks': [{'kind': 'reproduced'}, {'kind': 'replicated'}]}, f), 'independently-replicated')
        self.assertEqual(corpus.evidence_status({'outside_checks': [{'kind': 'replicated'}, {'kind': 'challenged'}]}, f), 'challenged')
        self.assertEqual(corpus.evidence_status({'outside_checks': [{'kind': 'challenged', 'resolved': True}]}, f), 'protocol-tested')
        self.assertEqual(corpus.evidence_status({'outside_checks': [{'kind': 'replicated', 'finding': 'F2'}]}, f), 'protocol-tested')
        self.assertEqual(corpus.evidence_status({'superseded_by': 'x'}, f), 'corrected-or-withdrawn')


if __name__ == '__main__':
    unittest.main()
