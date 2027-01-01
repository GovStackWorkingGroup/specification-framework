from publication.pages import MISSING


def test(publication):
    for page in publication.pages:
        for target in page.targets:
            if target.fault == MISSING:
                message = f"`{target.text}` points to a missing file: {page.missing(target)}"
                yield target.finding(message)
