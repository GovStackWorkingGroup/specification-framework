from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for choice in specification.choices:
        for key in ("interaction", "api_operation_id", "test"):
            if not empty(choice.get(key)):
                message = f"a choice has no `{key}`: it is met by meeting its options"
                yield choice.finding(message, key)
