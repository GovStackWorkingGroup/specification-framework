import re

from publication import Finding

KEYS = {"title", "status", "authors", "references"}
FUNCTIONALITY_KEYS = KEYS | {
    *("description", "realises", "conformance", "extension", "requirements"),
    *("cardinality", "option_of", "applies_when", "applies_when_all"),
}
EXTENSION_KEYS = KEYS | {"id", "description", "requires", "role", "reference_architecture"}


def test(publication):
    for page in publication.pages:
        accepted = _accepted(publication, page.path)
        for key in page.front_matter:
            # Another requirement says which publications can have `requirements`.
            if key == "requirements" and publication.extension == "publication":
                continue
            if key not in accepted:
                line = page.front_matter.line_of(key)
                yield Finding(f"unknown front matter key `{key}`", page.path, line)


def _accepted(publication, path):
    if publication.may_be_specification:
        if publication.is_functionality(path):
            return FUNCTIONALITY_KEYS
        if re.fullmatch(r"modules/extensions/[^/]+/introduction\.md", path):
            return EXTENSION_KEYS
        if path == "modules/core/introduction.md":
            return KEYS | {"description"}
    return KEYS
