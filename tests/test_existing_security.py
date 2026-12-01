import unittest

from app.utils import verify_hmac_signature


class ExistingSecurityTests(unittest.TestCase):
    def test_valid_hmac_is_accepted(self):
        import hashlib
        import hmac
        body = b'{"reference":"ABC"}'
        digest = hmac.new(b"test-secret", body, hashlib.sha256).hexdigest()
        self.assertTrue(verify_hmac_signature(body, digest, "test-secret"))

    def test_invalid_and_missing_signatures_are_rejected(self):
        self.assertFalse(verify_hmac_signature(b"body", "bad", "test-secret"))
        self.assertFalse(verify_hmac_signature(b"body", "", "test-secret"))
        self.assertFalse(verify_hmac_signature(b"body", "anything", ""))


class HmacRegression_43(unittest.TestCase):
    def test_case(self):
        self.assertFalse(verify_hmac_signature('text', '0' * 64, 'secret'))


class HmacRegression_44(unittest.TestCase):
    def test_case(self):
        self.assertFalse(verify_hmac_signature(b'text', 1234, 'secret'))


class HmacRegression_45(unittest.TestCase):
    def test_case(self):
        self.assertFalse(verify_hmac_signature(b'text', '0' * 64, 1234))


class HmacRegression_46(unittest.TestCase):
    def test_case(self):
        self.assertFalse(verify_hmac_signature(b'text', 'a' * 63, 'secret'))


class HmacRegression_47(unittest.TestCase):
    def test_case(self):
        self.assertFalse(verify_hmac_signature(b'text', 'a' * 65, 'secret'))


class HmacRegression_48(unittest.TestCase):
    def test_case(self):
        self.assertFalse(verify_hmac_signature(b'text', 'g' * 64, 'secret'))


class HmacRegression_49(unittest.TestCase):
    def test_case(self):
        import hmac
        import hashlib
        sig = hmac.new(b'secret', b'original', hashlib.sha256).hexdigest()
        self.assertFalse(verify_hmac_signature(b'changed', sig, 'secret'))

    def test_accepts_uppercase_hex_signature(self):
        import hmac
        import hashlib
        signature = hmac.new(b'test-secret', b'payload', hashlib.sha256).hexdigest().upper()
        self.assertTrue(verify_hmac_signature(b'payload', signature, 'test-secret'))
