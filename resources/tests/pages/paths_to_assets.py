from publication.pages import INCLUDE


def test(publication):
    for page in publication.pages:
        for target in page.targets:
            if target.kind == INCLUDE or ".gitbook" in target.text.split("/"):
                continue
            path = target.path
            if path and path.startswith("assets/") and not target.text.startswith("/"):
                yield target.finding(f"`{target.text}` is relative to the page; write `/{path}`")
