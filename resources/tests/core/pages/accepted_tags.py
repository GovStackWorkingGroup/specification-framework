from publication import markdown
from publication.tags import UNACCEPTED


def test(publication):
    for page in publication.pages:
        for kind, message, index in page.tag_faults:
            if kind == UNACCEPTED:
                yield page.finding(message, index)
        # Between `raw` and `endraw`, nothing is a tag.
        raw = [
            range(tag.index, tag.end + 1)
            for tag in page.tags.walk()
            if tag.name == "raw" and tag.end is not None
        ]
        for token, index in markdown.inline(page.tokens):
            if token.type != "text" or "{%" not in token.content:
                continue
            if not any(index in lines for lines in raw):
                message = (
                    '`{%` is not a tag here: a tag is alone on its line, with `key="value"` '
                    "attributes. Use `raw` if the text is meant literally"
                )
                yield page.finding(message, index)
