from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for file in specification.functionalities:
        if empty(file.get("description")):
            yield file.finding("the functionality has no `description`", "description")
