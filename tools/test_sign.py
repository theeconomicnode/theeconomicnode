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


if __name__ == '__main__':
    unittest.main()
