import unittest
from types import SimpleNamespace

from app.order_lifecycle import apply_order_status_transition, validate_order_transition


class OrderLifecycleTests(unittest.TestCase):
    def test_valid_transition(self):
        self.assertEqual(validate_order_transition("pending", "under_review"), "under_review")
        self.assertEqual(validate_order_transition("in_progress", "completed"), "completed")

    def test_cannot_reopen_completed_order(self):
        with self.assertRaises(ValueError):
            validate_order_transition("completed", "pending")

    def test_cannot_skip_review(self):
        with self.assertRaises(ValueError):
            validate_order_transition("pending", "completed")

    def test_rejects_unhashable_or_non_string_status_values(self):
        for current, target in (([], "completed"), ("pending", []), ({}, "completed"), ("pending", {}), (None, "completed")):
            with self.subTest(current=current, target=target):
                with self.assertRaises(ValueError):
                    validate_order_transition(current, target)


class LifecycleRegression_36(unittest.TestCase):
    def test_case(self):
        with self.assertRaises(ValueError): validate_order_transition('unknown', 'completed')


class LifecycleRegression_37(unittest.TestCase):
    def test_case(self):
        with self.assertRaises(ValueError): validate_order_transition('pending', 'unknown')


class LifecycleRegression_38(unittest.TestCase):
    def test_case(self):
        with self.assertRaises(ValueError): validate_order_transition('pending', 'in_progress')


class LifecycleRegression_39(unittest.TestCase):
    def test_case(self):
        with self.assertRaises(ValueError): validate_order_transition('pending', 'pending')


class LifecycleRegression_40(unittest.TestCase):
    def test_case(self):
        with self.assertRaises(ValueError): validate_order_transition('rejected', 'under_review')


class LifecycleRegression_41(unittest.TestCase):
    def test_case(self):
        self.assertEqual(validate_order_transition('waiting_documents', 'under_review'), 'under_review')


class LifecycleRegression_42(unittest.TestCase):
    def test_case(self):
        self.assertEqual(validate_order_transition('in_progress', 'waiting_documents'), 'waiting_documents')


class ApplyOrderStatusTransitionTests(unittest.TestCase):
    def test_applies_allowed_transition_to_order(self):
        order = SimpleNamespace(status="pending")
        self.assertEqual(apply_order_status_transition(order, "under_review"), "under_review")
        self.assertEqual(order.status, "under_review")

    def test_allows_note_only_updates_without_changing_status(self):
        order = SimpleNamespace(status="under_review")
        self.assertEqual(apply_order_status_transition(order, "under_review"), "under_review")
        self.assertEqual(order.status, "under_review")

    def test_rejects_disallowed_transition_without_mutating_order(self):
        order = SimpleNamespace(status="pending")
        with self.assertRaises(ValueError):
            apply_order_status_transition(order, "completed")
        self.assertEqual(order.status, "pending")

    def test_rejects_missing_order_and_non_string_target(self):
        with self.assertRaises(ValueError):
            apply_order_status_transition(None, "pending")
        with self.assertRaises(ValueError):
            apply_order_status_transition(SimpleNamespace(status="pending"), [])
