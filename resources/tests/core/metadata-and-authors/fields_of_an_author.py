from publication import Finding
from publication.people import who
from publication.yamlio import empty


def test(publication):
    for author in publication.authors:
        for key in ("name", "roles", "urn"):
            if empty(author.get(key)):
                message = f"{who(author)} has no `{key}`"
                yield Finding(message, "authors.yml", author.line_of(key))
