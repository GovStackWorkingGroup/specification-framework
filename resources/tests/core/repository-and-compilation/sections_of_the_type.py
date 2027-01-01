from publication import Finding


def test(publication):
    sections, bodies = publication.toc.sections, publication.bodies
    order = ["introduction", *bodies, "resources"]
    allowed = ", ".join(f"`{name}`" for name in order)
    for name in sections:
        if name not in order:
            message = f"the section `{name}` is not one of {allowed}"
            yield Finding(message, "toc.yml", sections.line_of(name))
    known = [name for name in sections if name in order]
    present = [name for name in known if name in bodies]
    if len(present) > 1:
        message = f"more than one body section: {', '.join(present)}"
        yield Finding(message, "toc.yml", sections.line_of(present[1]))
    if known != sorted(known, key=order.index):
        message = "the sections are not in the order `introduction`, body, `resources`"
        yield Finding(message, "toc.yml", sections.line)
