from publication.tags import misplaced


def test(publication):
    for page in publication.pages:
        for message, index in misplaced(page.tags, page.lines, "tabs", "tab"):
            yield page.finding(message, index)
