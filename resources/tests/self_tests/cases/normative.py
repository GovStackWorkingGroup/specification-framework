"""The cases of the tests in `extensions/normative/`."""

from .changes import (
    A_FILE,
    BB,
    EXTENSION,
    MET,
    MODULES,
    NOT_MET,
    NOT_RUN,
    OPENAPI,
    choice,
    extension,
    functionality,
    option,
    requirement,
)

CASES = {
    "extensions/normative/purpose-scope-and-technical-overview": {
        "introduction_files": [
            (BB, {"toc.yml": ("    - scope.md\n", "")}, NOT_MET),
            (
                BB,
                {
                    "toc.yml": (
                        "    - purpose.md\n    - scope.md\n",
                        "    - scope.md\n    - purpose.md\n",
                    )
                },
                NOT_MET,
            ),
        ],
    },
    "extensions/normative/modules-and-functionalities": {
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
        "only_core_and_extensions": [
            (BB, {"modules/other/a.md": ""}, NOT_MET),
            (BB, {"modules/core/introduction.md": None, A_FILE: None} | extension(), NOT_MET),
        ],
        "only_folders_of_extensions": [(BB, {"modules/extensions/a.md": ""}, NOT_MET)],
        "names_of_extension_folders": [(BB, extension(folder="Extension_A"), NOT_MET)],
        "functionalities_in_every_module": [(BB, {EXTENSION: "# A\n"}, NOT_MET)],
        "introduction_of_every_module": [(BB, {"modules/core/introduction.md": None}, NOT_MET)],
        "functionalities_in_their_folder": [
            (BB, {"modules/core/a.md": ""}, NOT_MET),
            (BB, {"modules/core/functionalities/more/a.md": ""}, NOT_MET),
        ],
        "fields_of_an_extension": [
            (BB, {EXTENSION: "---\nid: extension-a\ntitle: E\n---\n"}, NOT_MET),
            (BB, extension(), MET),
        ],
        "extension_ids": [(BB, extension("id: other"), NOT_MET)],
        "titles_of_extensions": [
            (BB, extension() | extension("id: extension-b", folder="extension-b"), NOT_MET)
        ],
        "status_of_extensions": [(BB, extension("status: READY"), NOT_MET)],
        "required_extensions": [
            (BB, extension("requires: [other]"), NOT_MET),
            (BB, extension("requires: [extension-a]"), NOT_MET),
            (BB, {"modules/core/introduction.md": "---\nrequires: [a]\n---\n"}, NOT_MET),
            (
                BB,
                extension("requires: [extension-b]") | extension("id: b", folder="extension-b"),
                MET,
            ),
        ],
        "published_extensions_require_published_ones": [
            (
                BB,
                extension("status: PUBLISHED\nrequires: [extension-b]")
                | extension("status: DRAFT", folder="extension-b"),
                NOT_MET,
            )
        ],
        "role_and_reference_architecture": [
            (BB, extension("role: [a]"), NOT_MET),
            (BB, extension("reference_architecture: wallet"), NOT_MET),
        ],
        "fields_of_the_core": [
            (
                BB,
                {"modules/core/introduction.md": ("title: Core\n", "title: Core\nid: a\n")},
                NOT_MET,
            )
        ],
        "extensions_declared_in_introductions": [
            (BB, {"metadata.yml": ("versions:\n", "extensions: []\nversions:\n")}, NOT_MET),
            (BB, extension("type: EXTENSION"), NOT_MET),
        ],
        "published_extensions_have_requirements": [
            (BB, extension("status: PUBLISHED"), NOT_MET),
            (BB, extension("status: PUBLISHED", requirement(id=1, status="PUBLISHED")), MET),
        ],
        "capabilities_of_a_functionality": [
            (BB, {A_FILE: ("[example-capability]", "[]")}, NOT_MET),
            (BB, {A_FILE: ("[example-capability]", "[other]")}, NOT_MET),
        ],
        "realised_capabilities": [(BB, {A_FILE: ("[example-capability]", "[]")}, NOT_MET)],
        "fields_of_a_functionality": [
            (BB, {A_FILE: ("title: Functionality A\n", "")}, NOT_MET),
            (BB, {A_FILE: ("requirements: []\n", "")}, NOT_MET),
        ],
        "titles_of_functionalities": [
            (
                BB,
                extension() | {A_FILE: ("title: Functionality A", "title: Functionality B")},
                NOT_MET,
            )
        ],
        "descriptions_of_functionalities": [
            (BB, {A_FILE: ("description: What functionality A does.\n", "")}, NOT_MET)
        ],
        "module_of_a_functionality": [
            functionality(extra="conformance: EXTENSION\nextension: extension-a\n"),
            (BB, extension(), MET),
        ],
    },
    "extensions/normative/requirements": {
        "statements": [
            functionality(requirement(statement="")),
            functionality(requirement(statement="The Example shows an item. It hides another.")),
        ],
        "published_requirements_of_extensions": [
            (BB, extension("status: DRAFT", requirement(id=1, status="PUBLISHED")), NOT_RUN),
            (BB, extension(), MET),
        ],
        "tests_exist": [
            functionality(requirement(test="resources/tests/none.feature")),
            functionality(requirement(test="other.feature")),
            (*functionality(requirement(test="resources/guide.md"))[:2], MET),
        ],
        "vague_terms": [
            functionality(requirement(statement="The Example is user-friendly.")),
            (*functionality(requirement(statement="The Example shows something."))[:2], MET),
        ],
        "obligation_words_and_level": [
            functionality(requirement(statement="The Example MAY show an item.")),
            (*functionality(requirement(statement="The Example MUST show an item."))[:2], MET),
        ],
        "conditions_in_statements": [
            functionality(requirement(statement="When asked, the Example shows an item."))
        ],
        "values_of_classifiers": [functionality(requirement(mutability="FROZEN"))],
        "explicit_classifiers": [
            functionality(requirement(mutability=None)),
            (*functionality(choice())[:2], MET),
        ],
        "evidence": [functionality(requirement(observability="AUDITABLE"))],
        "numbers_and_status": [
            functionality(requirement(id=1)),
            functionality(requirement(status="ACCEPTED")),
            functionality(requirement(status="ACCEPTED", id="A1")),
            (*functionality(requirement(status="ACCEPTED", id=1))[:2], MET),
        ],
        "ids_used_once": [
            functionality("\n".join([requirement(status="ACCEPTED", id=1)] * 2)),
        ],
        "choices": [
            functionality(choice(option())),
            functionality(choice(select=None)),
            functionality(requirement(select="{min: 1}")),
            (*functionality(choice())[:2], MET),
        ],
        "number_of_options_to_meet": [
            functionality(choice(select="{min: 3}")),
            functionality(choice(select="{min: 1, max: 2}")),
        ],
        "fields_of_a_choice": [functionality(choice(interaction="EVENT"))],
        "level_of_options": [
            functionality(requirement(level="OPTION")),
            functionality(choice(option(level="REQUIRED"), option(key="b"))),
        ],
        "nested_options": [functionality(choice(option(select="{min: 1}"), option(key="b")))],
        "numbers_of_options": [
            functionality(choice(option(id="2.1"), option(key="b"), id=1)),
            (*functionality(choice(option(id="1.1"), option(key="b"), id=1))[:2], MET),
        ],
        "keys_of_options": [
            functionality(choice(option(), option())),
            functionality(choice(option(key="A_1"), option())),
        ],
        "extensions_of_options": [
            functionality(choice(option(extension="other"), option(key="b"))),
            functionality(
                choice(option(extension="extension-a", interaction="EVENT"), option(key="b")),
                **extension(),
            ),
        ],
        "operations_of_service_apis": [functionality(requirement(interaction="SERVICE_API"))],
        "operations_exist": [
            functionality(requirement(api_operation_id="getItem")),
            (
                *functionality(
                    requirement(api_operation_id="getItem"),
                    **{"resources/api/a.yaml": OPENAPI},
                )[:2],
                MET,
            ),
        ],
    },
}
