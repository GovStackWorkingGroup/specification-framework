import re

from publication import Finding


def test(publication):
    specification = publication.specification
    for name in specification.extension_ids:
        if name == "core" or not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", name):
            message = f"the extension folder `{name}/` is not in `kebab-case`, or is named `core`"
            yield Finding(message, f"modules/extensions/{name}")
