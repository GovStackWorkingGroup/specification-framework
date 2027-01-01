from publication.tags import KINDS


def test(publication):
    for page in publication.pages:
        for tag in page.tags.walk():
            for name in KINDS[tag.name].required:
                if not tag.get(name):
                    yield page.finding(f"the tag `{tag.name}` has no `{name}`", tag.index)
