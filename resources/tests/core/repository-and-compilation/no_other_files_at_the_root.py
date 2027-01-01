from publication import Finding

FILES = {"metadata.yml", "authors.yml", "toc.yml"}
FILES |= {"README.md", "LICENSE", "CHANGELOG.md", "RELEASE_NOTES.md"}


def test(publication):
    for name in sorted(publication.files):
        if "/" not in name and not name.startswith(".") and name not in FILES:
            yield Finding(f"`{name}` is not in the repository layout", name)
