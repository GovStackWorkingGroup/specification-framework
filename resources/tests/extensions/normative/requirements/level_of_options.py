def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        level = item.get("level")
        if item.parent is not None and level != "OPTION":
            yield item.finding(f"an option has the level `OPTION`, not `{level}`", "level")
        elif item.parent is None and level == "OPTION":
            yield item.finding("only an option has the level `OPTION`", "level")
