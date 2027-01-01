from publication.pages import IMAGE, INCLUDE


def test(publication):
    for page in publication.pages:
        for target in page.targets:
            if target.kind == INCLUDE:
                continue
            if ".gitbook" in target.text.split("/"):
                message = f"`{target.text}` is under `.gitbook/`; move the file to `assets/`"
                yield target.finding(message)
            elif target.kind == IMAGE and target.path and not target.path.startswith("assets/"):
                yield target.finding(f"`{target.text}` is not under `assets/`")
