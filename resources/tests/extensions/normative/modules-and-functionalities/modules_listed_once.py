from publication import Finding
from publication.yamlio import YList, YMap


def test(publication):
    toc = publication.toc
    modules = toc.sections.get("modules")
    if not isinstance(modules, YList):
        return
    for entry, line in zip(modules, modules.lines, strict=True):
        if not isinstance(entry, YMap):
            yield Finding(f"`{entry}` is not a module; list it under one", "toc.yml", line)
    listed = set()
    for module in toc.modules:
        title = module.title
        if isinstance(module.pages, YList) and module.pages and not toc.is_module(title):
            message = f"`{title}` is not `core` or `extensions/<id>` for a folder in `modules/`"
            yield Finding(message, "toc.yml", module.line)
        if title in listed:
            message = f"the module `{title}` is listed more than once"
            yield Finding(message, "toc.yml", module.line)
        listed.add(title)
    for folder in sorted(_folders(publication) - listed):
        message = f"the module `modules/{folder}/` is not listed"
        yield Finding(message, "toc.yml", toc.sections.line_of("modules"))


def _folders(publication):
    for_extensions = "modules/extensions/"
    found = {"core"} if "modules/core" in publication.folders else set()
    return found | {
        "extensions/" + name.removeprefix(for_extensions).split("/")[0]
        for name in publication.folders
        if name.startswith(for_extensions)
    }
