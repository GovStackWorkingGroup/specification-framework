from publication import Finding


def test(publication):
    for version in publication.versions:
        for key in ("release_date", "short_description"):
            if key not in version:
                number = version.get("version")
                message = f"version `{number}` has no `{key}` key; it may be empty"
                yield Finding(message, "metadata.yml", version.line)
