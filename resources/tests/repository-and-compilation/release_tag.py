from publication import Finding, NotRun


def test(publication):
    if publication.tag is None:
        raise NotRun("the publication is not being released")
    versions = [version.get("version") for version in publication.versions]
    if publication.tag.removeprefix("v") not in versions:
        message = f"no version matches the release tag `{publication.tag}`"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("versions"))
