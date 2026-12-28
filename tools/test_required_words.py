import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import required_words as rw, re

RULES = rw.rules_of()['bitcoin-do-bigger-coins-more-often-show-multisig-locks']


def misses(text):
    out = []
    for unit in rw.UNIT.split(text):
        u = re.sub(r'\s+', ' ', unit).strip()
        for when, must, say, src in RULES:
            if when.search(u) and not must.search(u): out.append(say)
    return out


class Required(unittest.TestCase):
    def test_claim_without_its_scope_is_caught(self):
        self.assertTrue(misses('Mid-sized coins showed a lock naming several keys over four times as often as tiny ones.'))

    def test_claim_with_its_scope_passes(self):
        self.assertFalse(misses('Mid-sized coins spent alone showed a lock naming several keys over four times as often as tiny ones.'))

    def test_text_that_makes_no_such_claim_passes(self):
        self.assertFalse(misses('Tiny coins rarely showed a lock naming several keys.'))

    def test_every_live_hit_is_grandfathered(self):
        self.assertEqual([rw.fmt(h) for h in rw.scan() if h[0] == 'FAIL'], [])


if __name__ == '__main__':
    unittest.main()
