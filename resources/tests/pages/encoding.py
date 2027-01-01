from publication import Finding


def test(publication):
    for entry in publication.toc.pages:
        if entry.path.endswith(".md"):
            try:
                publication.read(entry.path)
            except UnicodeDecodeError:
                yield Finding(f"`{entry.path}` is not valid UTF-8", entry.path)
