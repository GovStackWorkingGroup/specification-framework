import re

from publication.specification import without_code
from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        statement = item.get("statement")
        if empty(statement):
            yield item.finding("the requirement has no `statement`", "statement")
            continue
        text = without_code(statement).strip()
        if "\n" in text or re.search(r"[.!?]\s+[A-Z]", text):
            yield item.finding("the statement is more than one sentence", "statement")
