from publication import Finding
from publication.yamlio import empty


def test(publication):
    seen = set()
    for version in publication.versions:
        number = version.get("version")
        if empty(number):
            yield Finding("a version entry has no `version`", "metadata.yml", version.line)
            continue
        if str(number) in seen:
            message = f"two entries have the version `{number}`"
            yield Finding(message, "metadata.yml", version.line_of("version"))
        seen.add(str(number))
