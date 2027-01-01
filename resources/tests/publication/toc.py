"""The entries of `toc.yml`, in order, with the line of each."""

import posixpath
from dataclasses import dataclass, field

from .yamlio import YList, YMap

YAML_PAGES = ("terminology.yml", "references.yml")
SECTIONS = ("introduction", "chapters", "modules", "requirements", "resources")


@dataclass(frozen=True)
class Entry:
    section: str
    folder: str  # the folder its path starts from
    value: object
    line: int

    @property
    def is_text(self) -> bool:
        return isinstance(self.value, str) and bool(self.value.strip())

    @property
    def leaves_folder(self) -> bool:
        value = self.value
        return self.is_text and (
            value.startswith(("/", "~")) or "\\" in value or ".." in value.split("/")
        )

    @property
    def is_folder(self) -> bool:
        return self.is_text and self.value.endswith("/")

    @property
    def is_page(self) -> bool:
        """Whether a page can have this path, and not whether the page exists."""
        if not self.is_text or self.leaves_folder:
            return False
        if self.section == "introduction" and self.value in YAML_PAGES:
            return True
        return self.value.endswith(".md") or (self.is_folder and self.section == "resources")

    @property
    def path(self) -> str:
        return posixpath.normpath(f"{self.folder}/{self.value}")


@dataclass
class Subsection:
    section: str
    line: int
    keys: int  # it is well formed with one, its title
    title: object = None
    pages: object = None
    nested: list[int] = field(default_factory=list)  # the lines of subsections inside it


class Toc:
    def __init__(self, sections: YMap, repository):
        self.sections = sections
        self.repository = repository
        self.entries: list[Entry] = []
        self.subsections: list[Subsection] = []
        for name in sections:
            if name in SECTIONS and isinstance(sections[name], YList):
                self._read(name, sections[name])

    def _read(self, section: str, items: YList) -> None:
        for item, line in zip(items, items.lines, strict=True):
            if isinstance(item, YMap):
                self._subsection(section, item, line)
            elif section != "modules":  # a page that is in no module has no folder
                self.entries.append(Entry(section, section, item, line))

    def _subsection(self, section: str, item: YMap, line: int) -> None:
        subsection = Subsection(section, line, len(item))
        self.subsections.append(subsection)
        if len(item) != 1:
            return
        ((subsection.title, subsection.pages),) = item.items()
        title, pages = subsection.title, subsection.pages
        if section not in ("chapters", "modules") or not isinstance(pages, YList):
            return
        if section == "modules" and not self.is_module(title):
            return
        folder = f"modules/{title}" if section == "modules" else section
        for page, at in zip(pages, pages.lines, strict=True):
            if isinstance(page, YMap | YList):
                subsection.nested.append(at)
            else:
                self.entries.append(Entry(section, folder, page, at))

    def is_module(self, title: object) -> bool:
        return title == "core" or (
            isinstance(title, str)
            and title.count("/") == 1
            and title.startswith("extensions/")
            and ".." not in title
            and f"modules/{title}" in self.repository.folders
        )

    @property
    def modules(self) -> list[Subsection]:
        """The modules a specification lists."""
        return [item for item in self.subsections if item.section == "modules" and item.keys == 1]

    @property
    def listed(self) -> set[str]:
        """The files it lists by name."""
        return {entry.path for entry in self.pages if not entry.is_folder}

    @property
    def pages(self) -> list[Entry]:
        """The entries that are pages and exist, each once."""
        found: dict[str, Entry] = {}
        for entry in self.entries:
            if entry.is_page and entry.path not in found and self.exists(entry):
                found[entry.path] = entry
        return list(found.values())

    def exists(self, entry: Entry) -> bool:
        return entry.path in (self.repository.folders if entry.is_folder else self.repository.files)
