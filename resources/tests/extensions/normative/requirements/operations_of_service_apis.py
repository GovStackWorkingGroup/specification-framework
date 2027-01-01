from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        if item.get("interaction") == "SERVICE_API" and empty(item.get("api_operation_id")):
            message = (
                "the `interaction` is `SERVICE_API`, and `api_operation_id` names no operation"
            )
            yield item.finding(message, "api_operation_id")
