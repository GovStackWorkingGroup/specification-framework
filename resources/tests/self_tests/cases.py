"""What each test has to find, or not, when one thing changes in a valid publication.

A case is a publication, its changes, and the result. A change names a file, and gives its new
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
    return BB, {"introduction/overview.md": f"---\ntitle: Overview\n---\n{body}\n"} | files, result


TAB = '{% tab title="A" %}\nx\n{% endtab %}\n'
STEP = "{% step %}\nx\n{% endstep %}\n"
HINT = "{% hint %}\nx\n{% endhint %}\n"
CODEOWNERS, WORKFLOW = ".github/CODEOWNERS", ".github/workflows/compile.yml"
A_FILE = "modules/core/functionalities/functionality-a.md"
REFERENCES = "introduction/references.yml"
MODULES = "  modules:\n    - core:\n"
EXTENSION = "modules/extensions/extension-a/introduction.md"

CASES = {
    "repository-and-compilation": {
        "required_files": [
            (BB, {name: None}, NOT_MET) for name in ("metadata.yml", "authors.yml", "toc.yml")
        ],
        "required_folders": [(BB, {"ADR/.keep": None}, NOT_MET)],
        "no_other_files_at_the_root": [(BB, {"notes.txt": ""}, NOT_MET)],
        "no_other_folders_at_the_root": [
            (BB, {"drafts/page.md": ""}, NOT_MET),
            (BB, {".vscode/settings.json": ""}, MET),
        ],
        "names_of_listed_files": [
            (BB, listed("New-Page.md")[1] | {"resources/New-Page.md": ""}, NOT_MET),
            (BB, {"resources/api/Second API.json": ""}, MET),
        ],
        "table_of_contents_file": [
            (BB, {"toc.yml": "pages: []\n"}, NOT_MET),
            (BB, {"toc.yml": "toc: [\n"}, NOT_MET),
            (BB, {"toc.yml": None}, NOT_RUN),
        ],
        "sections_of_the_type": [
            (BB, {"toc.yml": ("  resources:\n", "  annex: [page.md]\n  resources:\n")}, NOT_MET),
            (BB, {"toc.yml": ("  modules:\n", "  chapters: [page.md]\n  modules:\n")}, NOT_MET),
        ],
        "introduction_has_a_page": [toc(introduction="[]")],
        "body_has_a_page": [toc(body="[]")],
        "listed_pages_exist": [
            listed("no_page.md"),
            listed("no_folder/"),
            (BB, {"toc.yml": "toc: [\n"}, NOT_RUN),
        ],
        "pages_listed_once": [listed("./guide.md")],
        "paths_inside_their_section": [listed("../README.md")],
        "formats_of_pages": [listed("data.yml"), listed("data.csv")],
        "every_file_is_listed": [
            (BB, {"resources/extra.md": ""}, NOT_MET),
            (BB, {"resources/api/second.json": ""}, MET),
            page('{% include "/resources/extra.md" %}', MET, **{"resources/extra.md": "x\n"}),
        ],
        "subsections_in_the_body": [
            listed("More: [page.md]"),
            toc(body="[{Steps: [{Before: [first_chapter.md]}]}]"),
        ],
        "subsections_have_a_title_and_a_page": [toc(body="[{Steps: []}]")],
        "titles_of_subsections": [toc(body="[{A: [first_chapter.md]}, {A: [last_chapter.md]}]")],
        "owner_of_the_metadata": [
            (BB, {CODEOWNERS: None}, NOT_MET),
            (BB, {CODEOWNERS: "* @example/team\n"}, NOT_MET),
        ],
        "compile_workflow": [
            (BB, {WORKFLOW: None}, NOT_MET),
            (BB, {WORKFLOW: ("types: [published]", "types: [created]")}, NOT_MET),
        ],
        "release_tag": [(BB, {"tag": "v9.9.9"}, NOT_MET), (BB, {}, NOT_RUN)],
    },
    "metadata-and-authors": {
        "metadata_file": [
            (BB, {"metadata.yml": "name: [\n"}, NOT_MET),
            (BB, {"metadata.yml": "- name\n"}, NOT_MET),
            (BB, {"metadata.yml": None}, NOT_RUN),
        ],
        "required_metadata": [metadata("name: Example\n", "name:\n")],
        "unknown_metadata": [
            metadata("name: Example\n", "name: Example\nmaturity: 1\n"),
            metadata("    latest: true\n", "    latest: true\n    color: red\n"),
        ],
        "name_without_type": [metadata("name: Example\n", "name: Example Building Block\n")],
        "repository_url": [metadata("repository: https:", "repository: http:")],
        "url_of_the_publication": [metadata("url:\n", "url: http://example.org\n")],
        "repository_it_is_compiled_from": [
            (BB, {"name": "GovStackWorkingGroup/other"}, NOT_MET),
            (BB, {"name": "GovStackWorkingGroup/example"}, MET),
            (BB, {}, NOT_RUN),
        ],
        "path_of_the_url": [metadata("url:\n", "url: https://example.org/wrong/\n")],
        "owner_group": [metadata("govstack:wg:example", "example")],
        "form_of_the_urn": [metadata("spec:bb:example", "spec:bb:Example")],
        "retired_namespaces": [metadata("govstack:spec:bb:", "govstack:bb:")],
        "type_of_the_urn": [metadata("spec:bb:example", "other:example")],
        "publication_namespaces": [metadata("spec:bb:example", "spec:other")],
        "publication_path": [metadata("spec:bb:example", "terminology:example")],
        "list_of_versions": [(BB, {"metadata.yml": "versions: []\n"}, NOT_MET)],
        "versions_listed_once": [metadata("version: 1.0.0", "version: 1.1.0")],
        "fields_of_a_version": [metadata("    release_date: 2026-06\n", "")],
        "release_dates": [metadata("2025-11-20", "2025-02-30")],
        "latest_version": [metadata("    latest: true\n", "")],
        "latest_only_when_true": [metadata("2025-11-20\n", "2025-11-20\n    latest: false\n")],
        "version_numbers": [metadata("version: 1.0.0", "version: v1")],
        "no_url_suffix": [metadata("2025-11-20\n", "2025-11-20\n    url_suffix: /x\n")],
        "list_of_authors": [
            (BB, {"authors.yml": "authors: []\n"}, NOT_MET),
            (BB, {"authors.yml": None}, NOT_RUN),
        ],
        "fields_of_an_author": [authors("    roles: [Author]\n", "")],
        "person_identifiers": [authors("person:example-author", "person:Example")],
        "authors_listed_once": [
            (
                BB,
                {
                    "authors.yml": "authors:\n"
                    + "  - {name: A, roles: [Author], urn: govstack:person:a}\n" * 2
                },
                NOT_MET,
            )
        ],
        "identifiers_from_names": [
            authors("person:example-author", "person:other"),
            (BB, {"authors.yml": ("person:example-author", "person:example-author-2")}, MET),
        ],
        "urls_of_authors": [authors("url:\n", "url: example.org\n")],
        "unknown_author_keys": [authors("url:\n", "email:\n")],
        "roles": [authors("[Author]", "[Boss]")],
    },
    "pages": {
        "encoding": [(BB, {"resources/guide.md": b"# Gu\xefde\n"}, NOT_MET)],
        "front_matter": [
            (BB, {"resources/guide.md": "---\ntitle: G\n# Guide\n"}, NOT_MET),
            (BB, {"resources/guide.md": "---\na: [\n---\nText.\n"}, NOT_MET),
        ],
        "titles": [(BB, {"resources/guide.md": "Text.\n"}, NOT_MET)],
        "unknown_front_matter": [
            (BB, {"resources/guide.md": "---\ntitle: G\nnote: x\n---\n"}, NOT_MET)
        ],
        "links_to_existing_files": [
            page("[x](gone.md)"),
            page("[x](/resources/guide.md)", MET),
            page("`[x](gone.md)`", MET),
        ],
        "links_inside_the_repository": [page("[x](../../other.md)")],
        "links_to_listed_pages": [page("[x](../README.md)")],
        "images_in_assets": [
            page("![x](/resources/api/a.png)", **{"resources/api/a.png": ""}),
            page("![x](../.gitbook/assets/a.png)", **{".gitbook/assets/a.png": ""}),
        ],
        "paths_to_assets": [page("![x](../assets/a.png)", **{"assets/a.png": ""})],
        "closed_tags": [page("{% hint %}\nNote."), page("{% endhint %}")],
        "required_attributes": [page("{% embed %}")],
        "accepted_attributes": [
            page('{% raw color="red" %}\nx\n{% endraw %}'),
            page('{% hint style="loud" %}\nx\n{% endhint %}'),
            page('{% code overflow="x" %}\n```\na\n```\n{% endcode %}'),
        ],
        "accepted_tags": [
            page("{% abstract %}\nx\n{% endabstract %}"),
            page("{% columns %}\nx\n{% endcolumns %}"),
            page("Use {% hint %} here."),
            page("{% raw %}\nUse {% hint %} here.\n{% endraw %}", MET),
        ],
        "nested_hints": [page("{% hint %}\n" + HINT + "{% endhint %}")],
        "tabs": [page("{% tabs %}\nLoose.\n" + TAB + "{% endtabs %}"), page(TAB)],
        "titles_of_tabs": [page("{% tabs %}\n" + TAB * 2 + "{% endtabs %}")],
        "steps": [page("{% stepper %}\nLoose.\n" + STEP + "{% endstepper %}"), page(STEP)],
        "code_blocks": [page("{% code %}\nText.\n{% endcode %}")],
        "titles_of_cards": [
            page('{% content-ref url="https://example.org" %}'),
            page('{% content-ref url="/resources/guide.md" %}', MET),
        ],
        "embeds": [page('{% embed url="http://example.org" %}')],
        "includes": [
            page('{% include "/toc.yml" %}'),
            page('{% include "/introduction/overview.md" %}'),
        ],
        "included_pages": [page('{% include "/resources/guide.md" %}')],
    },
    "terms-and-references": {
        "references_file": [(BB, {REFERENCES: "- RFC 2119\n"}, NOT_MET)],
        "groups_of_references": [
            (BB, {REFERENCES: "Standards:\n"}, NOT_MET),
            (BB, {REFERENCES: "a: [\n"}, NOT_RUN),
        ],
    },
    "modules-and-functionalities": {
        "requirements_in_modules": [(BB, {"requirements/a.md": "# A\n"}, NOT_MET)],
        "modules_as_the_only_body": [
            (
                BB,
                {"toc.yml": ("  modules:\n", "  chapters: [a.md]\n  modules:\n")}
                | {"chapters/a.md": "# A\n"},
                NOT_MET,
            )
        ],
        "earlier_requirements_folder": [
            (
                BB,
                {"modules/core/introduction.md": None, A_FILE: None, "requirements/a.md": "# A\n"},
                NOT_MET,
            )
        ],
        "names_of_functionality_files": [
            (BB, {"modules/core/functionalities/Second_One.md": ""}, NOT_MET)
        ],
        "modules_listed_once": [
            (BB, {EXTENSION: "# A\n"}, NOT_MET),
            (BB, {"toc.yml": (MODULES, "  modules:\n    - loose.md\n    - core:\n")}, NOT_MET),
            (BB, {"toc.yml": (MODULES, "  modules:\n    - other: [a.md]\n    - core:\n")}, NOT_MET),
        ],
        "core_listed_first": [
            (
                BB,
                {
                    EXTENSION: "# A\n",
                    "toc.yml": (
                        MODULES,
                        "  modules:\n    - extensions/extension-a: [introduction.md]\n"
                        "    - core:\n",
                    ),
                },
                NOT_MET,
            )
        ],
        "introduction_of_a_module_first": [
            (BB, {"toc.yml": ("        - introduction.md\n", "")}, NOT_MET)
        ],
    },
    "chapters": {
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
