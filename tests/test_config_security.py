import unittest

from config import validate_secret_key, secure_cookie_settings, Config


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


    def test_production_cookies_require_secure_transport(self):
        settings = secure_cookie_settings("production")
        self.assertTrue(settings["SESSION_COOKIE_SECURE"])
        self.assertTrue(settings["REMEMBER_COOKIE_SECURE"])

    def test_development_cookies_remain_usable_over_local_http(self):
        settings = secure_cookie_settings("development")
        self.assertFalse(settings["SESSION_COOKIE_SECURE"])
        self.assertFalse(settings["REMEMBER_COOKIE_SECURE"])

    def test_session_and_remember_cookies_are_http_only_and_same_site(self):
        self.assertTrue(Config.SESSION_COOKIE_HTTPONLY)
        self.assertEqual(Config.SESSION_COOKIE_SAMESITE, "Lax")
        self.assertTrue(Config.REMEMBER_COOKIE_HTTPONLY)
        self.assertEqual(Config.REMEMBER_COOKIE_SAMESITE, "Lax")

    def test_keeps_development_defaults_usable(self):
        self.assertEqual(validate_secret_key("dev-change-me", "development"), "dev-change-me")
        self.assertEqual(validate_secret_key("", "test"), "")


if __name__ == "__main__":
    unittest.main()
