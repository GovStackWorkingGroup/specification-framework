from publication import Finding
from publication.namespaces import publication_path


def test(publication):
    urn = publication.urn
    if urn.startswith("govstack:terminology:") and publication_path(urn) is None:
        message = f"`{urn}` has no publication path in *GovStack Namespaces*"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("urn"))
