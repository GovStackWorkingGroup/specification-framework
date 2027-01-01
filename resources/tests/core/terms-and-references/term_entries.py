import re

from publication import Finding, YamlError
from publication.yamlio import YList, YMap, empty

FILE = "introduction/terminology.yml"


def test(publication):
    if FILE not in publication.toc.listed:
        return
    try:
        data = publication.yaml(FILE)
    except YamlError as error:
        yield Finding(str(error), FILE, error.line)
        return
    if data is None:
        return
    terms = data.get("terms") if isinstance(data, YMap) else None
    if not isinstance(terms, YList):
        yield Finding(f"`{FILE}` has no list of `terms`", FILE, 1)
        return
    names = [str(item.get("term")).lower() for item in terms if isinstance(item, YMap)]
    seen = set()
    for item, line in zip(terms, terms.lines, strict=True):
        if not isinstance(item, YMap):
            yield Finding("an entry is not a map", FILE, line)
            continue
        name = str(item.get("term")).lower()
        if name in seen and not empty(item.get("term")):
            message = f"two entries have the term `{item['term']}`"
            yield Finding(message, FILE, item.line_of("term"))
        seen.add(name)
        for message, key in _entry(item, names):
            yield Finding(message, FILE, item.line_of(key))


def _entry(item, names):
    term = item.get("term")
    for key in ("term", "definition"):
        if empty(item.get(key)):
            yield f"an entry has no `{key}`", key
    if re.search(r"[()\[\]]", str(term)):
        yield f"`{term}` holds brackets; an alternative term has a field of its own", "term"
    origin = item.get("origin") or "govstack"
    if origin not in ("adopted", "adapted", "govstack"):
        yield f"the `origin` of `{term}` is `{origin}`", "origin"
    elif origin != "govstack" and empty(item.get("source")):
        yield f"`{term}` is {origin}, and has no `source`", "source"
    if origin == "adapted" and empty(item.get("notes")):
        yield f"`{term}` is adapted, and no note says how it was modified", "notes"
    related = item.get("related")
    for other in related if isinstance(related, YList) else ():
        if str(other).lower() not in names:
            yield f"`{other}`, related to `{term}`, is not a term in this file", "related"
