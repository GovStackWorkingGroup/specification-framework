from publication import Finding, NotRun, YamlError
from publication.yamlio import YMap, empty

FILE = "introduction/references.yml"


def test(publication):
    if FILE not in publication.toc.listed:
        return
    try:
        data = publication.yaml(FILE)
    except YamlError as error:
        raise NotRun(str(error)) from error
    for group, items in data.items() if isinstance(data, YMap) else ():
        if empty(items):
            yield Finding(f"the group `{group}` is empty", FILE, data.line_of(group))
