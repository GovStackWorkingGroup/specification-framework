from publication.tags import misplaced


def test(publication):
    for page in publication.pages:
        for message, index in misplaced(page.tags, page.lines, "stepper", "step"):
            yield page.finding(message, index)
