"""Tests for tools/privacy_check.py (no network). Run: python3 -m unittest tools/test_privacy_check.py"""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(__file__))
import privacy_check as pc  # noqa: E402


class PrivacyCheck(unittest.TestCase):
    def text(self, s, path='notes/x.md'):
        return pc.check_text(path, s)

    def test_private_folders_and_names(self):
        for p in ['gates/study-01/run.md', 'research/intake/x.md', 'ranking/RANKING.md', 'idea-intake.md',
                  'study-09-plain-explainer.html', 'business/pricing.md', 'outreach/podcasts/list.csv',
                  'follows/log.jsonl', 'challenge-notes/008.md', 'notes/services-guide.md']:
            self.assertTrue(pc.check_path(p), p)
        for p in ['tools/outreach/podcasts.py', 'tools/discovery/collect.py', 'distribution/follows.toml',
                  'protocol-ledger/ledger.csv', 'studies/x/index.html', 'content/methods.html']:
            self.assertFalse(pc.check_path(p), p)

    def test_content(self):
        bad = ['contact me at someone.1999@gmail.com', 'user@box:~/btc$ ls', 'see /home/research/btc',
               'C:\\Users\\name\\x', 'node at 192.168.1.20', 'rpcpassword=hunter2', 'osuser ran it',
               'token ghp_' + 'a' * 36, 'https://github.com/theeconomicnode/research/blob/main/x.md',
               '-----BEGIN OPENSSH PRIVATE KEY-----\n' + 'A' * 70]
        for s in bad:
            self.assertTrue(self.text(s), s)
        good = ['write to research@theeconomicnode.com', 'theeconomicnode@coinos.io', 'git@github.com:x/y.git',
                'the private research repo (theeconomicnode/research)', 'version 10.2 of 3.4', 'noreply@anthropic.com',
                'never commit .scanner_rpc']
        for s in good:
            self.assertFalse(self.text(s), s)

    def test_exempt_files(self):
        self.assertFalse(self.text('osuser', 'tools/release_check.py'))
        self.assertFalse(self.text('10.0.0.12', 'tools/distribute/test_distribute.py'))

    def test_links_refused(self):
        listing = b'120000 abc 0\tstudies/x/page.html\x00100644 abc 0\tbuild.py\x00'
        with mock.patch.object(pc.subprocess, 'run', return_value=mock.Mock(stdout=listing)):
            self.assertEqual(len(pc.links(['studies/x/page.html', 'build.py'])), 1)


if __name__ == '__main__':
    unittest.main()
