from publication import NotRun
from publication.specification import status_of


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        module = specification.module_of(item.file)
        file = specification.introductions.get(module)
        if module == "modules/core" or not file or status_of(item) != "PUBLISHED":
            continue
        if status_of(file) not in ("PUBLISHED", "DEPRECATED"):
            # It is allowed for a requirement that was published before it moved here.
            raise NotRun(
                f"`{item.file.path}` has a published requirement in an extension that is not "
                "published; the last released version tells whether it was published before"
            )
    yield from ()
