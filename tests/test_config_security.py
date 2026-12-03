import unittest

from config import validate_secret_key


class ProductionSecretKeyTests(unittest.TestCase):
    def test_allows_a_strong_production_secret(self):
        secret = "a-long-random-production-secret-value-123"
        self.assertEqual(validate_secret_key(secret, "production"), secret)

    def test_rejects_missing_and_short_production_secrets(self):
        for secret in ("", "short", "dev-change-me", "change-me", "secret", " " * 40):
            with self.subTest(secret=secret), self.assertRaises(RuntimeError):
                validate_secret_key(secret, "production")

    def test_rejects_non_string_production_secrets(self):
        for secret in (None, 123, b"not-a-string"):
            with self.subTest(secret=secret), self.assertRaises(RuntimeError):
                validate_secret_key(secret, "production")

    def test_keeps_development_defaults_usable(self):
        self.assertEqual(validate_secret_key("dev-change-me", "development"), "dev-change-me")
        self.assertEqual(validate_secret_key("", "test"), "")


if __name__ == "__main__":
    unittest.main()
