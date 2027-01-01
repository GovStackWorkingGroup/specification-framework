from publication import Finding


def test(publication):
    metadata = publication.metadata
    if "capabilities" in metadata:
        message = "`capabilities` belongs in a specification only"
        yield Finding(message, "metadata.yml", metadata.line_of("capabilities"))
