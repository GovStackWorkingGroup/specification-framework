from publication import Finding
from publication.urls import is_https
from publication.yamlio import empty


def test(publication):
    url = publication.metadata.get("url")
    if not empty(url) and not is_https(url):
        message = f"`url` is `{url}`, not an absolute https URL"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("url"))
