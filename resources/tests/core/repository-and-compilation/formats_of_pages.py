from publication import Finding
from publication.toc import SECTIONS
from publication.yamlio import YList, empty


def test(publication):
    sections = publication.toc.sections
    for name in sections:
        if name in SECTIONS and not empty(sections[name]) and not isinstance(sections[name], YList):
            yield Finding(f"`{name}` is not a list of pages", "toc.yml", sections.line_of(name))
    for entry in publication.toc.entries:
        if entry.is_page or entry.leaves_folder or entry.is_folder:
            continue
        if not entry.is_text:
            message = "an entry is not the path of a page"
        elif entry.value.endswith((".yml", ".yaml")):
            message = (
                f"`{entry.value}` cannot be a page: only `terminology.yml` and `references.yml` "
                "under `introduction` can"
            )
        else:
            message = f"`{entry.value}` does not end with `.md`, `.yml`, `.yaml` or `/`"
        yield Finding(message, "toc.yml", entry.line)
