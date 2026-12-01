import unittest

from app.auth.redirects import safe_local_redirect


class SafeLocalRedirectTests(unittest.TestCase):
    def test_accepts_local_paths_with_query_and_fragment(self):
        self.assertEqual(safe_local_redirect("/dashboard"), "/dashboard")
        self.assertEqual(safe_local_redirect("/orders?page=2#latest"), "/orders?page=2#latest")

    def test_rejects_external_and_protocol_relative_targets(self):
        for target in ("https://attacker.example", "//attacker.example", "///attacker.example", "javascript:alert(1)"):
            with self.subTest(target=target):
                self.assertIsNone(safe_local_redirect(target))

    def test_rejects_backslash_authority_confusion(self):
        for target in ("/\\\\attacker.example", "/\\attacker.example"):
            with self.subTest(target=target):
                self.assertIsNone(safe_local_redirect(target))

    def test_rejects_control_characters_and_non_strings(self):
        for target in ("/dashboard\r\nLocation: https://attacker.example", "", None, 123):
            with self.subTest(target=target):
                self.assertIsNone(safe_local_redirect(target))
