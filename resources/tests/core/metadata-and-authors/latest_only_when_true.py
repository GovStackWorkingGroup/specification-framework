from publication import Finding


def test(publication):
    for version in publication.versions:
        if version.get("latest") is False:
            message = "leave `latest` out instead of setting it to `false`"
            yield Finding(message, "metadata.yml", version.line_of("latest"))
