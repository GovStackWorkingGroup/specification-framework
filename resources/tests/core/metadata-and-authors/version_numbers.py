import re

from publication import Finding
from publication.yamlio import empty

VERSION = re.compile(r"\d+\.\d+(\.\d+)?(-[0-9A-Za-z][0-9A-Za-z.-]*)?")


def test(publication):
    for version in publication.versions:
        number = version.get("version")
        if not empty(number) and not VERSION.fullmatch(str(number)):
            message = f"`{number}` is not `MAJOR.MINOR[.PATCH][-SUFFIX]`"
            yield Finding(message, "metadata.yml", version.line_of("version"))
