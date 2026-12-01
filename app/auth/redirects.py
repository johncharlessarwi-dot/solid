"""Validation helpers for post-login navigation targets."""

from urllib.parse import urlsplit


def safe_local_redirect(target):
    """Return a safe same-site path, or None for an untrusted redirect target.

    Backslashes are rejected because browsers normalize them as path separators
    for HTTP(S) URLs; a leading slash followed by a backslash can become an
    authority-relative URL in the browser even though urlsplit sees a path.
    """
    if not isinstance(target, str) or not target or "\\" in target:
        return None
    if any(ord(character) < 0x20 or ord(character) == 0x7F for character in target):
        return None
    if not target.startswith("/") or target.startswith("//"):
        return None

    try:
        parsed = urlsplit(target)
    except ValueError:
        return None

    if parsed.scheme or parsed.netloc or not parsed.path.startswith("/") or parsed.path.startswith("//"):
        return None
    return target
