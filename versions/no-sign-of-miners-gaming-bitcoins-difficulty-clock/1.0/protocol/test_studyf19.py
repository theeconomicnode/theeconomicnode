#!/usr/bin/env python3
"""Synthetic checks for studyf19.py: no effect -> both outcomes 'ruled out'; a 10% slower last day -> H1 supported;
the last block's timestamp pushed 1,800 s forward -> H2 supported. Hash rate grows inside periods and difficulty follows
the retarget rule, so the trend correction and the difficulty-ratio adjustment are exercised."""
import math, os, random, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studyf19 as S


def chain(slow=0.0, shift=0.0, seed=1):
    rnd = random.Random(seed); t = {0: 1231006505}; diff = 1.0; hr = 1.0; now = t[0]
    first = 0
    for h in range(1, (S.LAST + 1) * S.P + 2):
        e = h // S.P; pos = h % S.P
        hr *= math.exp(rnd.gauss(0.00002, 0.0003))
        rate = hr * (1 - slow if pos >= S.P - S.W or pos == 0 else 1)  # blocks P-W..P-1 and the next first block
        now += rnd.expovariate(rate / (600.0 * diff))
        t[h] = now
        if pos == 0:  # retarget (blocks of period e-1 used first..last)
            if e >= 1:
                span = t[h - 1] - t[(e - 1) * S.P]
                if shift and e - 1 >= S.FIRST: pass
                diff *= min(4.0, max(0.25, 1209600.0 / span))
    if shift:
        for e in range(S.FIRST, S.LAST + 1):
            t[e * S.P + S.P - 1] += shift
    return {h: int(round(v)) for h, v in t.items()}


class T(unittest.TestCase):
    def test_null(self):
        r = S.run(chain(), 'even')
        self.assertEqual(r['H1']['outcome'], 'ruled out'); self.assertEqual(r['H2']['outcome'], 'ruled out')

    def test_slow(self):
        r = S.run(chain(slow=0.10, seed=2), 'even')
        self.assertEqual(r['H1']['outcome'], 'supported')

    def test_shift(self):
        r = S.run(chain(shift=1800, seed=3), 'even')
        self.assertEqual(r['H2']['outcome'], 'supported'); self.assertGreater(r['H2']['estimate'], 1500)


if __name__ == '__main__':
    unittest.main()
