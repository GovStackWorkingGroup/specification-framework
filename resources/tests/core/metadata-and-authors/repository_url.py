from publication import Finding
from publication.urls import is_https
from publication.yamlio import empty


def test(publication):
    repository = publication.metadata.get("repository")
    if not empty(repository) and not is_https(repository):
        message = f"`repository` is `{repository}`, not an absolute https URL"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("repository"))
