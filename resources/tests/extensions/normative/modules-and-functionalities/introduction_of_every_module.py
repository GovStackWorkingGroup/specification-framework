from publication import Finding


def test(publication):
    specification = publication.specification
    for module in specification.modules:
        if module not in specification.introductions:
            yield Finding(publication.missing(f"{module}/introduction.md"), module)
