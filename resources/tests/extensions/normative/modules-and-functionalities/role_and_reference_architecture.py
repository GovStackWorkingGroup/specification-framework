import re

from publication.yamlio import empty

ARCHITECTURE = re.compile(r"govstack:ra:[a-z0-9-]+")


def test(publication):
    specification = publication.specification
    for file in specification.extensions.values():
        role, architecture = file.get("role"), file.get("reference_architecture")
        if not empty(role) and not isinstance(role, str):
            yield file.finding("`role` is not text", "role")
        if empty(architecture):
            continue
        if not isinstance(architecture, str) or not ARCHITECTURE.fullmatch(architecture):
            message = f"`reference_architecture` is `{architecture}`, not `govstack:ra:<name>`"
            yield file.finding(message, "reference_architecture")
