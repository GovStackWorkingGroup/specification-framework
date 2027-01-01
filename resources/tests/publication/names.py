"""The cases the names of files are written in."""

import posixpath
import re

SNAKE_CASE, KEBAB_CASE = ("snake_case", "_"), ("kebab-case", "-")


def better_name(path: str, case: tuple[str, str]) -> str | None:
    """The name a file has in a case, or None when it has that name already."""
    _, separator = case
    stem, dot, extension = posixpath.basename(path).partition(".")
    pattern = rf"[a-z][a-z0-9]*({separator}[a-z0-9]+)*"
    if re.fullmatch(pattern, stem) and extension == extension.lower():
        return None
    stem = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", separator, stem)
    stem = re.sub(r"[^a-z0-9]+", separator, stem.lower()).strip(separator)
    return stem + dot + extension.lower()


def message(path: str, case: tuple[str, str], better: str) -> str:
    return f"the name of `{path}` is not `{case[0]}`; rename it to `{better}`"
