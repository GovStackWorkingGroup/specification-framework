from publication import Finding
from publication.yamlio import YList, empty


def test(publication):
    for subsection in publication.toc.subsections:
        if subsection.section not in ("chapters", "modules"):
            continue
        line = subsection.line
        if subsection.keys != 1:
            message = f"a subsection has one key, its title; this one has {subsection.keys}"
            yield Finding(message, "toc.yml", line)
            continue
        if empty(subsection.title):
            yield Finding("a subsection has an empty title", "toc.yml", line)
        if not isinstance(subsection.pages, YList) or not subsection.pages:
            message = f"the subsection `{subsection.title}` has no list of pages"
            yield Finding(message, "toc.yml", line)
