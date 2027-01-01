import re

from .yamlio import empty

PERSON = re.compile(r"govstack:person:([a-z0-9]([a-z0-9-]*[a-z0-9])?)")


def who(author: dict) -> str:
    """How a message names an author."""
    return "an author" if empty(author.get("name")) else f"`{author['name']}`"
