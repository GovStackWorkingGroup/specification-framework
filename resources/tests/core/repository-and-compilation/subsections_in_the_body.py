from publication import Finding


def test(publication):
    for subsection in publication.toc.subsections:
        if subsection.section not in ("chapters", "modules"):
            message = f"`{subsection.section}` cannot have subsections"
            yield Finding(message, "toc.yml", subsection.line)
        for line in subsection.nested:
            message = f"`{subsection.title}` holds another subsection; they are one level deep"
            yield Finding(message, "toc.yml", line)
