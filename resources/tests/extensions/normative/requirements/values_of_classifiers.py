from publication.classifiers import VALUES
from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        for name, values in VALUES.items():
            value = item.get(name)
            if not empty(value) and value not in values:
                message = f"`{name}` is `{value}`, not one of {', '.join(values)}"
                yield item.finding(message, name)
