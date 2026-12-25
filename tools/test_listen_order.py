"""The Listen player sits directly under the "N-minute read" line on a study page, before the standfirst and lede."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build

L = '<!--tr--><details class="listen"><summary>Listen</summary><audio></audio></details><!--/tr-->\n'
S = '<!--tr--><p class="shared muted">Watch</p><!--/tr-->'
RT = '<!--tr-keep:inline--><p class="readtime muted" data-min="8">8-minute read</p><!--/tr-keep-->'


class ListenOrder(unittest.TestCase):
    def test_moves_listen_and_watch_line_under_read_time(self):
        doc = f'<h1>T</h1>\n{RT}\n<p class="standfirst">s</p>\n<p class="lede">l</p>\n{L}{S}\n<p class="byline">b</p>'
        out = build.move_listen_up(doc)
        self.assertLess(out.index('readtime'), out.index('class="listen"'))
        self.assertLess(out.index('class="listen"'), out.index('standfirst'))
        self.assertLess(out.index('class="listen"'), out.index('class="shared'))
        self.assertEqual(out.count('class="listen"'), 1)

    def test_idempotent_and_no_listen_is_unchanged(self):
        doc = f'<h1>T</h1>\n{RT}\n<p class="lede">l</p>\n{L}'
        once = build.move_listen_up(doc)
        self.assertEqual(build.move_listen_up(once), once)
        plain = f'<h1>T</h1>\n{RT}\n<p class="lede">l</p>'
        self.assertEqual(build.move_listen_up(plain), plain)


if __name__ == '__main__':
    unittest.main()
