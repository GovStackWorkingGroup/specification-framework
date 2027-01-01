from publication import Finding
from publication.namespaces import replacement_of


def test(publication):
    urn = publication.metadata.get("urn")
    replacement = replacement_of(urn) if isinstance(urn, str) else None
    if replacement:
        message = f"`{urn}` is in a retired namespace, replaced by {replacement}"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("urn"))
