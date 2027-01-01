"""The Markdown pages that `toc.yml` lists, with the text they include."""

import posixpath
import re
from dataclasses import dataclass
from urllib.parse import unquote

from . import markdown, tags
from .finding import Finding
from .markdown import Line
from .yamlio import YamlError, YMap, empty, load

LINK, IMAGE, INCLUDE = "link", "image", "include"
MISSING, OUTSIDE = "missing", "outside"
SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")


@dataclass(frozen=True)
class Target:
    """A link to a path, where it is, and the file it points to."""

    text: str
    kind: str  # LINK, IMAGE or INCLUDE
    file: str
    line: int
    path: str | None  # from the root, or None when it is not in the repository
    fault: str | None = None  # MISSING or OUTSIDE

    def finding(self, message: str) -> Finding:
        return Finding(message, self.file, self.line)


def split(text: str) -> tuple[str | None, str, int]:
    """Front matter, body, and the line the body starts at. Raises ValueError if the front matter
    is not closed."""
    lines = text.split("\n")
    if lines[0].rstrip() != "---":
        return None, text, 1
    for index, line in enumerate(lines[1:], 1):
        if line.rstrip() == "---":
            return "\n".join(lines[1:index]), "\n".join(lines[index + 1 :]), index + 2
    raise ValueError("the front matter is not closed with `---`")


class Page:
    def __init__(self, publication, path: str):
        """Read a page. Raises UnicodeDecodeError if it is not UTF-8."""
        self.publication, self.path = publication, path
        text = publication.read(path)
        self.targets: list[Target] = []
        self.include_faults: list[Finding] = []
        self.included: list[Target] = []
        self.front_matter = YMap()
        self.front_matter_fault: Finding | None = None
        self.front_matter_read = True  # whether its text could be told apart and parsed
        front, body, first = None, text, 1
        try:
            front, body, first = split(text)
            self._front_matter(front)
        except ValueError as error:
            self.front_matter_fault = Finding(str(error), path, 1)
            self.front_matter_read = False
        source = [Line(t, path, n) for n, t in enumerate(body.split("\n"), first)]
        self.lines = self._expand(source, (path,)) or source
        found = tags.find(self.lines)
        self.tags, self.tag_faults = tags.tree(found)
        # A tag separates the blocks around it, and is not text itself.
        tag_lines = {tag.index for tag in found}
        text = "\n".join("" if i in tag_lines else x.text for i, x in enumerate(self.lines))
        self.tokens = markdown.parse(text)
        self._links()

    def finding(self, message: str, index: int) -> Finding:
        """A finding on a line of the page, in the file the line comes from."""
        line = self.lines[min(index, len(self.lines) - 1)]
        return Finding(message, line.file, line.number)

    def _front_matter(self, text: str | None) -> None:
        try:
            data = load(text, 2) if text else None
        except YamlError as error:
            message = f"the front matter is not valid YAML: {error}"
            self.front_matter_fault = Finding(message, self.path, error.line)
            self.front_matter_read = False
            return
        if isinstance(data, YMap):
            self.front_matter = data
        elif data is not None:
            self.front_matter_fault = Finding("the front matter is not a map", self.path, 2)

    def _expand(self, lines: list[Line], stack: tuple[str, ...]) -> list[Line]:
        """Replace every `include` with the text of its file."""
        result, done = [], 0
        for tag in tags.find(lines):
            text = tag.get("src")
            if tag.name != "include" or not text:
                continue
            target = self.target(text, INCLUDE, lines[tag.index])
            self.targets.append(target)
            path = target.path
            if path is None:
                continue
            if not path.endswith(".md"):
                self.include_faults.append(target.finding(f"`{path}` is not a Markdown file"))
                continue
            if path in stack:
                self.include_faults.append(target.finding(f"`{path}` includes itself"))
                continue
            try:
                _, body, first = split(self.publication.read(path))
            except (UnicodeDecodeError, ValueError) as error:
                self.include_faults.append(target.finding(f"`{path}` cannot be read: {error}"))
                continue
            self.included.append(target)
            included = [Line(t, path, n) for n, t in enumerate(body.split("\n"), first)]
            result += lines[done : tag.index] + self._expand(included, (*stack, path))
            done = tag.index + 1
        return result + lines[done:]

    def _links(self) -> None:
        found = [
            (x.target, x.index, IMAGE if x.image else LINK) for x in markdown.links(self.tokens)
        ]
        for tag in self.tags.walk():
            if tag.name == "content-ref" and (url := tag.get("url")):
                found.append((url, tag.index, LINK))
            elif tag.name == "file" and (src := tag.get("src")):
                found.append((src, tag.index, IMAGE))
        for text, index, kind in found:
            target = self.local(text, index, kind)
            if target:
                self.targets.append(target)

    def local(self, text: str, index: int, kind: str = LINK) -> Target | None:
        """The target of a link, or None when it is not a path in a repository."""
        text = text.strip()
        if not text or text.startswith(("#", "?", "//")) or SCHEME.match(text):
            return None
        return self.target(text, kind, self.lines[min(index, len(self.lines) - 1)])

    def target(self, text: str, kind: str, line: Line) -> Target:
        path = self._path(text)
        fault = None
        if path == ".." or path.startswith("../"):
            fault = OUTSIDE
        elif path != "." and not self.publication.has(path):
            fault = MISSING
        return Target(text, kind, line.file, line.number, None if fault else path, fault)

    def missing(self, target: Target) -> str:
        """Why the file of a target is missing, for a message."""
        return self.publication.missing(self._path(target.text))

    def _path(self, text: str) -> str:
        path = unquote(re.split(r"[?#]", text, maxsplit=1)[0])
        base = "" if path.startswith("/") else posixpath.dirname(self.path)
        path = posixpath.normpath(posixpath.join(base, path if base else path.lstrip("/")))
        return path

    @property
    def title(self) -> str | None:
        title = self.front_matter.get("title")
        return str(title) if not empty(title) else markdown.heading(self.tokens)


def title_of(publication, path: str) -> str | None:
    """The title of any Markdown file, or None when it has none or cannot be read."""
    try:
        front, body, _ = split(publication.read(path))
        data = load(front) if front else None
    except (UnicodeDecodeError, ValueError, YamlError):
        return None
    title = data.get("title") if isinstance(data, YMap) else None
    return str(title) if not empty(title) else markdown.heading(markdown.parse(body))
