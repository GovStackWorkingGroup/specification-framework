from publication.specification import status_of
from publication.yamlio import YList


def test(publication):
    specification = publication.specification
    for file in specification.extensions.values():
        requires = file.get("requires")
        if status_of(file) != "PUBLISHED" or not isinstance(requires, YList):
            continue
        for name in requires:
            other = specification.extensions.get(name)
            if other and status_of(other) != "PUBLISHED":
                message = f"the extension is published, and requires `{name}`, which is not"
                yield file.finding(message, "requires")
