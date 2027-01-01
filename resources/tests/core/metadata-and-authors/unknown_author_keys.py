from publication import Finding
from publication.people import who


def test(publication):
    for author in publication.authors:
        for key in author:
            if key not in ("name", "roles", "urn", "url"):
                message = f"unknown key `{key}` for {who(author)}"
                yield Finding(message, "authors.yml", author.line_of(key))
