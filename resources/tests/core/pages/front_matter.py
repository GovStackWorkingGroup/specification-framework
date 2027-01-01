def test(publication):
    for page in publication.pages:
        if page.front_matter_fault:
            yield page.front_matter_fault
