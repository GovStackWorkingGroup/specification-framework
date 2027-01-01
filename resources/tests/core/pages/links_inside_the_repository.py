from publication.pages import OUTSIDE


def test(publication):
    for page in publication.pages:
        for target in page.targets:
            if target.fault == OUTSIDE:
                yield target.finding(f"`{target.text}` points outside the repository")
