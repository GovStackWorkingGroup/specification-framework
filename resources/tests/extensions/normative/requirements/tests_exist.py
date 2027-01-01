from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        test = item.get("test")
        if empty(test):
            continue
        if not isinstance(test, str) or not test.startswith("resources/"):
            yield item.finding(f"`test` is `{test}`, not a path in `resources/`", "test")
        elif test not in publication.files:
            yield item.finding(publication.missing(test), "test")
