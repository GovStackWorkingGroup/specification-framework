import re

from publication.specification import Requirement
from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    for choice in specification.choices:
        number = choice.get("id")
        for option in choice.options:
            found = option.get("id")
            if empty(found):
                continue
            if empty(number) or not re.fullmatch(
                rf"{re.escape(str(number))}\.[1-9]\d*", str(found)
            ):
                message = (
                    f"the option is `{found}`, and its requirement is `{number or 'not numbered'}`"
                )
                yield Requirement(choice.file, option, choice.data).finding(message, "id")
