from publication import Finding
from publication.people import PERSON, who
from publication.yamlio import empty


def test(publication):
    for author in publication.authors:
        urn = author.get("urn")
        if empty(urn) or (isinstance(urn, str) and PERSON.fullmatch(urn)):
            continue
        message = (
            f"the `urn` of {who(author)} is `{urn}`, not `govstack:person:<id>` in lowercase "
            "letters, digits and hyphens"
        )
        yield Finding(message, "authors.yml", author.line_of("urn"))
