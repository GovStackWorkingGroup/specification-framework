import posixpath
import re

from publication import Finding
from publication.toc import SECTIONS

INCLUDE = re.compile(r'^\s*\{%\s*include\s+"([^"]+\.md)"\s*%\}\s*$', re.MULTILINE)


def test(publication):
    pages = publication.toc.pages
    folders = tuple(f"{page.path}/" for page in pages if page.is_folder)
    covered = {page.path for page in pages} | _included(publication, pages)
    for section in SECTIONS:
        for name in publication.under(section):
            if name in covered or name.startswith(folders) or posixpath.basename(name) == ".keep":
                continue
            yield Finding(f"`{name}` is not listed in `toc.yml`, so it is not rendered", name)


def _included(publication, pages):
    """The files whose text a page includes, directly or through another."""
    waiting = [page.path for page in pages if page.path.endswith(".md")]
    included = set()
    while waiting:
        name = waiting.pop()
        try:
            text = publication.read(name)
        except UnicodeDecodeError:
            continue
        for target in INCLUDE.findall(text):
            base = "" if target.startswith("/") else posixpath.dirname(name)
            path = posixpath.normpath(posixpath.join(base, target.lstrip("/")))
            if path in publication.files and path not in included:
                included.add(path)
                waiting.append(path)
    return included
