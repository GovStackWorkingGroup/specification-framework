from publication.yamlio import YList


def test(publication):
    specification = publication.specification
    for file in specification.functionalities:
        realises = file.get("realises")
        if not isinstance(realises, YList) or not realises:
            yield file.finding("`realises` does not list a capability", "realises")
            continue
        for name in realises:
            if name not in specification.capabilities:
                message = f"`{name}` is not a capability in `metadata.yml`"
                yield file.finding(message, "realises")
