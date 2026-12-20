"""Tests for tools/sign.py: python3 -m unittest tools/test_sign.py"""
import os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sign


class SignTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.study = os.path.join(self.tmp, 'study'); os.makedirs(os.path.join(self.study, 'data'))
        open(os.path.join(self.study, 'study.json'), 'w').write('{}')
        open(os.path.join(self.study, 'data', 'a.csv'), 'w').write('x\n1\n')
        open(os.path.join(self.study, 'index.html'), 'w').write('<p>page</p>')
        self.key = os.path.join(self.tmp, 'key')
        self.old = sign.ALLOWED
        sign.ALLOWED = os.path.join(self.tmp, 'allowed_signers')
        from contextlib import redirect_stdout
        import io
        buf = io.StringIO()
        sys.argv = ['sign.py', 'keygen', self.key]
        with redirect_stdout(buf): sign.main()
        open(sign.ALLOWED, 'w').write('# test\n' + buf.getvalue())

    def tearDown(self):
        sign.ALLOWED = self.old
        shutil.rmtree(self.tmp)

    def _sign(self):
        sys.argv = ['sign.py', 'sign', self.study, '--key', self.key]
        sign.main()

    def test_unsigned_then_signed(self):
        self.assertEqual(sign.status(self.study), 'unsigned')
        self._sign()
        self.assertEqual(sign.status(self.study), 'signed')
        self.assertNotIn('index.html', open(os.path.join(self.study, 'SHA256SUMS')).read())

    def test_page_edit_keeps_signature(self):
        self._sign()
        open(os.path.join(self.study, 'index.html'), 'a').write('more')
        self.assertEqual(sign.status(self.study), 'signed')

    def test_changed_file_breaks_it(self):
        self._sign()
        open(os.path.join(self.study, 'data', 'a.csv'), 'a').write('2\n')
        self.assertIn('does not match', sign.status(self.study))

    def test_other_key_rejected(self):
        self._sign()
        sign.ALLOWED = self.old  # the real public key did not make this signature
        self.assertIn('does not verify', sign.status(self.study))

    def test_pure_python_verify_matches(self):
        msg = b'hello'
        sig = sign.sign_bytes(msg, self.key)
        self.assertTrue(sign.verify_bytes(msg, sig))
        self.assertFalse(sign.verify_bytes(b'hellp', sig))

    def test_rotate_moves_old_key_and_resigns(self):
        self._sign()
        root = os.path.join(self.tmp, 'root'); os.makedirs(os.path.join(root, 'static')); os.makedirs(os.path.join(root, 'content'))
        shutil.copy(sign.ALLOWED, os.path.join(root, 'static', 'allowed_signers'))
        _, _, old_fp = sign.public_line(self.key)
        open(os.path.join(root, 'content', 'verify.html'), 'w').write(f'<code>{old_fp}</code><p>Retired SHA256:{"A" * 43}</p>')
        new = os.path.join(self.tmp, 'new')
        from contextlib import redirect_stdout
        import io
        sys.argv = ['sign.py', 'keygen', new]
        with redirect_stdout(io.StringIO()): sign.main()
        self.assertEqual(sign.rotate(new, root), (old_fp, sign.public_line(new)[2]))
        self.assertIsNone(sign.rotate(new, root))  # already published
        page = open(os.path.join(root, 'content', 'verify.html')).read()
        self.assertNotIn(old_fp, page)
        self.assertIn('SHA256:' + 'A' * 43, page)  # an older note keeps its fingerprint
        self.assertIn(sign.public_line(new)[2], open(os.path.join(root, 'content', 'verify.html')).read())
        retired = open(os.path.join(root, 'static', 'retired_signers')).read()
        self.assertIn(old_fp, retired)
        # the old signature still verifies against the retired file, and fails against the new allowed_signers
        sign.ALLOWED = os.path.join(root, 'static', 'allowed_signers')
        self.assertIn('does not verify', sign.status(self.study))
        sign.ALLOWED = os.path.join(root, 'static', 'retired_signers')
        self.assertEqual(sign.status(self.study), 'signed')
        sys.argv = ['sign.py', 'sign', self.study, '--key', new, '--allowed', os.path.join(root, 'static', 'allowed_signers')]
        with redirect_stdout(io.StringIO()): sign.main()
        self.assertEqual(sign.status(self.study), 'signed')  # ALLOWED now points at the new file via --allowed

    def test_pubkey_fingerprint_format(self):
        line, bare, fp = sign.public_line(self.key)
        self.assertTrue(line.startswith('theeconomicnode.com namespaces="file" ssh-ed25519 '))
        self.assertTrue(bare.startswith('ssh-ed25519 '))
        self.assertRegex(fp, r'^SHA256:[A-Za-z0-9+/]{43}$')


if __name__ == '__main__':
    unittest.main()
