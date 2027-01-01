from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        extension = item.get("extension")
        if item.parent is None or empty(extension):
            continue
        if extension not in specification.extension_ids:
            yield item.finding(f"`{extension}` is not an extension here", "extension")
        for key in ("interaction", "api_operation_id", "test"):
            if not empty(item.get(key)):
                message = f"the option has `{key}`, but the tests of its extension verify it"
                yield item.finding(message, key)
