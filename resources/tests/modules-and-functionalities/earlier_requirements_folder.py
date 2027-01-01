from publication import Finding


def test(publication):
    if "requirements" in publication.folders and "modules" not in publication.folders:
        yield Finding(
            "`requirements/` is replaced by `modules/` (ARCH-ADR-7). Moving its files into "
            "`modules/core/functionalities/`, with a `modules/core/introduction.md`, changes "
            "no requirement and is a patch release"
        )
