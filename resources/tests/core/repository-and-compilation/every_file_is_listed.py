import posixpath

from publication import Finding
from publication.toc import SECTIONS


def test(publication):
    entries = publication.toc.pages
    folders = tuple(f"{entry.path}/" for entry in entries if entry.is_folder)
    included = {target.path for page in publication.pages for target in page.included}
    covered = publication.toc.listed | included
    for section in SECTIONS:
        for name in publication.under(section):
            if name in covered or name.startswith(folders) or posixpath.basename(name) == ".keep":
                continue
            yield Finding(f"`{name}` is not listed in `toc.yml`, so it is not rendered", name)
