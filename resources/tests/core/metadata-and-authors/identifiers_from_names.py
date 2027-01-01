import re
import unicodedata

from publication import Finding
from publication.people import PERSON, who

# Letters that Unicode does not decompose into a base letter and an accent.
LETTERS = str.maketrans(
    {"ß": "ss", "ø": "o", "ł": "l", "đ": "d", "ð": "d", "þ": "th", "æ": "ae", "œ": "oe", "ı": "i"}
)


def test(publication):
    for author in publication.authors:
        name, urn = author.get("name"), author.get("urn")
        match = PERSON.fullmatch(urn) if isinstance(urn, str) else None
        expected = _identifier(name) if isinstance(name, str) else None
        # A number tells people with the same name apart.
        if (
            match
            and expected
            and not re.fullmatch(re.escape(expected) + r"(-[2-9]\d*|-1\d+)?", match[1])
        ):
            message = f"the `urn` of {who(author)} is `{urn}`; the name gives `{expected}`"
            yield Finding(message, "authors.yml", author.line_of("urn"))


def _identifier(name):
    """The identifier of a name, or None for a name that is not in Latin letters."""
    text = unicodedata.normalize("NFKD", name.lower().translate(LETTERS))
    text = "".join(c for c in text if not unicodedata.combining(c))
    if any(c.isalpha() and not c.isascii() for c in text):
        return None
    text = re.sub(r"['’`.]", "", text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-") or None
