from publication import Finding


def test(publication):
    for entry in publication.toc.entries:
        if entry.leaves_folder:
            message = f"`{entry.value}` is an absolute path or contains `..`"
            yield Finding(message, "toc.yml", entry.line)
