from publication import Finding


def test(publication):
    specification = publication.specification
    for module in specification.modules:
        for name in publication.under(module):
            inside = name.removeprefix(f"{module}/")
            direct = inside.startswith("functionalities/") and inside.count("/") == 1
            if name.endswith(".md") and inside != "introduction.md" and not direct:
                message = f"`{name}` is not directly in `{module}/functionalities/`"
                yield Finding(message, name)
