"""Strict parsing for identifiers restored from Flask-Login sessions."""

MAX_SESSION_USER_ID = 2**63 - 1


def parse_session_user_id(value):
    """Return a canonical positive database ID, or None for untrusted input."""
    if (
        not isinstance(value, str)
        or not value
        or len(value) > 19
        or not value.isascii()
        or not value.isdecimal()
    ):
        return None

    identity = int(value)
    if identity < 1 or identity > MAX_SESSION_USER_ID or str(identity) != value:
        return None
    return identity
