from publication import Finding, NotRun, YamlError
from publication.yamlio import YList, YMap


def test(publication):
    if "authors.yml" not in publication.files:
        raise NotRun("`authors.yml` is missing")
    try:
        data = publication.yaml("authors.yml")
    except YamlError as error:
        yield Finding(str(error), "authors.yml", error.line)
        return
    authors = data.get("authors") if isinstance(data, YMap) else None
    if not isinstance(authors, YList) or not authors:
        message = "`authors` is missing, or is not a list with at least one entry"
        yield Finding(message, "authors.yml", 1)
        return
    for author, line in zip(authors, authors.lines, strict=True):
        if not isinstance(author, YMap):
            yield Finding("an author is not a map", "authors.yml", line)
