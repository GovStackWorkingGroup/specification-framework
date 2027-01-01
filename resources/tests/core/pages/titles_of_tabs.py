def test(publication):
    for page in publication.pages:
        for tabs in page.tags.walk():
            titles = set()
            for tab in tabs.children if tabs.name == "tabs" else ():
                title = tab.get("title")
                if title and title in titles:
                    yield page.finding(f"two tabs have the title `{title}`", tab.index)
                titles.add(title)
