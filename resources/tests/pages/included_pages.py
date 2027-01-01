def test(publication):
    for page in publication.pages:
        for target in page.included:
            if target.path in publication.toc.listed:
                message = f"`{target.path}` is also listed in `toc.yml`, so its text appears twice"
                yield target.finding(message)
