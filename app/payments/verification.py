from collections.abc import Mapping


def checkout_session_matches_payment(payment, session):
    """Return True only when a paid Stripe session matches its pending local payment."""
    if not isinstance(session, Mapping):
        return False

    metadata = session.get("metadata")
    if not isinstance(metadata, Mapping):
        return False

    order = getattr(payment, "order", None)
    currency = session.get("currency")
    expected_currency = getattr(payment, "currency", "")

    return (
        getattr(payment, "provider", None) == "stripe"
        and session.get("payment_status") == "paid"
        and session.get("amount_total") == getattr(payment, "amount", None)
        and isinstance(currency, str)
        and currency.lower() == str(expected_currency).lower()
        and str(metadata.get("order_id", "")) == str(getattr(payment, "order_id", ""))
        and order is not None
        and metadata.get("order_number") == getattr(order, "order_number", None)
    )
