from collections.abc import Mapping


def checkout_session_matches_payment(payment, session):
    """Return True only when a paid Stripe session matches its pending local payment."""
    if not isinstance(session, Mapping):
        return False

    metadata = session.get("metadata")
    if not isinstance(metadata, Mapping):
        return False

    order = getattr(payment, "order", None)
    amount_total = session.get("amount_total")
    expected_amount = getattr(payment, "amount", None)
    if (
        isinstance(amount_total, bool)
        or not isinstance(amount_total, int)
        or amount_total < 0
        or isinstance(expected_amount, bool)
        or not isinstance(expected_amount, int)
        or expected_amount < 0
    ):
        return False

    currency = session.get("currency")
    expected_currency = getattr(payment, "currency", "")

    return (
        getattr(payment, "provider", None) == "stripe"
        and session.get("payment_status") == "paid"
        and amount_total == expected_amount
        and isinstance(currency, str)
        and currency.lower() == str(expected_currency).lower()
        and str(metadata.get("order_id", "")) == str(getattr(payment, "order_id", ""))
        and order is not None
        and metadata.get("order_number") == getattr(order, "order_number", None)
    )
