from publication import Finding


def test(publication):
    for folder in ("ADR", "assets", "introduction", "resources"):
        if folder not in publication.folders:
            yield Finding(f"the folder `{folder}/` is missing; an empty one holds a `.keep` file")
