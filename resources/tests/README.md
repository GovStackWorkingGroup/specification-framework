# Tests of the Specification Framework

These tests check whether a GovStack publication meets the requirements in `modules/`. They need no particular test harness: a person, the GovStack compiler or a test bed can run them.

## Running the tests

With [uv](https://docs.astral.sh/uv/) installed, from the root of this repository:

```sh
uv run resources/tests/run.py ../bb-wallet
```

The tests only read the publication. Add `--tag v1.0.0` to test a release, `--repository <owner>/<name>` to compare the `repository` field with the repository it is in, and `--format json` for results that a program can read.

## Layout

| Path | Holds |
|---|---|
| `core/<functionality>/<name>.py` | The test of one requirement of the core, which names this file in its `test` field |
| `extensions/<extension>/<functionality>/<name>.py` | The same, for a requirement of an extension |
| `publication/` | The code that reads a publication, which the tests share. It makes no findings of its own, except on text that cannot be read |
| `run.py` | Runs the tests that apply to the type of a publication |
| `suite.yml` | How to run the tests, for a test harness |
| `self_tests/` | Tests of the tests, on small example publications |

## Writing a test

A test is a function `test(publication)` that yields a `Finding` for every place where the requirement is not met. If it yields nothing, the requirement is met.

```python
from publication import Finding


def test(publication):
    for entry in publication.toc.entries:
        if entry.leaves_folder:
            yield Finding("the path leaves its folder", "toc.yml", entry.line)
```

- A test does not decide how serious a finding is. That follows from the `level` and `status` of the requirement.
- A test that cannot tell raises `NotRun` with the reason, for example because `toc.yml` cannot be read.
- Add a case to `self_tests/cases/` that the test has to find. Run the cases with `uv run --no-project --with pytest --with ruamel.yaml --with markdown-it-py pytest resources/tests/self_tests`.

## Results

In JSON, each requirement that applies to the publication has one result:

| Field | Meaning |
|---|---|
| `module`, `functionality`, `id`, `statement`, `level`, `status`, `test` | The requirement, as in `modules/` |
| `result` | `met`, `not met`, `not run` or `error`. Only `met` means that the requirement is met |
| `reason` | Why a test did not run |
| `findings` | The places where the requirement is not met, each with a `message`, and a `file` and `line` if there is one |
