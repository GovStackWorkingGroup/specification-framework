"""The type of a publication, which its `urn` gives (Technical Overview, *Which rules apply*)."""

# The extension for each `urn`, and the option for its type. The first match applies. A pattern that
# ends in "<name>" matches one name, and one that ends in ":" everything below it.
EXTENSIONS = {
    "govstack:process": ("publication", "process"),
    "govstack:ra:<name>": ("publication", "reference-architecture"),
    "govstack:spec": ("normative", "specification-framework"),
    "govstack:spec:cfr": ("normative", "cross-functional-requirements"),
    "govstack:spec:bb:<name>": ("normative", "building-block"),
    "govstack:spec:": ("normative", None),
    "govstack:guide:<name>": ("publication", "guide"),
    "govstack:terminology": ("publication", "terminology"),
    "govstack:terminology:": ("publication", "terminology"),
}


def _matches(urn: str, prefix: str) -> bool:
    if prefix.endswith(":"):
        name = urn.removeprefix(prefix)
        return name != urn and name != "" and ":" not in name
    return urn == prefix


def type_of(urn: str) -> tuple[str | None, str | None]:
    """The extension a publication follows, and the option for its type."""
    for pattern, rules in EXTENSIONS.items():
        if pattern.endswith("<name>"):
            matched = _matches(urn, pattern.removesuffix("<name>"))
        elif pattern.endswith(":"):
            matched = urn.startswith(pattern) and urn != pattern
        else:
            matched = urn == pattern
        if matched:
            return rules
    return None, None
