def test(publication):
    specification = publication.specification
    for choice in specification.choices:
        if "select" not in choice.data:
            yield choice.finding("the requirement has `options`, and no `select`", "options")
        elif "options" not in choice.data:
            yield choice.finding("the requirement has `select`, and no `options`", "select")
        elif len(choice.options) < 2:
            yield choice.finding("a choice has at least two options", "options")
