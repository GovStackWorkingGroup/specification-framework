from publication import Finding


def test(publication):
    specification = publication.specification
    metadata = publication.metadata
    if "extensions" in metadata:
        message = (
            "`extensions` is ignored: each extension is declared in "
            "`modules/extensions/<id>/introduction.md`"
        )
        yield Finding(message, "metadata.yml", metadata.line_of("extensions"))
    for file in specification.introductions.values():
        if "type" in file.front_matter:
            message = "`type` is ignored: the folder says if a module is the core or an extension"
            yield file.finding(message, "type")
