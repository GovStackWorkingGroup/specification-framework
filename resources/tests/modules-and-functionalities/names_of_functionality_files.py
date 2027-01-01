from publication import Finding
from publication.names import KEBAB_CASE, better_name, message


def test(publication):
    for path in sorted(filter(publication.is_functionality, publication.files)):
        if better := better_name(path, KEBAB_CASE):
            yield Finding(message(path, KEBAB_CASE, better), path)
