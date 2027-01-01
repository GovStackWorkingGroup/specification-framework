from urllib.parse import urlsplit

from publication import Finding
from publication.namespaces import publication_path
from publication.urls import is_https


def test(publication):
    url, path = publication.metadata.get("url"), publication_path(publication.urn)
    if not path or not is_https(url):
        return
    found = urlsplit(url).path
    if found.rstrip("/") != path.rstrip("/"):
        message = f"the path of `url` is `{found}`, but `{publication.urn}` is served at `{path}`"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("url"))
