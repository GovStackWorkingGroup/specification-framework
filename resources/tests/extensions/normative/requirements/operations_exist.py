from publication import YamlError
from publication.yamlio import YList, YMap, empty


def test(publication):
    operations = None
    for item in publication.specification.requirements:
        named = item.get("api_operation_id")
        if empty(named):
            continue
        if operations is None:
            operations = set(_operations(publication))
        for name in named if isinstance(named, YList) else [named]:
            if name not in operations:
                message = f"no OpenAPI file in `resources/` has the operation `{name}`"
                yield item.finding(message, "api_operation_id")


def _operations(publication):
    for file in publication.under("resources"):
        if not file.endswith((".yml", ".yaml", ".json")):
            continue
        try:
            data = publication.yaml(file)
        except YamlError:
            continue
        paths = data.get("paths") if isinstance(data, YMap) and "openapi" in data else None
        for path in paths.values() if isinstance(paths, YMap) else ():
            for operation in path.values() if isinstance(path, YMap) else ():
                if isinstance(operation, YMap) and operation.get("operationId"):
                    yield operation["operationId"]
