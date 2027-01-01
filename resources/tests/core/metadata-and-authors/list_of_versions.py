from publication import Finding
from publication.yamlio import YList, YMap


def test(publication):
    versions = publication.metadata.get("versions")
    if versions is None:
        return  # another requirement asks for it
    if not isinstance(versions, YList) or not versions:
        message = "`versions` is not a list with at least one entry"
        yield Finding(message, "metadata.yml", publication.metadata.line_of("versions"))
        return
    for version, line in zip(versions, versions.lines, strict=True):
        if not isinstance(version, YMap):
            yield Finding("a version entry is not a map", "metadata.yml", line)
