from publication.pages import LINK


def test(publication):
    for page in publication.pages:
        for target in page.targets:
            path = target.path
            if target.kind != LINK or path is None or not path.endswith(".md"):
                continue
            if path.startswith("assets/") or ".gitbook" in target.text.split("/"):
                continue
            if path != page.path and path not in publication.toc.listed:
                message = f"`{target.text}` is not listed in `toc.yml`, so the link will break"
                yield target.finding(message)
