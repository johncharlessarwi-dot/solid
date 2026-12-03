import unittest
from types import SimpleNamespace

from app.payments.verification import checkout_session_matches_payment, is_successful_checkout_event


class CheckoutSessionVerificationTests(unittest.TestCase):
    def setUp(self):
        self.payment = SimpleNamespace(
            provider="stripe",
            amount=1500,
            currency="usd",
            order_id=42,
            order=SimpleNamespace(order_number="JOA-ABC123"),
        )
        self.session = {
            "payment_status": "paid",
            "amount_total": 1500,
            "currency": "usd",
            "metadata": {"order_id": "42", "order_number": "JOA-ABC123"},
        }


    def test_accepts_paid_delayed_checkout_success_event(self):
        self.assertTrue(is_successful_checkout_event("checkout.session.async_payment_succeeded", self.session))

    def test_accepts_paid_standard_checkout_completion_event(self):
        self.assertTrue(is_successful_checkout_event("checkout.session.completed", self.session))

    def test_rejects_unpaid_completion_and_failed_async_events(self):
        unpaid = {**self.session, "payment_status": "unpaid"}
        self.assertFalse(is_successful_checkout_event("checkout.session.completed", unpaid))
        self.assertFalse(is_successful_checkout_event("checkout.session.async_payment_succeeded", unpaid))
        self.assertFalse(is_successful_checkout_event("checkout.session.async_payment_failed", self.session))

    def test_accepts_a_paid_session_matching_amount_currency_and_order(self):
        self.assertTrue(checkout_session_matches_payment(self.payment, self.session))

    def test_rejects_an_amount_mismatch(self):
        session = {**self.session, "amount_total": 1499}
        self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_a_currency_mismatch(self):
        session = {**self.session, "currency": "eur"}
        self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_unpaid_or_processing_sessions(self):
        session = {**self.session, "payment_status": "unpaid"}
        self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_order_metadata_mismatch(self):
        session = {
            **self.session,
            "metadata": {"order_id": "43", "order_number": "JOA-OTHER"},
        }
        self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_missing_order_or_malformed_metadata(self):
        payment = SimpleNamespace(**{**vars(self.payment), "order": None})
        self.assertFalse(checkout_session_matches_payment(payment, self.session))
        session = {**self.session, "metadata": None}
        self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_non_stripe_payment_providers(self):
        payment = SimpleNamespace(**{**vars(self.payment), "provider": "manual"})
        self.assertFalse(checkout_session_matches_payment(payment, self.session))


    def test_rejects_non_integer_or_boolean_amounts(self):
        for amount in (True, 1500.0, "1500"):
            with self.subTest(amount=amount):
                session = {**self.session, "amount_total": amount}
                self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_invalid_expected_payment_amount_types(self):
        for amount in (True, 1500.0):
            with self.subTest(amount=amount):
                payment = SimpleNamespace(**{**vars(self.payment), "amount": amount})
                self.assertFalse(checkout_session_matches_payment(payment, self.session))

    def test_rejects_malformed_session_currency_values(self):
        for currency in (None, 1, "", "usd ", "us1", "üsd"):
            with self.subTest(currency=currency):
                session = {**self.session, "currency": currency}
                self.assertFalse(checkout_session_matches_payment(self.payment, session))

    def test_rejects_malformed_expected_payment_currency_values(self):
        for currency in (None, 1, "", "usd "):
            with self.subTest(currency=currency):
                payment = SimpleNamespace(**{**vars(self.payment), "currency": currency})
                self.assertFalse(checkout_session_matches_payment(payment, self.session))


if __name__ == "__main__":
    unittest.main()
