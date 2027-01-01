from publication import Finding
from publication.yamlio import empty


def test(publication):
    titles = set()
    for subsection in publication.toc.subsections:
        title = subsection.title
        if subsection.section != "chapters" or empty(title):
            continue
        if title in titles:
            message = f"two subsections have the title `{title}`"
            yield Finding(message, "toc.yml", subsection.line)
        titles.add(title)
