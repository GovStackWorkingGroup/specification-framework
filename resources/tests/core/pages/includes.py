def test(publication):
    for page in publication.pages:
        yield from page.include_faults
