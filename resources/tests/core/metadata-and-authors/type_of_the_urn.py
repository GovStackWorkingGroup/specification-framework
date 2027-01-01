from publication import Finding


def test(publication):
    urn = publication.urn
    if publication.extension is None:
        message = f"the Specification Framework has no extension for `{urn}`"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("urn"))
