import unittest

from app.auth.session_identity import MAX_SESSION_USER_ID, parse_session_user_id


class SessionIdentityTests(unittest.TestCase):
    def test_accepts_canonical_positive_decimal_identifiers(self):
        self.assertEqual(parse_session_user_id("1"), 1)
        self.assertEqual(parse_session_user_id(str(MAX_SESSION_USER_ID)), MAX_SESSION_USER_ID)

    def test_rejects_non_string_and_empty_identifiers(self):
        for value in (None, 1, True, "", b"1"):
            with self.subTest(value=value):
                self.assertIsNone(parse_session_user_id(value))

    def test_rejects_non_canonical_numeric_spellings(self):
        for value in ("0", "01", "+1", "-1", " 1 ", "1 ", "١"):
            with self.subTest(value=value):
                self.assertIsNone(parse_session_user_id(value))

    def test_rejects_identifiers_outside_signed_database_range(self):
        for value in ("9223372036854775808", "9" * 20):
            with self.subTest(value=value):
                self.assertIsNone(parse_session_user_id(value))
