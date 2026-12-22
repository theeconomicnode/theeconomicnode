"""Offline test for the link monitor's Internet Archive rule. Run: python3 -m unittest tools/monitor/test_link_audit.py"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import link_audit  # noqa: E402

WB = 'https://web.archive.org/web/https://theeconomicnode.com/research/x/'


class ArchivePendingTests(unittest.TestCase):
    def test_missing_or_unreachable_archive_copy_is_not_a_failure(self):
        self.assertTrue(link_audit.archive_pending(WB, 404))
        self.assertTrue(link_audit.archive_pending(WB, 0, 'URLError: [Errno 111] Connection refused'))

    def test_other_gone_links_still_fail(self):
        self.assertFalse(link_audit.archive_pending('https://example.org/gone', 404))
        self.assertFalse(link_audit.archive_pending('https://example.org/down', 0, 'no answer'))

    def test_archive_link_that_works_is_untouched(self):
        self.assertFalse(link_audit.archive_pending(WB, 200))


if __name__ == '__main__':
    unittest.main()
