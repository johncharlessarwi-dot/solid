"""Pure order lifecycle rules for future route integration."""

TRANSITIONS = {
    "pending": frozenset({"under_review", "rejected"}),
    "under_review": frozenset({"in_progress", "waiting_documents", "rejected"}),
    "waiting_documents": frozenset({"under_review", "rejected"}),
    "in_progress": frozenset({"completed", "waiting_documents", "rejected"}),
    "completed": frozenset(),
    "rejected": frozenset(),
}


def validate_order_transition(current, target):
    if not isinstance(current, str) or not isinstance(target, str):
        raise ValueError("Unknown order status")
    if current not in TRANSITIONS or target not in TRANSITIONS:
        raise ValueError("Unknown order status")
    if target not in TRANSITIONS[current]:
        raise ValueError("Order status transition is not allowed")
    return target


def apply_order_status_transition(order, target):
    """Apply an allowed transition while permitting note-only edits to keep status."""
    if order is None:
        raise ValueError("Order is required")
    current = getattr(order, "status", None)
    if not isinstance(current, str) or not isinstance(target, str):
        raise ValueError("Unknown order status")
    if target == current:
        return current
    order.status = validate_order_transition(current, target)
    return order.status
