"""Reads a GovStack publication, for the tests. The judging is in the tests."""

import re
from functools import cached_property
from pathlib import Path

from .finding import Finding, NotRun
from .namespaces import NORMATIVE, replacement_of, type_of
from .pages import Page
from .repository import Repository
from .specification import Specification
from .toc import Toc
from .yamlio import YamlError, YList, YMap, load

URN = re.compile(r"govstack:[a-z0-9-]+(:[a-z0-9-]+){0,2}")
FUNCTIONALITY = re.compile(r"(modules/(core|extensions/[^/]+)/functionalities|requirements)/.*\.md")


class Publication(Repository):
    def __init__(self, root: Path | str, tag: str | None = None, name: str | None = None):
        super().__init__(Path(root))
        self.name = name  # the repository it is in, as `<owner>/<name>`, if that is known
        self.tag = tag  # the tag it is released with, if it is being released

    def yaml(self, name: str) -> object:
        """A YAML file, with the line of every key. Raises YamlError when it cannot be read."""
        if name not in self.files:
            raise YamlError(self.missing(name))
        try:
            return load(self.read(name))
        except UnicodeDecodeError as error:
            raise YamlError(f"`{name}` is not valid UTF-8") from error
        except YamlError as error:
            raise YamlError(f"`{name}` is not valid YAML: {error}", error.line) from error

    @cached_property
    def metadata(self) -> YMap:
        try:
            data = self.yaml("metadata.yml")
        except YamlError as error:
            raise NotRun(str(error)) from error
        if not isinstance(data, YMap):
            raise NotRun("`metadata.yml` is not a map")
        return data

    @cached_property
    def type(self) -> tuple[str | None, str | None]:
        """The extension the publication follows, and the option for its type."""
        try:
            return type_of(self.urn)
        except NotRun:
            return None, None

    @property
    def urn(self) -> str:
        """The `urn`, when it is well formed and in use."""
        urn = self.metadata.get("urn")
        if not isinstance(urn, str) or not URN.fullmatch(urn) or replacement_of(urn):
            raise NotRun("`metadata.yml` has no valid `urn`")
        return urn

    @property
    def versions(self) -> list[YMap]:
        versions = self.metadata.get("versions")
        versions = versions if isinstance(versions, YList) else []
        if not (entries := [entry for entry in versions if isinstance(entry, YMap)]):
            raise NotRun("`metadata.yml` lists no versions")
        return entries

    @cached_property
    def authors(self) -> list[YMap]:
        try:
            data = self.yaml("authors.yml")
        except YamlError as error:
            raise NotRun(str(error)) from error
        authors = data.get("authors") if isinstance(data, YMap) else None
        authors = authors if isinstance(authors, YList) else []
        if not (entries := [entry for entry in authors if isinstance(entry, YMap)]):
            raise NotRun("`authors.yml` lists nobody")
        return entries

    @property
    def may_be_specification(self) -> bool:
        """Also when the type is not known, so that one wrong `urn` is not reported everywhere."""
        return self.extension in (None, NORMATIVE)

    def has(self, path: str) -> bool:
        return path in self.files or path in self.folders

    @property
    def extension(self) -> str | None:
        return self.type[0]

    @property
    def bodies(self) -> tuple[str, ...]:
        """The sections that can hold the body. Without a known type, any of them."""
        if self.extension == NORMATIVE:
            return ("modules", "requirements")
        return ("chapters",) if self.extension else ("chapters", "modules", "requirements")

    @cached_property
    def toc(self) -> Toc:
        try:
            data = self.yaml("toc.yml")
        except YamlError as error:
            raise NotRun(str(error)) from error
        sections = data.get("toc") if isinstance(data, YMap) else None
        if not isinstance(sections, YMap):
            raise NotRun("`toc.yml` has no `toc` key that holds a map of sections")
        return Toc(sections, self)

    @cached_property
    def pages(self) -> list[Page]:
        """The Markdown pages `toc.yml` lists, without those that are not UTF-8."""
        pages = []
        for entry in self.toc.pages:
            if entry.path.endswith(".md"):
                try:
                    pages.append(Page(self, entry.path))
                except UnicodeDecodeError:
                    continue  # the test on encoding reports it
        return pages

    @cached_property
    def specification(self) -> Specification:
        return Specification(self)

    def is_functionality(self, path: str) -> bool:
        return bool(FUNCTIONALITY.fullmatch(path))


__all__ = ["Finding", "NotRun", "Publication", "YamlError"]
