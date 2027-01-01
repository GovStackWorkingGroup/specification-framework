from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for file in specification.extensions.values():
        for key in ("id", "title", "description"):
            if empty(file.get(key)):
                yield file.finding(f"the extension has no `{key}`", key)
