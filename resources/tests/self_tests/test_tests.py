"""Every test, on a valid publication with one thing changed."""

import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

import run  # noqa: E402
from publication import Publication  # noqa: E402

PAGE = "repository-and-compilation"
BB, GUIDE = "building-block", "guide"
LAST = "    - guide.md\n"  # the last line of toc.yml
MET, NOT_MET, NOT_RUN = run.MET, run.NOT_MET, run.NOT_RUN


def toc(introduction="[overview.md]", body="[first_chapter.md]", resources="[guide.md]"):
    return f"toc:\n  introduction: {introduction}\n  chapters: {body}\n  resources: {resources}\n"


# The test, the publication, what changes in it, and the result. A change is the new content of a
# file, None to remove it, or text to add at the end of toc.yml.
CASES = [
    *(
        ("required_files", BB, {name: None}, NOT_MET)
        for name in ("metadata.yml", "authors.yml", "toc.yml")
    ),
    ("required_folders", BB, {"ADR/.keep": None}, NOT_MET),
    ("no_other_files_at_the_root", BB, {"notes.txt": ""}, NOT_MET),
    ("no_other_folders_at_the_root", BB, {"drafts/page.md": ""}, NOT_MET),
    ("no_other_folders_at_the_root", BB, {".vscode/settings.json": ""}, MET),
    (
        "names_of_listed_files",
        BB,
        {"resources/Second-Page.md": "", "+": "    - Second-Page.md\n"},
        NOT_MET,
    ),
    ("names_of_listed_files", BB, {"resources/api/Second API.json": ""}, MET),
    ("table_of_contents_file", BB, {"toc.yml": "pages: []\n"}, NOT_MET),
    ("table_of_contents_file", BB, {"toc.yml": "toc: [\n"}, NOT_MET),
    ("table_of_contents_file", BB, {"toc.yml": None}, NOT_RUN),
    ("sections_of_the_type", BB, {"+": "  annex: [page.md]\n"}, NOT_MET),
    ("sections_of_the_type", BB, {"+": "  chapters: [page.md]\n"}, NOT_MET),
    ("introduction_has_a_page", GUIDE, {"toc.yml": toc(introduction="[]")}, NOT_MET),
    ("body_has_a_page", GUIDE, {"toc.yml": toc(body="[]")}, NOT_MET),
    ("listed_pages_exist", BB, {"+": "    - no_page.md\n"}, NOT_MET),
    ("listed_pages_exist", BB, {"+": "    - no_folder/\n"}, NOT_MET),
    ("listed_pages_exist", BB, {"toc.yml": "toc: [\n"}, NOT_RUN),
    ("pages_listed_once", BB, {"+": "    - ./guide.md\n"}, NOT_MET),
    ("paths_inside_their_section", BB, {"+": "    - ../README.md\n"}, NOT_MET),
    ("formats_of_pages", BB, {"+": "    - data.yml\n"}, NOT_MET),
    ("formats_of_pages", BB, {"+": "    - data.csv\n"}, NOT_MET),
    ("every_file_is_listed", BB, {"resources/extra.md": ""}, NOT_MET),
    ("every_file_is_listed", BB, {"resources/api/second.json": ""}, MET),
    (
        "every_file_is_listed",
        BB,
        {"resources/extra.md": "", "resources/guide.md": '# G\n\n{% include "extra.md" %}\n'},
        MET,
    ),
    ("subsections_in_the_body", BB, {"+": "    - More: [page.md]\n"}, NOT_MET),
    (
        "subsections_in_the_body",
        GUIDE,
        {"toc.yml": toc(body="[{Steps: [{Before: [first_chapter.md]}]}]")},
        NOT_MET,
    ),
    ("subsections_have_a_title_and_a_page", GUIDE, {"toc.yml": toc(body="[{Steps: []}]")}, NOT_MET),
    (
        "titles_of_subsections",
        GUIDE,
        {"toc.yml": toc(body="[{A: [first_chapter.md]}, {A: [last_chapter.md]}]")},
        NOT_MET,
    ),
    ("owner_of_the_metadata", BB, {".github/CODEOWNERS": None}, NOT_MET),
    ("owner_of_the_metadata", BB, {".github/CODEOWNERS": "* @example/team\n"}, NOT_MET),
    ("compile_workflow", BB, {".github/workflows/compile.yml": None}, NOT_MET),
    ("compile_workflow", BB, {".github/workflows/compile.yml": "on: pull_request\n"}, NOT_MET),
    ("release_tag", BB, {"tag": "v9.9.9"}, NOT_MET),
    ("release_tag", BB, {"tag": "v1.1.0"}, MET),
    ("release_tag", BB, {}, NOT_RUN),
]


def results(publication):
    return {r["test"]: r["result"] for r in run.results(publication) if isinstance(r["test"], str)}


@pytest.mark.parametrize("name, base, changes, expected", CASES)
def test_case(name, base, changes, expected, tmp_path):
    root = shutil.copytree(HERE / "publications" / base, tmp_path / "publication")
    tag = changes.get("tag")
    for path, text in changes.items():
        if path == "+":
            with open(root / "toc.yml", "a", encoding="utf-8") as file:
                file.write(text)
        elif text is None:
            (root / path).unlink()
        elif path != "tag":
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(text, "utf-8")
    assert results(Publication(root, tag))[f"resources/tests/{PAGE}/{name}.py"] == expected


@pytest.mark.parametrize("base", [BB, GUIDE])
def test_the_examples_meet_every_requirement(base):
    found = results(Publication(HERE / "publications" / base, "v1.1.0"))
    assert set(found.values()) == {MET}


def test_every_test_belongs_to_a_requirement_and_has_a_case_it_finds():
    files = {path.stem for path in (HERE.parent / PAGE).glob("*.py")}
    named = {Path(test).stem for test in results(Publication(HERE / "publications" / BB))}
    assert files == named
    assert files == {name for name, _, _, expected in CASES if expected == NOT_MET}
