"""Every test, on the cases in cases/."""

import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
sys.path[:0] = [str(HERE), str(HERE.parent)]

import run  # noqa: E402
from cases import BB, CASES, GUIDE, MET, NOT_MET, NOT_RUN, RA  # noqa: E402
from publication import Publication  # noqa: E402

OPTIONS = {"tag": "v1.1.0", "name": "GovStackWorkingGroup/example"}


def example(name, folder):
    """A copy of a valid publication. A reference architecture is the guide with another `urn`."""
    root = shutil.copytree(HERE / "publications" / (GUIDE if name == RA else name), folder)
    if name == RA:
        change(root / "metadata.yml", ("govstack:guide:", "govstack:ra:"))
    return root


def change(file, new):
    if new is None:
        file.unlink()
        return
    if isinstance(new, tuple):
        text = file.read_text("utf-8")
        assert text.count(new[0]) >= 1, f"{new[0]!r} is not in {file.name}"
        new = text.replace(new[0], new[1], 1)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_bytes(new if isinstance(new, bytes) else new.encode())


def results(publication):
    return {r["test"]: r["result"] for r in run.results(publication) if r["test"]}


@pytest.mark.parametrize(
    "test, case",
    [
        pytest.param(f"resources/tests/{page}/{name}.py", case, id=f"{name}-{number}")
        for page, tests in CASES.items()
        for name, cases in tests.items()
        for number, case in enumerate(cases, 1)
    ],
)
def test_case(test, case, tmp_path):
    name, changes, expected = case
    root = example(name, tmp_path / "publication")
    options = {key: value for key, value in changes.items() if key in OPTIONS}
    for path, new in changes.items():
        if path not in options:
            change(root / path, new)
    found = results(Publication(root, **options))
    assert found[test] == expected
    assert run.ERROR not in found.values()


@pytest.mark.parametrize("name", [BB, GUIDE, RA])
def test_the_examples_meet_every_requirement(name, tmp_path):
    found = results(Publication(example(name, tmp_path / "publication"), **OPTIONS))
    # In a guide, a reviewer judges the obligation words.
    unknown = {test for test, result in found.items() if result == NOT_RUN}
    assert {Path(test).stem for test in unknown} == (
        {"obligation_words"} if name == GUIDE else set()
    )
    assert set(found.values()) <= {MET, NOT_RUN}


def test_every_test_belongs_to_one_requirement():
    files = [
        str(path.relative_to(run.ROOT))
        for folder in ("core", "extensions")
        for path in (HERE.parent / folder).rglob("*.py")
    ]
    named = []
    for page in (run.ROOT / "modules").rglob("functionalities/*.md"):
        for item in run._front_matter(page)["requirements"]:
            named += [x["test"] for x in (item, *item.get("options", ())) if x.get("test")]
    assert sorted(named) == sorted(files)


def test_every_test_has_a_case_it_must_find():
    for page, tests in CASES.items():
        assert set(tests) == {path.stem for path in (HERE.parent / page).glob("*.py")}
        for name, cases in tests.items():
            # This one needs the last released version to find anything, and says so.
            wanted = NOT_RUN if name == "published_requirements_of_extensions" else NOT_MET
            assert wanted in [result for _, _, result in cases], name
