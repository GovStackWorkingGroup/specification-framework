from publication import Finding


def test(publication):
    for name in publication.under("modules/extensions"):
        if name.count("/") == 2 and not name.endswith("/.keep"):
            yield Finding(f"`{name}` is not in the folder of an extension", name)
