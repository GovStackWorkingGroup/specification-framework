from publication import Finding
from publication.yamlio import YList


def test(publication):
    specification = publication.specification
    realised = set()
    for file in specification.functionalities:
        names = file.get("realises")
        realised |= set(names) if isinstance(names, YList) else set()
    for name, line in specification.capabilities.items():
        if name not in realised:
            yield Finding(f"no functionality realises `{name}`", "metadata.yml", line)
