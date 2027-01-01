"""How a case is written.

A case says what a test has to find, or not, when something changes in a valid publication.

It is a publication, its changes, and the result. A change names a file, and gives its new
content, None to remove it, or a pair of texts to replace the first by the second. `tag` and `name`
are given to the tests as options.
"""

BB, GUIDE, RA = "building-block", "guide", "reference-architecture"
MET, NOT_MET, NOT_RUN = "met", "not met", "not run"
LAST = "    - guide.md\n"  # the last entry of toc.yml


def metadata(old, new):
    return BB, {"metadata.yml": (old, new)}, NOT_MET


def authors(old, new):
    return BB, {"authors.yml": (old, new)}, NOT_MET


def listed(entry):
    """An entry added at the end of toc.yml."""
    return BB, {"toc.yml": (LAST, f"{LAST}    - {entry}\n")}, NOT_MET


def toc(introduction="[overview.md]", body="[first_chapter.md]", resources="[guide.md]"):
    text = f"toc:\n  introduction: {introduction}\n  chapters: {body}\n  resources: {resources}\n"
    return GUIDE, {"toc.yml": text}, NOT_MET


def page(body, result=NOT_MET, **files):
    return BB, {"introduction/purpose.md": f"---\ntitle: Purpose\n---\n{body}\n"} | files, result


TAB = '{% tab title="A" %}\nx\n{% endtab %}\n'
STEP = "{% step %}\nx\n{% endstep %}\n"
HINT = "{% hint %}\nx\n{% endhint %}\n"
CODEOWNERS, WORKFLOW = ".github/CODEOWNERS", ".github/workflows/compile.yml"
A_FILE = "modules/core/functionalities/functionality-a.md"
REFERENCES, TERMS = "introduction/references.yml", "introduction/terminology.yml"
MODULES = "  modules:\n    - core:\n"
EXTENSION = "modules/extensions/extension-a/introduction.md"
OPENAPI = "openapi: 3.1.0\npaths:\n  /items:\n    get:\n      operationId: getItem\n"


def functionality(requirements="", extra="", **files):
    """Functionality A of the core, with these requirements."""
    text = (
        "---\ntitle: Functionality A\ndescription: What it does.\n"
        f"realises: [example-capability]\n{extra}requirements:\n{requirements or '  []'}\n---\n"
    )
    return BB, {A_FILE: text} | files, NOT_MET


def requirement(**fields):
    """One requirement, valid until a field changes. None removes a field."""
    fields = {
        "id": "",
        "status": "DRAFT",
        "level": "REQUIRED",
        "observability": "OBSERVABLE",
        "mutability": "EXTENSIBLE",
        "statement": "The Example shows an item.",
    } | fields
    lines = [f"{key}: {value}" for key, value in fields.items() if value is not None]
    return "  - " + "\n    ".join(lines)


def option(**fields):
    fields = {"key": "a", "level": "OPTION"} | fields
    return requirement(**fields).replace("\n    ", "\n        ").replace("  - ", "      - ", 1)


def choice(*options, **fields):
    """A requirement that is met by meeting one of its options."""
    options = options or (option(key="a"), option(key="b"))
    fields = {"observability": None, "select": "{min: 1}"} | fields
    return requirement(**fields) + "\n    options:\n" + "\n".join(options)


def extension(front="", requirements="  []", folder="extension-a", **files):
    """An extension beside the core, with one functionality."""
    front = front or "id: extension-a\nstatus: DRAFT"
    path = f"modules/extensions/{folder}"
    return {
        f"{path}/introduction.md": f"---\ntitle: E\ndescription: An extension.\n{front}\n---\n",
        f"{path}/functionalities/functionality-b.md": (
            "---\ntitle: Functionality B\ndescription: What it does.\n"
            "realises: [example-capability]\nconformance: EXTENSION\n"
            f"extension: {folder}\nrequirements:\n{requirements}\n---\n"
        ),
    } | files
