import re


def test(publication):
    specification = publication.specification
    for item in specification.requirements:
        if re.match(r"(When|If)\b", str(item.get("statement") or "")):
            message = (
                "the statement begins with a condition. If it is a choice the software made, write "
                "the requirement in an extension; one on what happens at run time can stay"
            )
            yield item.finding(message, "statement")
