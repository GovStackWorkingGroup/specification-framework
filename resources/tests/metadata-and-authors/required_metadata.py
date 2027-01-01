from publication import Finding
from publication.yamlio import empty


def test(publication):
    metadata = publication.metadata
    for key in ("name", "abstract", "repository", "urn", "owner_group", "versions"):
        if empty(metadata.get(key)):
            message = f"`{key}` is missing or empty"
            yield Finding(message, "metadata.yml", metadata.line_of(key))
