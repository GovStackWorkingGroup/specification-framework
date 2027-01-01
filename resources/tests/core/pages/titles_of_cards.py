from publication import markdown
from publication.pages import title_of
from publication.tags import body


def test(publication):
    for page in publication.pages:
        for tag in page.tags.walk():
            url = tag.get("url")
            if tag.name != "content-ref" or not url:
                continue
            target = page.local(url, tag.index)
            path = target.path if target else None
            title = title_of(publication, path) if path and path.endswith(".md") else None
            if title is None and not _has_link_text(body(tag, page.lines)):
                message = f"the card for `{url}` has no title: put a link with a text in its body"
                yield page.finding(message, tag.index)


def _has_link_text(text):
    inside = False
    for token, _ in markdown.inline(markdown.parse(text)):
        if token.type == "link_open":
            inside = True
        elif token.type == "link_close":
            inside = False
        elif inside and token.content.strip():
            return True
    return False
