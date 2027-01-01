from publication import Finding


def test(publication):
    for name in ("authors.yml", "metadata.yml", "toc.yml"):
        if name not in publication.files:
            yield Finding(publication.missing(name), name)
