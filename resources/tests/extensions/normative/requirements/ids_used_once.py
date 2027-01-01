from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    seen = {}
    for item in specification.requirements:
        number = item.get("id")
        if empty(number):
            continue
        if number in seen:
            yield item.finding(f"`{seen[number]}` has a requirement `{number}` too", "id")
        seen.setdefault(number, item.file.path)
