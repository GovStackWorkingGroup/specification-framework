import re

from publication.specification import status_of
from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        number, status = item.get("id"), status_of(item)
        if empty(number):
            if status in ("ACCEPTED", "PUBLISHED", "DEPRECATED"):
                yield item.finding(f"the requirement is `{status}`, and has no `id`", "id")
        elif status in ("DRAFT", "CANDIDATE"):
            message = f"the requirement is `{status}`, and gets its `id` when it is accepted"
            yield item.finding(message, "id")
        elif item.parent is None and not re.fullmatch(r"[1-9]\d*", str(number)):
            yield item.finding(f"`id` is `{number}`, not a number", "id")
