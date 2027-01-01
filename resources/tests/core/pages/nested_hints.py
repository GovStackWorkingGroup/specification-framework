def test(publication):
    for page in publication.pages:
        for tag in page.tags.walk():
            if tag.name == "hint" and any(outer.name == "hint" for outer in tag.parents):
                yield page.finding("a hint is inside another hint", tag.index)
