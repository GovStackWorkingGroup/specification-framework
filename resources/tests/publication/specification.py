"""The modules, functionalities and requirements of a specification."""

import re
from collections.abc import Iterator
from dataclasses import dataclass

from .finding import Finding, NotRun
from .pages import split
from .yamlio import YamlError, YList, YMap, load

MODULE = re.compile(r"modules/(core|extensions/[^/]+)/")


@dataclass(frozen=True)
class File:
    """A Markdown file with its front matter. It is empty if it cannot be read, which the tests of
    *Pages* report."""

    path: str
    front_matter: YMap

    def get(self, key: str) -> object:
        return self.front_matter.get(key)

    def finding(self, message: str, key: str | None = None) -> Finding:
        return Finding(message, self.path, self.front_matter.line_of(key) if key else None)


@dataclass(frozen=True)
class Requirement:
    file: File
    data: YMap
    parent: YMap | None = None  # the requirement an option belongs to

    def get(self, key: str) -> object:
        return self.data.get(key)

    @property
    def is_choice(self) -> bool:
        return "options" in self.data or "select" in self.data

    @property
    def options(self) -> list[YMap]:
        options = self.data.get("options")
        options = options if isinstance(options, YList) else []
        return [option for option in options if isinstance(option, YMap)]

    def finding(self, message: str, key: str | None = None) -> Finding:
        line = self.data.line_of(key) if key else self.data.line
        return Finding(message, self.file.path, line)


def without_code(text: object) -> str:
    """A statement without the text between backticks, which is not prose."""
    return re.sub(r"`[^`]*`", "`…`", str(text))


class Specification:
    def __init__(self, publication):
        """Raises NotRun when the publication has no modules to read."""
        if "modules" not in publication.folders:
            raise NotRun("the folder `modules/` is missing")
        self.publication = publication
        self.modules = sorted(
            {match[0].rstrip("/") for name in publication.files if (match := MODULE.match(name))}
        )
        self.extension_ids = [
            module.rsplit("/", 1)[1] for module in self.modules if "/extensions/" in module
        ]
        self.introductions = {
            module: self._file(f"{module}/introduction.md")
            for module in self.modules
            if f"{module}/introduction.md" in publication.files
        }
        self.extensions = {
            module.rsplit("/", 1)[1]: file
            for module, file in self.introductions.items()
            if "/extensions/" in module
        }
        self.functionalities = [
            self._file(name)
            for name in sorted(publication.files)
            if name.startswith("modules/") and publication.is_functionality(name)
        ]

    def _file(self, path: str) -> File:
        try:
            front, _, _ = split(self.publication.read(path))
            data = load(front, 2) if front else None
        except (UnicodeDecodeError, ValueError, YamlError):
            data = None
        return File(path, data if isinstance(data, YMap) else YMap())

    def module_of(self, file: File) -> str:
        return MODULE.match(file.path)[0].rstrip("/")

    @property
    def requirements(self) -> Iterator[Requirement]:
        """Every requirement, each followed by its options."""
        for file in self.functionalities:
            items = file.get("requirements")
            for item in items if isinstance(items, YList) else ():
                if isinstance(item, YMap):
                    requirement = Requirement(file, item)
                    yield requirement
                    for option in requirement.options:
                        yield Requirement(file, option, item)

    @property
    def choices(self) -> Iterator[Requirement]:
        return (item for item in self.requirements if item.is_choice and item.parent is None)

    @property
    def capabilities(self) -> dict[str, int]:
        """The ids of the capabilities in `metadata.yml`, each with its line."""
        declared = self.publication.metadata.get("capabilities")
        return {
            str(item.get("id")): item.line
            for item in (declared if isinstance(declared, YList) else ())
            if isinstance(item, YMap) and item.get("id")
        }


def status_of(data) -> str:
    """A status in capitals. One that is not written counts as a draft."""
    return str(data.get("status") or "DRAFT").upper()
