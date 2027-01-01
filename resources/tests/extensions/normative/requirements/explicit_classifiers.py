from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        for name in ("status", "level", "observability", "mutability"):
            # A choice is verified by counting its options.
            if empty(item.get(name)) and not (name == "observability" and item.is_choice):
                yield item.finding(f"the requirement has no `{name}`", name)
