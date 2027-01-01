"""The `{% … %}` tags of a page."""

import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from textwrap import dedent

from . import markdown
from .markdown import Line

_TAG = re.compile(r"[ \t]*\{%[ \t]*([a-z0-9-]+)((?:[ \t]+[^\n]*?)?)[ \t]*%\}[ \t]*")
_ATTRIBUTE = re.compile(r'[ \t]+([A-Za-z][\w-]*)="((?:[^"\\]|\\["\\])*)"')
_PATH = re.compile(r'[ \t]+"((?:[^"\\]|\\["\\])*)"')

REQUIRED, OPTIONAL, NONE = "required", "optional", "none"


@dataclass(frozen=True)
class Kind:
    body: str
    required: tuple[str, ...] = ()
    optional: tuple[str, ...] = ()


KINDS = {
    "hint": Kind(REQUIRED, optional=("style",)),
    "tabs": Kind(REQUIRED),
    "tab": Kind(REQUIRED, ("title",)),
    "stepper": Kind(REQUIRED),
    "step": Kind(REQUIRED),
    "code": Kind(REQUIRED, optional=("title", "lineNumbers", "overflow")),
    "content-ref": Kind(OPTIONAL, ("url",)),
    "file": Kind(OPTIONAL, ("src",)),
    "embed": Kind(OPTIONAL, ("url",)),
    "openapi": Kind(OPTIONAL, optional=("src", "operation", "path", "method")),
    "include": Kind(NONE, ("src",)),
    "raw": Kind(REQUIRED),
}
_OPENAPI = "use `openapi` with `src` and `operation`"
UNSUPPORTED = {
    "openapi-operation": _OPENAPI,
    "swagger": _OPENAPI,
    "swagger-description": _OPENAPI,
    "swagger-parameter": _OPENAPI,
    "swagger-response": _OPENAPI,
    "columns": "its content is kept",
    "column": "its content is kept",
    "updates": "a changelog belongs in the release notes",
    "update": "a changelog belongs in the release notes",
}
STYLES = ("info", "success", "warning", "danger")

UNCLOSED, UNACCEPTED = "unclosed", "unaccepted"
Fault = tuple[str, str, int]  # kind, message, index of the line


@dataclass
class Tag:
    name: str
    attributes: list[tuple[str, str]]
    index: int
    end: int | None = None
    children: list["Tag"] = field(default_factory=list)
    parents: tuple["Tag", ...] = ()

    def get(self, key: str) -> str | None:
        return next((value for name, value in self.attributes if name == key), None)

    def walk(self) -> Iterator["Tag"]:
        for child in self.children:
            yield child
            yield from child.walk()


def _unescape(value: str) -> str:
    return re.sub(r'\\(["\\])', r"\1", value)


def _read(text: str, index: int) -> Tag | None:
    match = _TAG.fullmatch(text)
    if not match:
        return None
    name, rest = match[1], match[2]
    if name == "include" and (path := _PATH.fullmatch(rest)):
        return Tag(name, [("src", _unescape(path[1]))], index)
    attributes = [(m[1], _unescape(m[2])) for m in _ATTRIBUTE.finditer(rest)]
    if _ATTRIBUTE.sub("", rest).strip():
        return None
    return Tag(name, attributes, index)


def find(lines: list[Line]) -> list[Tag]:
    """Every tag line, in order. Between `raw` and `endraw`, nothing is a tag."""
    if not any("{%" in line.text for line in lines):
        return []
    opaque = markdown.opaque_lines("\n".join(line.text for line in lines))
    tags, raw = [], False
    for index, line in enumerate(lines):
        if index in opaque or "{%" not in line.text:
            continue
        tag = _read(line.text, index)
        if tag is None or (raw and tag.name != "endraw"):
            continue
        raw = tag.name == "raw"
        tags.append(tag)
    return tags


def _has_body(tags: list[Tag], position: int) -> bool:
    """Whether an optional body follows: its end tag comes before the block it is in ends, and
    before another tag of the same name."""
    name, opened = tags[position].name, []
    for tag in tags[position + 1 :]:
        if tag.name == name:
            return False
        if tag.name == "end" + name:
            return True
        if tag.name.startswith("end"):
            if tag.name[3:] not in opened:
                return False
            opened.remove(tag.name[3:])
        elif tag.name in KINDS and KINDS[tag.name].body == REQUIRED:
            opened.append(tag.name)
    return False


def tree(tags: list[Tag]) -> tuple[Tag, list[Fault]]:
    """Pair the tags. The result is a root that holds them, and what could not be paired."""
    faults: list[Fault] = []
    root = Tag("", [], -1)
    stack, unknown = [root], set()
    for position, tag in enumerate(tags):
        name = tag.name
        if name in UNSUPPORTED:
            message = f"the tag `{name}` is not supported: {UNSUPPORTED[name]}"
            faults.append((UNACCEPTED, message, tag.index))
        elif name in KINDS:
            tag.parents = tuple(stack[1:])
            stack[-1].children.append(tag)
            body = KINDS[name].body
            if body == REQUIRED or (body == OPTIONAL and _has_body(tags, position)):
                stack.append(tag)
        elif name.startswith("end") and (name[3:] in KINDS or name[3:] in unknown | {*UNSUPPORTED}):
            if name[3:] not in KINDS:
                continue
            open_names = [open_tag.name for open_tag in stack]
            if name[3:] not in open_names:
                faults.append((UNCLOSED, f"`{name}` closes no open tag", tag.index))
                continue
            while (closed := stack.pop()).name != name[3:]:
                message = f"the tag `{closed.name}` is not closed before `{name}`"
                faults.append((UNCLOSED, message, closed.index))
            closed.end = tag.index
        else:
            unknown.add(name)
            message = f"unknown tag `{name}`; it is shown as text"
            faults.append((UNACCEPTED, message, tag.index))
    for tag in stack[1:]:
        faults.append((UNCLOSED, f"the tag `{tag.name}` is not closed", tag.index))
    return root, faults


def misplaced(root: Tag, lines: list[Line], outer: str, item: str) -> Iterator[tuple[str, int]]:
    """Where `outer` holds something other than `item`, and `item` is outside `outer`."""
    for tag in root.walk():
        if tag.name == item and (not tag.parents or tag.parents[-1].name != outer):
            yield f"a `{item}` is outside `{outer}`", tag.index
        if tag.name != outer or tag.end is None:
            continue
        items = [child for child in tag.children if child.name == item]
        if not items:
            yield f"`{outer}` has no `{item}`", tag.index
            continue
        covered = {
            index
            for child in items
            for index in range(child.index, (child.index if child.end is None else child.end) + 1)
        }
        for index in range(tag.index + 1, tag.end):
            if index not in covered and lines[index].text.strip():
                yield f"`{outer}` holds something other than a `{item}`", index
                break


def body(tag: Tag, lines: list[Line]) -> str:
    if tag.end is None:
        return ""
    return dedent("\n".join(line.text for line in lines[tag.index + 1 : tag.end]))
