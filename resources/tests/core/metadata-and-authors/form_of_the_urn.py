from publication import URN, Finding
from publication.namespaces import replacement_of
from publication.yamlio import empty


def test(publication):
    urn, line = publication.metadata.get("urn"), publication.metadata.line_of("urn")
    if empty(urn):
        return  # another requirement asks for it
    if not isinstance(urn, str) or not urn.startswith("govstack:"):
        yield Finding(f"`urn` is `{urn}`, not `govstack:<class>…`", "metadata.yml", line)
    elif not URN.fullmatch(urn) and not replacement_of(urn):
        message = (
            f"`urn` is `{urn}`, not `govstack:<class>[:<node>]:<name>` or `govstack:<class>`, "
            "in lowercase letters, digits and hyphens"
        )
        if "<" in urn:
            message += "; replace the placeholder of the template"
        yield Finding(message, "metadata.yml", line)
