"""Reads a GovStack publication, for the tests. It judges nothing: that is what the tests do."""

from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from .repository import Repository
from .toc import Toc
from .types import type_of
from .yamlio import YamlError, YMap, load


@dataclass(frozen=True)
class Finding:
    """One place where the publication does not meet the requirement."""

    message: str
    file: str | None = None
    line: int | None = None


class NotRun(Exception):
    """The test cannot tell whether the requirement is met. It is never reported as met."""


class Publication(Repository):
    def __init__(self, root: Path | str, tag: str | None = None):
        super().__init__(Path(root))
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
            return type_of(str(self.metadata.get("urn")))
        except NotRun:
            return None, None

    @property
    def extension(self) -> str | None:
        return self.type[0]

    @property
    def bodies(self) -> tuple[str, ...]:
        """The sections that can hold the body. Without a known type, any of them."""
        if self.extension == "normative":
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


__all__ = ["Finding", "NotRun", "Publication", "YamlError"]
