def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        if item.parent is not None and item.is_choice:
            yield item.finding("an option has no options of its own")
