from publication import Finding


def test(publication):
    modules, earlier = "modules" in publication.folders, "requirements" in publication.folders
    if modules and earlier:
        yield Finding("`modules/` and `requirements/` both exist; keep one")
    elif not modules and not earlier:
        yield Finding("the folder `modules/` is missing")
