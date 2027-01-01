from publication import Finding
from publication.names import SNAKE_CASE, better_name, message


def test(publication):
    for entry in publication.toc.pages:
        if entry.is_folder:
            continue
        # Functionality files have names of their own, which another requirement covers.
        if publication.may_be_specification and publication.is_functionality(entry.path):
            continue
        if better := better_name(entry.path, SNAKE_CASE):
            yield Finding(message(entry.path, SNAKE_CASE, better), "toc.yml", entry.line)
