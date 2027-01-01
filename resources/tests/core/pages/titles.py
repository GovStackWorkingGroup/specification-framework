from publication import Finding


def test(publication):
    for page in publication.pages:
        # Without its front matter, whether the page has a title is not known.
        if page.front_matter_read and page.title is None:
            message = "the page has no `title` and no level-1 heading; its file name is used"
            yield Finding(message, page.path, 1)
