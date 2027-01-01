from publication import Finding


def test(publication):
    latest = sum(version.get("latest") is True for version in publication.versions)
    if latest != 1:
        message = f"{latest} versions have `latest: true`; exactly one must"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("versions"))
