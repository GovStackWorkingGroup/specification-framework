from publication.yamlio import YList, empty


def test(publication):
    specification = publication.specification
    for file in specification.functionalities:
        if empty(file.get("title")):
            yield file.finding("the functionality has no `title`", "title")
        if not isinstance(file.get("requirements"), YList):
            yield file.finding("the functionality has no list of `requirements`", "requirements")
