from publication import Finding, NotRun

KEYS = {"name", "abstract", "url", "repository", "urn", "owner_group", "versions"}
# Other requirements say which publications have `capabilities`, and that none has a `url_suffix`.
KEYS |= {"capabilities"}
VERSION_KEYS = {"version", "release_date", "short_description", "latest", "url_suffix"}


def test(publication):
    metadata = publication.metadata
    # `extensions` is a mistake of its own in a specification.
    accepted = KEYS | ({"extensions"} if publication.may_be_specification else set())
    for key in metadata:
        if key not in accepted:
            yield Finding(f"unknown key `{key}`", "metadata.yml", metadata.line_of(key))
    try:
        versions = publication.versions
    except NotRun:
        return  # another requirement asks for versions
    for version in versions:
        for key in version:
            if key not in VERSION_KEYS:
                message = f"unknown key `{key}` in version `{version.get('version')}`"
                yield Finding(message, "metadata.yml", version.line_of(key))
