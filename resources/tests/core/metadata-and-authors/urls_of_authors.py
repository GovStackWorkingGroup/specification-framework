from publication import Finding
from publication.people import who
from publication.urls import is_https
from publication.yamlio import empty


def test(publication):
    for author in publication.authors:
        url = author.get("url")
        if not empty(url) and not is_https(url):
            message = f"the `url` of {who(author)} is `{url}`, not an absolute https URL"
            yield Finding(message, "authors.yml", author.line_of("url"))
