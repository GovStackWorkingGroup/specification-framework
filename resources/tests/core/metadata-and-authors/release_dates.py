import re
from datetime import date

from publication import Finding
from publication.yamlio import empty


def test(publication):
    for version in publication.versions:
        released = version.get("release_date")
        if not empty(released) and not _is_date(released):
            message = f"`release_date` is `{released}`, not `YYYY-MM` or `YYYY-MM-DD`"
            yield Finding(message, "metadata.yml", version.line_of("release_date"))


def _is_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", value):
        return False
    try:
        date.fromisoformat(value if len(value) == 10 else value + "-01")
    except ValueError:
        return False
    return True
