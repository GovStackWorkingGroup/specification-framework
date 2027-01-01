from publication import Finding, NotRun


def test(publication):
    if publication.tag is None:
        raise NotRun("the publication is not being released")
    versions = publication.metadata.get("versions")
    versions = [v for v in versions if isinstance(v, dict)] if isinstance(versions, list) else []
    if not versions:
        raise NotRun("`metadata.yml` has no versions to compare the tag with")
    if publication.tag.removeprefix("v") not in [version.get("version") for version in versions]:
        message = f"no version matches the release tag `{publication.tag}`"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("versions"))
