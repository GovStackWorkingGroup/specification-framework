import re

from publication.specification import without_code

TERMS = (
    *("and/or", "etc.", "TBD", "as appropriate", "if possible", "user-friendly", "user friendly"),
    *("fast", "easy", "sufficient", "minimal", "adequate", "some", "several"),
    *("should be able to", "as a minimum", "provide support for", "best", "better than"),
)
VAGUE = re.compile(rf"(?<!\w)(?:{'|'.join(map(re.escape, TERMS))})(?!\w)", re.IGNORECASE)


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        for term in VAGUE.findall(without_code(item.get("statement") or "")):
            yield item.finding(f"`{term}` is vague, or cannot be verified", "statement")
