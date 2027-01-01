import re


def test(publication):
    for page in publication.pages:
        for tag in page.tags.walk():
            url = tag.get("url")
            if tag.name == "embed" and url and not re.fullmatch(r"https://[^\s/]+\S*", url):
                yield page.finding(f"`url` is `{url}`, not an absolute https URL", tag.index)
