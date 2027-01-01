import re
from urllib.parse import urlsplit


def is_https(value: object) -> bool:
    """Whether a value is an absolute `https` URL."""
    if not isinstance(value, str) or re.search(r"\s", value):
        return False
    try:
        parts = urlsplit(value)
    except ValueError:
        return False
    return parts.scheme == "https" and bool(parts.hostname)
