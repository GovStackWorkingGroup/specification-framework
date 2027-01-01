from publication import Finding


def test(publication):
    seen = set()
    for entry in publication.toc.entries:
        if entry.is_page and entry.path in seen:
            yield Finding(f"`{entry.path}` is listed twice", "toc.yml", entry.line)
        elif entry.is_page:
            seen.add(entry.path)
