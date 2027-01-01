from publication.tags import KINDS

STYLES = ("info", "success", "warning", "danger")
CODE = {"lineNumbers": ("true", "false"), "overflow": ("wrap", "scroll")}


def test(publication):
    for page in publication.pages:
        for tag in page.tags.walk():
            for message in (*_names(tag), *_values(tag)):
                yield page.finding(message, tag.index)


def _names(tag):
    kind, seen = KINDS[tag.name], set()
    for name, _ in tag.attributes:
        if name not in kind.required + kind.optional:
            yield f"the tag `{tag.name}` has no attribute `{name}`; it is ignored"
        elif name in seen:
            yield f"the attribute `{name}` is written twice; the first is used"
        seen.add(name)


def _values(tag):
    style = tag.get("style")
    if tag.name == "hint" and style is not None and style not in STYLES:
        yield f"`style` is `{style}`, not one of {', '.join(STYLES)}; `info` is used"
    for name, values in CODE.items() if tag.name == "code" else ():
        value = tag.get(name)
        if value is not None and value not in values:
            yield f"`{name}` is `{value}`, not `{values[0]}` or `{values[1]}`"
