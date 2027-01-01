from publication import Finding
from publication.yamlio import YList


def test(publication):
    toc = publication.toc
    for module in toc.modules:
        if f"modules/{module.title}/introduction.md" not in publication.files:
            continue
        pages = module.pages if isinstance(module.pages, YList) else []
        if toc.is_module(module.title) and (not pages or pages[0] != "introduction.md"):
            message = f"`introduction.md` is not the first page of the module `{module.title}`"
            yield Finding(message, "toc.yml", module.line)
