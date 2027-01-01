import re

from publication import Finding
from publication.yamlio import empty

OWNER = re.compile(r"govstack:(wg|team):[a-z0-9-]+")


def test(publication):
    owner = publication.metadata.get("owner_group")
    if not empty(owner) and not (isinstance(owner, str) and OWNER.fullmatch(owner)):
        message = f"`owner_group` is `{owner}`, not `govstack:wg:<id>` or `govstack:team:<id>`"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("owner_group"))
