"""The cases of the tests in `extensions/publication/`."""

from .changes import GUIDE, MET, NOT_MET, NOT_RUN, RA

CASES = {
    "extensions/publication/chapters": {
        "body_in_chapters": [
            (GUIDE, {"chapters/first_chapter.md": None, "chapters/last_chapter.md": None}, NOT_MET)
        ],
        "no_capabilities": [
            (GUIDE, {"metadata.yml": ("versions:\n", "capabilities: []\nversions:\n")}, NOT_MET)
        ],
        "no_requirements": [
            (GUIDE, {"resources/guide.md": "---\ntitle: G\nrequirements: []\n---\n"}, NOT_MET)
        ],
        "obligation_words": [
            (RA, {"chapters/first_chapter.md": "# First\n\nIt MUST work.\n"}, NOT_MET),
            (RA, {"chapters/first_chapter.md": "# First\n\nIt works.\n"}, MET),
            (GUIDE, {}, NOT_RUN),
        ],
    },
}
