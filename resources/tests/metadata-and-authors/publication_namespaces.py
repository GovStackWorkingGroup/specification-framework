from publication import Finding
from publication.namespaces import publication_path


def test(publication):
    urn = publication.urn
    # A shared terminology is in a namespace that has no publication path yet.
    if urn.startswith("govstack:terminology:") or publication.extension is None:
        return
    if publication_path(urn) is None:
        message = f"`{urn}` is not in a publication namespace of *GovStack Namespaces*"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("urn"))
