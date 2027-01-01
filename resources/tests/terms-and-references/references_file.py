from publication import Finding, YamlError
from publication.yamlio import YList, YMap, empty

FILE = "introduction/references.yml"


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
    if not isinstance(data, YMap):
        message = f"`{FILE}` is not a map from group names to lists of references"
        yield Finding(message, FILE, 1)
        return
    for group, items in data.items():
        if empty(items):
            continue
        if not isinstance(items, YList) or not all(isinstance(item, str) for item in items):
            message = f"the group `{group}` is not a list of texts"
            yield Finding(message, FILE, data.line_of(group))
