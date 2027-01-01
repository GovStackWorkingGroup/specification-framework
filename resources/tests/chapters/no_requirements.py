from publication import Finding


def test(publication):
    for page in publication.pages:
        if "requirements" in page.front_matter:
            message = "the page has `requirements`; only a specification states them"
            yield Finding(message, page.path, page.front_matter.line_of("requirements"))
