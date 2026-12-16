---
title: Specification Maturity
status: draft
authors:
  - name: Nico Lueck
references:
  - ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering
  - OpenAPI Specification 3.1.0, OpenAPI Initiative
  - Gherkin Reference, Cucumber <https://cucumber.io/docs/gherkin/reference/>
---

A Building Block specification is written by volunteers who know their domain, and not every Working Group can specify everything at once. This chapter lets a specification grow in steps. Specification maturity says how far a specification is developed, on one scale from 0 to 3, and which files, sections, fields and classifiers are mandatory at each level. Each level adds to the levels below it, so nothing is written twice.

For each level, two tables say what is mandatory. *Files and sections* lists the files a specification contains and the sections inside them. *Fields and classifiers* lists the values set inside those files: in `metadata.yml`, in the front matter of the modules' introductions and functionality files, and in each requirement. A dash means that nothing inside the file is mandatory at that level.

The other chapters of this framework describe what each file, section, field and classifier holds. Whether it is mandatory, and from which maturity, is set in this chapter only.

Maturity describes the **specification**, not a software solution. How a software solution is assessed against a specification is set in *Conformance* (`chapters/conformance.md`). Always write "specification maturity 2", or "maturity 2" where the context is clear. On its own, "level" means the `level` classifier of a requirement, `REQUIRED` or `RECOMMENDED` (`chapters/requirements.md`).

# The levels

| Maturity | Scope | Answers | Adds |
|---|---|---|---|
| 0 None | — | — | The specification does not yet meet maturity 1 |
| 1 Functional scope | What the Building Block does | Why it exists, where its boundary sits, which functionalities it has and what each requirement demands | The introduction files, the modules' introductions, the functionality files, and requirements with their classifiers |
| 2 Interface scope | How others reach it | Who the Building Block deals with, which interfaces cross its boundary, and the contract of each | The *Actors relevant for testing* and *Interfaces* sections, the `contract` and `api_operation_id` fields, and an OpenAPI contract with examples for the Service API |
| 3 Testing scope | How conformance is shown | How a software solution proves that it meets each requirement | Test scenarios for the requirements, referenced in their `test` field |

Rules:

1. The levels are cumulative. A specification has the highest maturity whose mandatory content it holds together with that of every level below. Content mandatory from one level stays mandatory at every level above it.
2. Content may be written before the level that makes it mandatory. It becomes binding for the maturity only at that level. A check that depends on optional content, such as a check on the `interaction` classifier, applies only to the requirements that carry it.
3. A condition, given in brackets after an item, limits it to the specifications, modules or requirements it applies to. An item whose condition does not hold is not needed at any level.
4. "Written explicitly" means the classifier is set even when its value is the default. Writing a classifier's default explicitly does not change the requirement (`chapters/requirements.md`, *Classifiers*).
5. Maturity is declared for the specification as a whole, not per module, functionality or requirement.
6. Maturity does not limit the testing of a single requirement. A requirement that has a test scenario can be tested before the specification reaches maturity 3.

At maturity 1 there is no common API: a software solution meets the requirements in its own API design. From maturity 2 the specification has a common contract. A software solution still meets the requirements in its own design; whether it offers the operations of the contract in the contract's shape is shown by API operations conformance (`chapters/conformance.md`).

# Maturity 1: Functional scope

Maturity 1 is the baseline. Every specification reaches it before it is published. It describes what the Building Block does, in terms a domain expert can write and review.

## Files and sections

| File | Mandatory sections |
|---|---|
| `metadata.yml` | — |
| `authors.yml` | — |
| `toc.yml` | — |
| `introduction/purpose.md` | *Value*, *Place in larger systems* |
| `introduction/scope.md` | *Subject and applicability*, *Covered*, *Not covered*, *Ownership* |
| `introduction/technical_overview.md` | *Market assessment*, *Core and extensions*, with *What a conformance claim looks like* and *How the core and extensions divide the capabilities* (when the specification has extensions) |
| `introduction/terminology.yml` | — |
| `introduction/references.md` | — |
| `modules/core/introduction.md` | *What the core guarantees*, *Example use cases*, *Functionalities* with the functionality map |
| `modules/extensions/<id>/introduction.md` (for each extension) | *Why choose this extension?*, *Example use cases*, *Functionalities* with the functionality map |
| One functionality file per functionality, in the `functionalities/` folder of its module | Body: a description of the functionality and its workflows |

## Fields and classifiers

| File | Mandatory fields and classifiers |
|---|---|
| `metadata.yml` | `name`, `abstract`, `url`, `repository`, `urn`, `owner_group`, `versions`, `capabilities`, `maturity` |
| `modules/core/introduction.md`, front matter | `title`, `description` |
| `modules/extensions/<id>/introduction.md`, front matter (for each extension) | `id`, `status`, `title`, `description` |
| Functionality file, front matter | `title`, `description`, `realises`, `conformance`, `extension` (when `conformance` is `EXTENSION`) |
| Functionality file, each published requirement | `id`, `status`, `statement` passing the checklist of *Writing the statement* (`chapters/requirements.md`); `level`, `observability` and `mutability`, each written explicitly; `documentation`, listing the evidence a vendor produces (when `observability` is `AUDITABLE`) |

The checklist in *Writing the statement* already asks for `observability` before a requirement is ready for review, so a new specification starts at maturity 1. A specification written before the classifiers existed stays at maturity 0 until its requirements carry them.

At maturity 1, a requirement that others call through the Service API states what the Building Block software offers, without naming an operation. Its `api_operation_id` stays empty until the contract exists.

Maturity 1 is done when every item in both tables is present, and the checks before publication in `chapters/introductory_chapters.md` pass.

# Maturity 2: Interface scope

Maturity 2 describes how others reach the Building Block: who it deals with, which interfaces cross its boundary, and the contract that governs each of them.

## Files and sections

| File | Mandatory sections and content |
|---|---|
| `modules/core/introduction.md` | *Actors relevant for testing*, *Interfaces* |
| `modules/extensions/<id>/introduction.md` (for each extension that adds actors or interfaces to those of the core) | *Actors relevant for testing*, *Interfaces* |
| `resources/api.yml` (when the Building Block offers a Service API, and no domain standard defines it) | An OpenAPI contract with examples, passing the lint ruleset of the API Ruleset (see *The OpenAPI contract*) |
| `introduction/references.md` (when a well-established domain standard defines the Service API) | An entry for the standard and its version, instead of `resources/api.yml` (see *Referencing a domain standard instead*) |

## Fields and classifiers

| File | Mandatory fields and classifiers |
|---|---|
| Functionality file, each published requirement | `contract`, naming where the contract is defined (when the requirement is met at an interface whose contract is defined outside this specification); `api_operation_id`, naming an operation of the contract or of the domain standard (when others call the requirement through the Service API) |

A specification whose Building Block offers no Service API reaches maturity 2 through the *Actors relevant for testing* and *Interfaces* sections and the `contract` field. It writes no OpenAPI contract.

## The OpenAPI contract

The contract in `resources/api.yml` is one OpenAPI document for the whole Service API of the specification. It follows the API Ruleset of the cross-functional requirements (`govstack:spec:cfr`), and passes the lint ruleset that comes with it.

The API Ruleset sets the minimum elements of a contract. They include:

- the version of the OpenAPI Specification;
- an `operationId` for every operation;
- a summary and a description in plain language for every operation, written so that a domain expert can check them against the requirements;
- which fields are required and which are optional, and the format of each field;
- the error responses, in the format the API Ruleset prescribes;
- examples for every operation: at least one request and response for each of its outcomes, that is success, each refusal and each pending result, using synthetic data only.

Every requirement that others call through the Service API names its operation in `api_operation_id`, and that operation exists in `resources/api.yml`. The link is made only in the requirement; the compiler shows it in both directions when the specification is rendered.

A technical contributor usually drafts the contract with AI, from the requirements and the API Ruleset. A domain expert of the Working Group checks that each operation's description says what its requirements say.

## Referencing a domain standard instead

Where a well-established domain standard already defines the API, a specification reaches maturity 2 by referencing the standard instead of writing its own contract. It then states:

- the standard and its version;
- the options, formats and subsets of the standard a software solution supports;
- which operation of the standard each requirement names in `api_operation_id`.

The standard's own schema is referenced, never copied.

## Maturity 2 is done when

- Every actor in the functionality map of a module appears in its *Actors relevant for testing* table, and every interface in its *Interfaces* table is realised by at least one requirement.
- Every requirement whose contract is defined elsewhere names it in `contract`.
- For a Service API: the contract passes the lint ruleset of the API Ruleset, every example validates against it, every requirement that others call through it names an operation that exists in it, and every operation is named by at least one requirement.
- A domain expert of the Working Group has signed off the operation descriptions.

# Maturity 3: Testing scope

Maturity 3 describes how a software solution shows that it meets the requirements.

## Files and sections

| File | Mandatory content |
|---|---|
| `resources/tests/` | At least one test scenario in Given/When/Then form for each published requirement (when the requirement is `REQUIRED` and `OBSERVABLE`) |

## Fields and classifiers

| File | Mandatory fields and classifiers |
|---|---|
| Functionality file, each published requirement | `test`, listing its scenarios (when the requirement is `REQUIRED` and `OBSERVABLE`) |

Where a requirement carries the optional `interaction` classifier, it tells the test author where a tester has to stand, and which harness a scenario needs: a client, a stand-in for a counterpart, a simulator, reference hardware or sample files (`chapters/requirements.md`, *Interaction types*).

## Test scenarios

A test scenario says, in plain language, how to show that a software solution meets one requirement. Scenarios are written in Given/When/Then form, so that a domain expert can approve them without reading code, and a test harness can run them where a script can check the outcome.

Rules:

1. One scenario tests exactly one requirement. A requirement usually needs several: one for success, one for each way it can be refused, and one for each pending result.
2. A scenario for a requirement that others call through the Service API names the operation of the contract it calls.
3. `AUDITABLE` requirements need no scenario. The evidence listed in their `documentation` already says what is inspected.

Maturity 3 is done when every published `REQUIRED` `OBSERVABLE` requirement has at least one scenario, and a domain expert of the Working Group has approved the scenarios.

# Optional at every level

A specification may contain the following at any maturity. They never decide its maturity.

## Files and sections

| File | Optional sections and content |
|---|---|
| `ADR/` | Decision records |
| `assets/` | Images and other assets |
| `introduction/scope.md` | *Relationships* |
| Functionality file | Body: data structures. From maturity 2, the contract carries the schemas of the Service API |
| `resources/tests/` | Test scenarios for `RECOMMENDED` requirements |
| `resources/skills.md` | — |

## Fields and classifiers

| File | Optional fields and classifiers |
|---|---|
| `modules/extensions/<id>/introduction.md`, front matter | `requires`, `role`, `reference_architecture` |
| Functionality file, each requirement | `interaction`; `documentation`: conditions and constraints |

# Moving up

- **Maturity 1** is reached by every specification before publication.
- **Maturity 2** is reached for a foundational Building Block, or when there is a demand signal. The Technical Committee names the foundational Building Blocks once. A demand signal names a country or funder, a timeline and a contributor. A Working Group that cannot write a contract of the required quality leaves the Service API to its requirements, and stays at maturity 1.
- **Maturity 3** is reached as the Working Group writes test scenarios, once the specification has maturity 2.

A specification declares its maturity in `metadata.yml`:

```yaml
maturity: 1 # 0, 1, 2, 3
```

How raising the maturity affects the version of a specification is set out in *Versioning and Change Documentation* (`chapters/versioning_and_change_documentation.md`, *Maturity changes*).

# Existing specifications

An existing specification takes the maturity its content supports:

- **Requirements without classifiers:** maturity 0, until every published requirement carries `level`, `observability` and `mutability`.
- **An OpenAPI document that passes the lint ruleset of the API Ruleset:** counts towards maturity 2, once every requirement that others call through the Service API names an operation in it and its examples meet the API Ruleset.
- **An OpenAPI document that does not pass:** the document is kept as input for a revised contract. The specification stays at maturity 1 until the contract passes.
