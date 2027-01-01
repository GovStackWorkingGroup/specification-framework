import re

from publication.specification import without_code

# The levels each word contradicts. An option binds only through its choice, so none does.
CONTRADICTS = {
    **dict.fromkeys(("MUST", "SHALL", "REQUIRED"), ("RECOMMENDED",)),
    "SHOULD": ("REQUIRED",),
    **dict.fromkeys(("MAY", "OPTIONAL"), ("REQUIRED", "RECOMMENDED")),
}
WORD = re.compile(rf"\b({'|'.join(CONTRADICTS)})\b")


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        level = item.get("level") or "RECOMMENDED"
        for word in WORD.findall(without_code(item.get("statement") or "")):
            if level in CONTRADICTS[word]:
                yield item.finding(f"`{word}` contradicts the level `{level}`", "statement")
