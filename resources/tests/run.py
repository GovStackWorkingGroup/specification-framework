#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["markdown-it-py>=4.0,<5", "ruamel.yaml>=0.18"]
# ///
"""Runs the tests of the Specification Framework on a publication.

    uv run resources/tests/run.py <publication> [--format json]

Add `--tag v1.0.0` for a publication that is being released, and `--repository <owner>/<name>` when
the GitHub repository it is in is known.

Exit code: 0 when no test found a requirement that is not met, 1 when one did, 2 when a test failed
to run because of a fault of its own.
"""

import argparse
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from publication import NotRun, Publication  # noqa: E402
from publication.yamlio import load  # noqa: E402

MET, NOT_MET, NOT_RUN, ERROR = "met", "not met", "not run", "error"


def requirements(extension, option):
    """The requirements a publication of this type follows, each with its module and page."""
    folders = [ROOT / "modules/core"]
    waiting = [extension] if extension else []
    while waiting:
        folder = ROOT / "modules/extensions" / waiting.pop()
        if folder not in folders:
            folders.append(folder)
            waiting += _front_matter(folder / "introduction.md").get("requires") or []
    for folder in folders:
        for page in sorted((folder / "functionalities").glob("*.md")):
            place = {"module": folder.name, "functionality": page.stem}
            for item in _front_matter(page)["requirements"]:
                if item["status"] in ("DEPRECATED", "WITHDRAWN"):
                    continue
                if "options" not in item:
                    yield place | item
                for choice in item.get("options", ()):
                    if choice["key"] == option:
                        yield place | choice | {"level": item["level"]}


def _front_matter(path):
    return load(path.read_text("utf-8").split("---\n", 2)[1])


def run(publication, requirement):
    """The result of one requirement: what the test found, or why there is no answer."""
    test = requirement.get("test")
    if requirement["observability"] == "AUDITABLE":
        return NOT_RUN, "a reviewer judges this requirement", []
    if not isinstance(test, str):
        return NOT_RUN, "the requirement has no test yet", []
    try:
        spec = importlib.util.spec_from_file_location(Path(test).stem, ROOT / test)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # Text that several pages include would give the same finding once per page.
        findings = list(dict.fromkeys(module.test(publication)))
    except NotRun as reason:
        return NOT_RUN, str(reason), []
    except Exception as error:  # one broken test must not hide the results of the others
        return ERROR, f"{type(error).__name__}: {error}", []
    return NOT_MET if findings else MET, None, findings


def results(publication):
    for requirement in requirements(*publication.type):
        result, reason, findings = run(publication, requirement)
        fields = ("module", "functionality", "id", "statement", "level", "status", "test")
        yield {name: requirement.get(name) for name in fields} | {
            "result": result,
            "reason": reason,
            "findings": [vars(finding) for finding in findings],
        }


def main(arguments=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("publication", type=Path, help="the folder of a publication")
    parser.add_argument("--tag", help="the tag, when the publication is being released")
    parser.add_argument("--repository", help="the GitHub repository it is in, as <owner>/<name>")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    options = parser.parse_args(arguments)
    if not options.publication.is_dir():
        parser.error(f"{options.publication} is not a folder")
    found = list(results(Publication(options.publication, options.tag, options.repository)))
    sys.stdout.reconfigure(errors="backslashreplace")
    count = {
        name: sum(r["result"] == name for r in found) for name in (MET, NOT_MET, NOT_RUN, ERROR)
    }
    if options.format == "json":
        print(json.dumps({"results": found, "count": count}, ensure_ascii=False, indent=2))
    else:
        for item in found:
            if item["result"] in (NOT_MET, ERROR):
                print(f"{item['result'].upper()} ({item['level']}): {item['statement']}")
                print(f"  {item['reason']}\n" if item["reason"] else "", end="")
            for finding in item["findings"]:
                place = ":".join(str(x) for x in (finding["file"], finding["line"]) if x)
                print(
                    "  " + " ".join(f"{place + ': ' if place else ''}{finding['message']}".split())
                )
        print(", ".join(f"{number} {name}" for name, number in count.items()))
    return 2 if count[ERROR] else 1 if count[NOT_MET] else 0


if __name__ == "__main__":
    sys.exit(main())
