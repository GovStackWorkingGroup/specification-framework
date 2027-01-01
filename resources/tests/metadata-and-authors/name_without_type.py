from publication import Finding
from publication.namespaces import namespace_of


def test(publication):
    metadata = publication.metadata
    urn, name = metadata.get("urn"), metadata.get("name")
    namespace = namespace_of(urn) if isinstance(urn, str) else None
    if not namespace or not isinstance(name, str):
        return
    for type_name in namespace.type_names:
        if name.strip().lower().endswith(type_name.lower()):
            message = (
                f"`name` ends with the publication type, `{type_name}`; "
                "the compiler adds it to the title"
            )
            yield Finding(message, "metadata.yml", metadata.line_of("name"))
            return
