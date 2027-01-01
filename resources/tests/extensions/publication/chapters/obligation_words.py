import re

from publication import NotRun, markdown

OBLIGATION = re.compile(r"\b(SHALL NOT|SHALL|MUST|REQUIRED)\b")


def test(publication):
    if publication.type[1] != "reference-architecture":
        raise NotRun("a reviewer judges whom the obligation words of this publication bind")
    for page in publication.pages:
        for token, index in markdown.inline(page.tokens):
            if token.type == "text" and (match := OBLIGATION.search(token.content)):
                message = f"`{match[1]}` states a requirement; a reference architecture has none"
                yield page.finding(message, index)
