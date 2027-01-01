import posixpath
import re

from publication import Finding

SNAKE_CASE = re.compile(r"[a-z][a-z0-9]*(_[a-z0-9]+)*")
FUNCTIONALITY = re.compile(r"(modules/(core|extensions/[^/]+)/functionalities|requirements)/.*\.md")


def test(publication):
    for page in publication.toc.pages:
        if page.is_folder:
            continue
        if "modules" in publication.bodies and FUNCTIONALITY.fullmatch(page.path):
            continue
        stem, dot, extension = posixpath.basename(page.path).partition(".")
        if not SNAKE_CASE.fullmatch(stem) or extension != extension.lower():
            better = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", stem)
            better = re.sub(r"[^a-z0-9]+", "_", better.lower()).strip("_") + dot + extension.lower()
            message = f"the name of `{page.path}` is not `snake_case`; rename it to `{better}`"
            yield Finding(message, "toc.yml", page.line)
