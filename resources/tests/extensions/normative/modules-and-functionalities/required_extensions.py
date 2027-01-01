from publication.yamlio import YList, empty


def test(publication):
    specification = publication.specification
    core = specification.introductions.get("modules/core")
    if core and not empty(core.get("requires")):
        yield core.finding("the core requires no extension", "requires")
    graph = {}
    for name, file in specification.extensions.items():
        requires = file.get("requires")
        if empty(requires):
            continue
        if not isinstance(requires, YList):
            yield file.finding("`requires` is not a list of extensions", "requires")
            continue
        graph[name] = [str(other) for other in requires]
        for other in graph[name]:
            if other not in specification.extension_ids:
                yield file.finding(f"`{other}` is not an extension here", "requires")
    for name in graph:
        if name in _reached(graph, name):
            message = f"the extension `{name}` requires itself, directly or through another"
            yield specification.extensions[name].finding(message, "requires")


def _reached(graph, start):
    found, waiting = set(), list(graph[start])
    while waiting:
        name = waiting.pop()
        if name not in found:
            found.add(name)
            waiting += graph.get(name, ())
    return found
