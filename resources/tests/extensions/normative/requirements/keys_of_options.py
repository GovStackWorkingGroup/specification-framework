import re

from publication.yamlio import empty


def test(publication):
    specification = publication.specification
    seen = set(specification.extension_ids)
    for item in specification.requirements:
        key = item.get("key")
        if item.parent is None or empty(key):
            continue
        if not re.fullmatch(r"[a-z0-9-]+", str(key)):
            message = f"`key` is `{key}`, not lowercase letters, digits and hyphens"
            yield item.finding(message, "key")
        if key in seen:
            yield item.finding(f"`{key}` names another option, or an extension", "key")
        seen.add(key)
