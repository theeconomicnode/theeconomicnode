"""Offline tests for feedback_loops.py. python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feedback_loops as F  # noqa: E402

B = 'https://theeconomicnode.com'


def rec(post, pl, n, **labels):
    return {'post': post, 'platform': pl, 'counts': {'likes': n}, 'labels': labels, 'scheduled': '2027-01-04T14:00:00+00:00'}


class Loops(unittest.TestCase):
    def test_search_noise_and_movers(self):
        cur = [('a', B + '/x/', 1, 50, 5.0), ('new q', B + '/y/', 0, 30, 9.0)]
        prev = [('a', B + '/x/', 0, 10, 5.0), ('gone', B + '/z/', 0, 40, 9.0)]
        t = '\n'.join(F.search_weekly(cur, prev))
        self.assertIn('noise-level', t)
        self.assertIn('/x/: 50 now, 10 before (+40)', t)
        self.assertIn("'new q'", t)
        self.assertIn("'gone'", t)

    def test_voice_needs_eight_posts(self):
        few = [rec(str(i), 'bluesky', 5, format='single') for i in range(5)] + [rec('o', 'bluesky', 1)]
        self.assertIn('No rule change proposed', '\n'.join(F.voice_loop(few)))
        many = [rec(f'a{i}', 'bluesky', 9, opening='question') for i in range(8)] + [rec(f'b{i}', 'bluesky', 2, opening='stat') for i in range(8)]
        t = '\n'.join(F.voice_loop(many))
        self.assertIn('Lean into', t)
        self.assertIn('opening=question', t)
        self.assertIn('Use less', t)

    def test_language(self):
        gc = {'pages': [('/research/a/', 50), ('/es/research/a/', 12), ('/de/', 3)], 'countries': [('Germany', 4)], 'total': 65}
        t = '\n'.join(F.language_loop(gc, {'pages': [('/es/x/', 5)], 'countries': None, 'total': 5}))
        self.assertIn('| es | 12 |', t)
        self.assertIn('| de | 3 (small numbers: noise)', t)

    def test_sim_not_enough(self):
        comp = {'h': {'kind': 'post', 'id': 'bank:p1:x', 'level': 'pass', 'readers_ok': 6},
                's': {'kind': 'study_finding', 'id': 'slug-a:finding_sentence', 'readers_ok': 5}}
        t = '\n'.join(F.sim_check(comp, [rec('p1', 'x', 3)], {'/research/slug-a/': 40}))
        self.assertIn('not enough to say', t)
        self.assertIn('slug-a: 5 of 6, 40 visitors', t)

    def test_spearman(self):
        self.assertAlmostEqual(F.spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0)
        self.assertAlmostEqual(F.spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)
        self.assertIsNone(F.spearman([1, 1], [1, 2]))

    def test_demand_states_rule(self):
        t = '\n'.join(F.demand_loop([{'slug': 's1', 'territory': 'fees'}], {'/research/s1/': 30, '/questions/q1/': 5},
                                    [('q', B + '/research/s1/', 2, 70, 8.0)]))
        self.assertIn('| s1 | 30 | 70 | 2 |', t)
        self.assertIn('never selects research', t)
        self.assertIn('/questions/q1/', t)


if __name__ == '__main__':
    unittest.main()
