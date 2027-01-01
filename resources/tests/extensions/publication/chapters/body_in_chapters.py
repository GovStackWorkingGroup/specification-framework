from publication import Finding


def test(publication):
    if "chapters" not in publication.folders:
        yield Finding("the folder `chapters/` is missing")
