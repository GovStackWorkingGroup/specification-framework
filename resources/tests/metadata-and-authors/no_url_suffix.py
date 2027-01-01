from publication import Finding


def test(publication):
    for version in publication.versions:
        if "url_suffix" in version:
            message = (
                "`url_suffix` is ignored: the version URL is derived from `urn` and "
                "`version`. Delete the key"
            )
            yield Finding(message, "metadata.yml", version.line_of("url_suffix"))
