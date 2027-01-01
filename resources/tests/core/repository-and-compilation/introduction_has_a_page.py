from publication import Finding
from publication.yamlio import empty


def test(publication):
    sections = publication.toc.sections
    if empty(sections.get("introduction")):
        message = "`introduction` is missing or empty"
        yield Finding(message, "toc.yml", sections.line_of("introduction"))
