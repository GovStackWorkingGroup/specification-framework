from publication import markdown
from publication.tags import body


def test(publication):
    for page in publication.pages:
        for tag in page.tags.walk():
            if tag.name != "code" or tag.end is None:
                continue
            tokens = markdown.parse(body(tag, page.lines))
            if [token.type for token in tokens] != ["fence"]:
                message = "`code` does not hold exactly one fenced code block"
                yield page.finding(message, tag.index)
