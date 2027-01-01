import re

from publication.yamlio import YMap


def test(publication):
    specification = publication.specification
    for choice in specification.choices:
        select = choice.get("select")
        if "select" not in choice.data:
            continue  # another requirement asks for it
        if not isinstance(select, YMap):
            yield choice.finding("`select` is not a map with `min`", "select")
            continue
        least = select.get("min")
        if least is not None and not (
            re.fullmatch(r"[1-9]\d*", str(least)) and int(least) <= len(choice.options)
        ):
            message = f"`min` is `{least}`, and there are {len(choice.options)} options"
            yield choice.finding(message, "select")
        for key in select:
            if key != "min":
                message = f"`select` has `{key}`; it sets only the least number of options to meet"
                yield choice.finding(message, "select")
