from publication import Finding

FOLDERS = {"ADR", "assets", "introduction", "resources", "chapters", "modules"}


def test(publication):
    # `requirements/` is the former name of `modules/`, which another requirement covers.
    accepted = FOLDERS | ({"requirements"} if "requirements" in publication.bodies else set())
    for folder in sorted(publication.folders):
        if "/" not in folder and not folder.startswith(".") and folder not in accepted:
            yield Finding(f"`{folder}/` is not in the repository layout")
