from publication import Finding
from publication.yamlio import empty


def test(publication):
    sections, bodies = publication.toc.sections, publication.bodies
    if all(empty(sections.get(name)) for name in bodies):
        wanted = " or ".join(f"`{name}`" for name in bodies)
        line = sections.line_of(next((name for name in bodies if name in sections), ""))
        yield Finding(f"the body section, {wanted}, is missing or empty", "toc.yml", line)
