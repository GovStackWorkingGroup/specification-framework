from publication import Finding


def test(publication):
    modules = publication.toc.modules
    if modules and modules[0].title != "core":
        message = f"the first module is `{modules[0].title}`, not `core`"
        yield Finding(message, "toc.yml", modules[0].line)
