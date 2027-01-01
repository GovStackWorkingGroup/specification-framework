from publication import Finding
from publication.people import PERSON, who


def test(publication):
    seen = {}
    for author in publication.authors:
        urn = author.get("urn")
        if not isinstance(urn, str) or not PERSON.fullmatch(urn):
            continue
        if urn in seen:
            message = f"`{seen[urn]}` and {who(author)} have the same `urn`, `{urn}`"
            yield Finding(message, "authors.yml", author.line_of("urn"))
        seen.setdefault(urn, author.get("name"))
