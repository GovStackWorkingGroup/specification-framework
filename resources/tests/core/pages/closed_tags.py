from publication.tags import UNCLOSED


def test(publication):
    for page in publication.pages:
        for kind, message, index in page.tag_faults:
            if kind == UNCLOSED:
                yield page.finding(message, index)
