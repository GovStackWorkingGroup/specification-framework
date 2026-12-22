---
title: Organise a specification's functionalities into a core and extensions
status: closed
date: 2026-11-22
updated:
  - date: 2026-12-22
    message: "Rules 3, 5 and 6 follow the Architecture Working Group's discussion of ARCH-ADR-9 on 2026-12-16. Autonomous means that a Building Block needs no other Building Block to work, not that its core conforms without extensions: a core may need at least one extension. Conditions (`applies_when`) are not adopted."
decision-makers:
  - Architecture Committee
consulted:
  - Architecture Working Group
  - Wallet Working Group
  - Payments Working Group
  - Document Management Working Group
  - GovStack Technical Committee
informed:
  - All Working Groups
  - GovMarket
---
<!-- markdownlint-disable-next-line MD025 -->
# Organise a specification's functionalities into a core and extensions

## Context and Problem Statement

A Building Block specification is organised by functionalities, one file each in `requirements/`. Today every functionality applies to every conformant software solution. GovMarket lists a software solution only if it meets 100% of the `REQUIRED` requirements of the specification, so every `REQUIRED` requirement in every functionality binds every product.

Three Working Groups have found that this does not match their domains.

### Payments: a core and separately assessed parts

The Payments Working Group is re-scoping its specification to better fit composability and compliance testing. One approach it is considering keeps a Payments Hub as the core, which every payment direction needs, and publishes the parts that not every deployment uses as separately assessed extensions of the same specification. That approach needs GovStack to define how an extension is named, versioned and assessed.

### Wallet: obligations towards a domain role

GovStack Building Blocks are autonomous. A Domain Reference Architecture carries no requirements, references Building Block specifications in one direction only, and "Obligations that a Building Block has towards a domain role belong in that Building Block specification" (`govstack-process/chapters/reference_architectures.md`, Part 5).

The Wallet Building Block performs the Credential Holder role in the Issuer-Holder-Verifier model. Its 2.0 reorganisation (`bb-wallet/research/2.0-requirements-reorganization-proposal.md`) sorts its requirements into two kinds:

* **Autonomous:** testable on the wallet alone. For example, keys in a secure environment, holder authentication, consent, removal of a credential, transaction logs.
* **Bound to the reference architecture:** they need an Issuer or a Verifier that follows a given protocol. For example, requesting credentials over OpenID4VCI, presenting over OpenID4VP, checking a status list or a trust list.

Both kinds belong in the Wallet specification. But if every functionality binds every product, the specification must either make every wallet implement every exchange of the reference architecture, or let a protocol choice decide whether a product is a wallet at all. The Wallet Working Group met the second case directly. Read against its autonomous requirements only, a crypto hardware wallet that holds no issued credential passes almost all of them, and is excluded only by a requirement whose single published option is OpenID4VCI (`bb-wallet/ADR/WALLET-TDR-2026-10-3.md` and the proposal above).

### Document Management: testing the model on a draft

The Document Management Working Group used its draft (`bb-file-management`) to test successive versions of this ADR:

| Draft | Model | What the test showed |
|---|---|---|
| v0.3 | A core and extensions, with `conformance` and `extension` fields on each functionality and `extensions` in `metadata.yml` | Works, but a reader cannot see which functionalities make up an extension without opening every file. The overview's functionality table repeats the fields and drifts from them |
| v0.4 | Three overlapping conformance profiles, each listing every functionality it requires; the two specialised profiles include the general one | A buyer reads the same functionalities in several profiles, and every change to the shared ones touches every profile |
| v0.5, v0.6 | Conformance modules: one core and two extensions that do not repeat it, declared in `metadata.yml` (with their functionalities) and described in a page per module in `conformance-modules/`; the functionality files stay in `requirements/` | The module page, written for a buyer and an assessor (why choose it, use cases, functionalities, actors, interfaces), is what readers open first. The overview's functionality table and its whole-Building-Block map become redundant. Membership is stated three times: in `metadata.yml`, on the module page and in `toc.yml`. `requirements/` holds functionality files, not requirements |

The test kept one core with extensions that add to it, and showed that each conformance profile needs a page of its own. It also showed that the profile, its page and its functionalities belong together on disk, so that membership is stated once.

### What the current model offers, and why it fails here

| Mechanism | Unit | Why it does not fit |
|---|---|---|
| `extends`, and profiles (`chapters/versioning_and_change_documentation.md`, *Extended specifications*) | A whole specification inherits another, and may tighten it | Too coarse. Each part would be a separate publication, owned by the same Working Group, with its own version and release, and a buyer would cite several documents for one product |
| `RECOMMENDED` | One requirement | Says the requirement may be skipped, and turns a whole capability into a quality score. A product that claims a capability must meet all of it, which `RECOMMENDED` cannot express |
| Variation points (ARCH-ADR-6) and conditional requirements (ARCH-ADR-9, not adopted) | One requirement and the requirements that depend on it | Expresses "at least one of" inside a functionality. It has no unit for "these functionalities, as a whole, are claimed or not", and a variation point has `min` of at least 1, so it cannot be skipped |

What is missing is the middle: **a named set of functionalities inside one specification that a software solution claims or does not claim, and must meet in full when it claims it.**

## Decision Drivers

* Building Blocks are autonomous. A software solution must be able to conform without any counterpart following the protocol of a particular domain
* Domain Reference Architectures carry no requirements. A Building Block's obligations towards a domain role must have a place in the Building Block specification
* Not every conformant product offers every capability of a Building Block, and some capabilities make sense only in some deployments
* GovMarket's rule must keep its meaning: whatever a software solution claims, it meets 100% of the `REQUIRED` requirements of
* A buyer must be able to cite precisely what they procure, in one identifier per Building Block
* One Working Group, one specification, one release cycle: the parts of a Building Block should not need separate publications
* Each fact is stated once. Which functionalities belong to which part must not be repeated in fields, lists and tables that can drift apart
* A reader deciding what to require, and an assessor planning tests, should find everything about one part in one place
* Folder and file names should say what they hold
* The model should fit ARCH-ADR-5 (status and level) and ARCH-ADR-6 (variation points), and work if ARCH-ADR-6 is not accepted
* The model should use established vocabulary rather than invent its own
* `extends`, profile and the new unit must not be confused with each other

## Considered Options

* **Option 1:** No new mechanism: mark non-core functionalities `RECOMMENDED`
* **Option 2:** Separate specifications: each non-core part is its own publication that `extends` the core specification
* **Option 3:** Core and extension classifiers: a `conformance` and `extension` field on each functionality, with extensions declared in `metadata.yml`
* **Option 4:** Reuse ARCH-ADR-6: model each extension as an option of a specification-level variation point with `min: 0`
* **Option 5:** Overlapping conformance profiles, each listing every functionality it requires
* **Option 6:** Conformance profiles declared in `metadata.yml`, with a page per profile and the functionality files in `requirements/`
* **Option 7:** Conformance profile folders: one folder per profile, holding its introduction and its functionality files, with a core profile and extension profiles

## Decision Outcome

Chosen option: **Option 7**, conformance profile folders, as amended by the Architecture Working Group on its call of 2026-11-25 and in the discussion that followed in #architecture.

The Working Group approved one core with extensions that add to it, each in a folder of its own with its introduction and its functionality files. Like Options 3 and 6, this keeps a Building Block in one publication, lets a buyer cite exactly what they procure, keeps GovMarket's 100% rule meaningful for everything a software solution claims, and gives obligations towards a domain role a defined place. It puts everything a reader needs about one part of the Building Block in one folder, and was tested on the Document Management draft.

The Working Group amended the proposal in four ways:

* The folder `conformance-profiles/` was not clear to readers. It is `modules/`, with `modules/core/` and `modules/extensions/<id>/`. The parts are called the core and extensions; "conformance profile" is no longer used.
* Whether a module is the core or an extension is given by its folder, so the `type` field is dropped.
* The `conformance` and `extension` fields of Option 3 are kept on functionality files, for the compiler and the compliance process. They must agree with the folder the file sits in, or the specification does not compile.
* Each extension declares an `id` and a lifecycle `status` in its introduction. The core has neither.

### Vocabulary

* **Core**: the functionalities that every conformant software solution meets. They are what makes a software solution an instance of the Building Block.
* **Extension**: a named set of one or more functionalities that a software solution may claim in addition to the core. A software solution that claims an extension meets it in full. An extension holds only what it adds to the core.
* **Core functionality** and **extension functionality**: a functionality that belongs to the core, or to one extension.
* **Autonomous**: said of a Building Block that needs no other Building Block to work. It is an attribute of the Building Block as a whole, with its extensions, not of its core.
* **Module**: the core, or one extension, as laid out in a folder under `modules/`.
* **Conformance declaration**: the list of extensions (and, under ARCH-ADR-6, options) a software solution claims. It is supplied with the software solution when it is assessed.

This is the structure of OGC 08-131r3, *The Specification Model — A Standard for Modular Specifications*, which organises a standard into a core and extensions, each a requirements class with a matching conformance class, and defines a profile separately.

The word "optional" is not used for extensions, for the reason given in ARCH-ADR-6: in GovStack usage it already means `RECOMMENDED`.

### Layout

The `requirements/` folder is replaced by `modules/`. It holds the core and one folder per extension:

```text
modules/
  core/
    introduction.md          # describes the core
    functionalities/
      functionality-a.md     # one file per functionality, as before
      functionality-b.md
  extensions/
    extension-x/             # the folder name is the id of the extension
      introduction.md        # declares and describes the extension
      functionalities/
        functionality-x.md
```

* The name of an extension's folder is its `id`, in kebab-case.
* A functionality's file sits in the `functionalities/` folder of its module.
* The folder that held functionality files is no longer called `requirements/`. The name now says what each level holds: modules, their introductions, their functionalities.

### Fields

Every functionality carries a `conformance` classifier. An extension functionality also names its extension:

```yaml
---
title: Functionality X
description: |
   <description from the business point of view>
conformance: EXTENSION # CORE, EXTENSION
extension: extension-x # id of the extension, the name of its folder; only when conformance is EXTENSION
requirements:
  - ...
---
```

`conformance` defaults to `CORE` when missing, so existing specifications stay valid.

Each extension is declared once, in the front matter of its `introduction.md`:

```yaml
---
id: extension-y # kebab-case; the name of the extension's folder
status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
title: Extension Y
description: <what a software solution that claims it can do that the core alone cannot>
requires: [extension-x] # ids of other extensions this one depends on
role: Role B, towards Role Q # optional
reference_architecture: govstack:ra:example # optional
---
```

`id` names the extension in conformance declarations, in `requires`, and in the `extension` field of its functionalities. `status` is described in *Extension status*. The core's `introduction.md` has a `title` and a `description` only: the core has no id and no status. `metadata.yml` has no `extensions` block.

`role` and `reference_architecture` place the extension for the reader, as *Place in larger systems* does for the whole Building Block. They do not import the reference architecture: the requirements of an extension cite their standards directly, and are complete without it. The one-way relationship between specifications and reference architectures is kept.

The folder of a functionality file and its `conformance` and `extension` fields say the same thing twice: the folder for the reader of the repository and the table of contents, the fields for the compiler and the compliance process. They must agree.

### Extension status

Every extension carries a `status`, with the lifecycle that ARCH-ADR-5 gives a requirement, applied to the extension as a whole.

**DRAFT -** the extension is being written. Its id, functionalities and declaration may change freely. This is the default when `status` is missing.

**CANDIDATE -** the authors consider the extension complete and have submitted it to the Working Group's review. The review checks that it is an extension and not core, that its functionalities stand together, and that its declaration is complete. A candidate that needs rework returns to `DRAFT`.

**ACCEPTED -** the Working Group has approved the extension, and it is merged to the default branch, but it is not yet in a released version. From acceptance its id is permanent: the folder is never renamed and the id is never reused.

**PUBLISHED -** an accepted extension that appears in a released version of the specification. Only a published extension can be claimed in a conformance declaration.

**DEPRECATED -** a published extension that can no longer be claimed in a new conformance declaration. It keeps its folder, id, declaration and requirements, so that a past claim can still be audited. If it becomes relevant again it is reinstated as `PUBLISHED` under its own id.

**WITHDRAWN -** an extension abandoned before it was ever published. One withdrawn as a draft or candidate may be deleted, and may be reopened as `DRAFT`. One withdrawn after acceptance keeps its folder, so that its id is never issued again, and is never reopened.

| From | To | When |
|---|---|---|
| `DRAFT` | `CANDIDATE` | the authors submit it for review |
| `DRAFT` | `WITHDRAWN` | the authors abandon it |
| `CANDIDATE` | `DRAFT` | the review returns it for rework |
| `CANDIDATE` | `WITHDRAWN` | the review rejects it |
| `CANDIDATE` | `ACCEPTED` | the review accepts it; its id becomes permanent |
| `WITHDRAWN` | `DRAFT` | an extension withdrawn before acceptance is reopened |
| `ACCEPTED` | `PUBLISHED` | a version of the specification containing it is released |
| `ACCEPTED` | `WITHDRAWN` | it is abandoned before release; its id is kept out of reuse |
| `PUBLISHED` | `DEPRECATED` | it is retired |
| `DEPRECATED` | `PUBLISHED` | it is reinstated under its own id, in a released version |

No other transition is permitted.

The status of an extension and the status of its requirements work together:

* A requirement in an extension takes part in compliance only when both the requirement and its extension are `PUBLISHED`.
* A requirement is `PUBLISHED` only in an extension that is `PUBLISHED` or `DEPRECATED`. When a version is released, an `ACCEPTED` extension and the `ACCEPTED` requirements in it become `PUBLISHED` together.
* The one exception is a requirement already published elsewhere, in the core or in another extension, and moved into an extension that is not yet published, in a major release. It keeps its `PUBLISHED` status, since a published requirement never returns to an unpublished one (ARCH-ADR-5), but it binds only once its new extension is published.
* A released version may contain extensions that are not yet published, so that implementations can experiment with them. They are marked as not normative, and cannot be claimed.
* Deprecating an extension does not change the status of its requirements. They stop binding because the extension can no longer be claimed.

### The introduction of a module, and the Technical Overview

The body of `introduction.md` describes the module for a buyer and an assessor: why choose it, *Example use cases*, *Functionalities* (a table and a functionality map of the module), and optionally *Actors relevant for testing* and *Interfaces*. An extension's introduction refers to the core's for the core's actors and interfaces.

The Technical Overview no longer lists the functionalities, draws the whole functionality map, or holds the actor and interface tables: those move into the introductions. It keeps the *Market assessment*, and explains the core and extensions as a whole in one table (module, conformance, functionalities, requires, suited to), followed by what a conformance claim looks like for the kinds of system surveyed, and how the core and extensions divide the capabilities.

### Rules

1. A specification has a core of at least one functionality. A specification without extensions has only the core.
2. A functionality is either core or in exactly one extension. Its file sits in the `functionalities/` folder of that module. Requirements are not split between modules within one file.
3. The Building Block is autonomous: a software solution can conform without another Building Block. This does not require a core that conforms without extensions. A core may need at least one extension, through a variation point whose options are met by claiming extensions (ARCH-ADR-6, rule 5). The specification then says why in its introduction or scope.
4. An extension holds only what it adds, and does not repeat the core. It may add to the behaviour of a core functionality, for example by requiring more of it when the extension is claimed. It may not weaken or replace a core requirement.
5. An extension may require other extensions (`requires`). The core never depends on one particular extension: what every software solution needs is core.
6. A requirement that binds only software solutions that claim an extension is written in a functionality of that extension. A Working Group with a requirement that cannot be written this way brings it to the Architecture Working Group (ARCH-ADR-9).
7. A variation point may sit in an extension. It then binds only software solutions that claim the extension.

### Conformance

* Every conformant software solution meets the core.
* A software solution's conformance declaration lists the extensions it claims. A claimed extension fails if any of its `REQUIRED` requirements, or of the extensions it requires, is not met.
* The requirements of an extension that is not claimed are reported as **not applicable**, neither passed nor failed. A `RECOMMENDED` requirement in an unclaimed extension is left out of the share GovMarket reports.
* GovMarket shows the claimed extensions as facts about the software solution ("Example 1.0: core, Extension X, Extension Y"), not as a score. A procurer can filter on them.
* A software solution can claim only a `PUBLISHED` extension. Within it, compliance is judged on the extension's `PUBLISHED` requirements (ARCH-ADR-5). An extension that is not yet published can be read and tested against, but a claim of it means nothing yet.
* A `DEPRECATED` extension is not accepted in a new conformance declaration. GovMarket keeps the claims made while it was published, marked as deprecated.

### Versioning

Under `requirements/use_semantic_versioning.md`, an extension's requirements follow the same rules as the core's, judged against the software solutions that claim the extension. In addition:

* Publishing an extension, or reinstating a deprecated one, does not change any existing claim: **minor**.
* Changing the status of an extension that is not published, including withdrawing an accepted one, changes nothing a software solution can claim: no release of its own.
* Moving a functionality from the core into an extension removes a guarantee from every citation of the specification: **major**.
* Moving a functionality from an extension into the core adds obligations to every software solution: **major**.
* Moving a functionality between extensions, deprecating an extension, or adding a dependency between extensions: **major**.
* A functionality is moved by changing its fields and moving its file to the folder of its new module, in the same change, and the move is recorded in the changelog.
* An extension's folder is not renamed once the extension is accepted, because its name is the id cited in conformance declarations. Its `title` may change.

### Compiler checks

Errors, which fail compilation:

* `modules/` holds `core/` and, optionally, `extensions/`. Every module holds a `functionalities/` folder with at least one file. Every extension folder name is kebab-case.
* Every extension's `introduction.md` has an `id`, a `title` and a `description`. `id` is kebab-case and is the name of its folder.
* `status` is one of `DRAFT`, `WITHDRAWN`, `CANDIDATE`, `ACCEPTED`, `PUBLISHED` and `DEPRECATED`, and defaults to `DRAFT`.
* `conformance` is `CORE` or `EXTENSION`. `extension` is set if and only if `conformance` is `EXTENSION`, and names the `id` of an extension.
* The folders disagree with the fields: a file in `modules/core/functionalities/` whose `conformance` is `EXTENSION`; a file in `modules/extensions/<id>/functionalities/` whose `conformance` is not `EXTENSION`, or whose `extension` is not `<id>`; or a functionality file outside a `functionalities/` folder.
* Every id in `requires` is an extension, and there are no cycles. A `PUBLISHED` extension requires only `PUBLISHED` extensions.
* A requirement is `PUBLISHED` only in an extension that is `PUBLISHED` or `DEPRECATED`, unless it was already `PUBLISHED` in the last released version.
* Against the last released version: an extension that was `PUBLISHED` or `DEPRECATED` is still present, with the same id, and is `PUBLISHED` or `DEPRECATED`.
* Against the default branch: an extension that was `ACCEPTED` or later is still present, with the same id, and has not returned to `DRAFT` or `CANDIDATE`.
* `toc.yml` lists every module once under `modules`, the core first with the key `core`, each extension with the key `extensions/<id>`, with `introduction.md` first.

Warnings:

* A module has no `introduction.md`.
* A `PUBLISHED` extension has no `PUBLISHED` requirement: it can be claimed, but a claim guarantees nothing.
* An extension has no `REQUIRED` requirement: it may be better expressed as `RECOMMENDED` requirements in the core.
* The *Functionalities* table of an introduction disagrees with the files in its module's `functionalities/` folder.
* `metadata.yml` still has an `extensions` block, or an introduction a `type` field: they are ignored.

### Consequences

* *Structure of Specifications* (`chapters/structure_of_specifications.md`) replaces `requirements/` with `modules/` in the repository outline, adds *Module files* with the front matter of `introduction.md`, renames *Requirement files* to *Functionality files* with the `conformance` and `extension` fields, and shows the `toc.yml` subsections.
* *Functionalities and Extensions* (`chapters/functionalities_and_extensions.md`) carries the vocabulary, rules, extension status and guidance above, and a section on writing the introduction of a module. The actor and interface guidance moves there from *Introductory Chapters*.
* *Introductory Chapters* reduces the Technical Overview to the *Market assessment* and *Core and extensions*, with the module table, the conformance claim table and the capability table, and updates the checks before publication.
* *Requirements* (`chapters/requirements.md`) points the *Interfaces* table to the introduction of each module.
* The Wallet worked example is removed. The chapters illustrate the model with an abstract Building Block, `resources/abstract_example.md`, whose names are placeholders and do not go out of date as real specifications change.
* `bb-template` replaces `requirements/` with `modules/`, with a core and an example extension, and its `metadata.yml` drops `extensions`.
* The `publications-compiler` accepts `modules` in `toc.yml` in place of `requirements`, with one level of subsections whose pages resolve relative to the module's folder, and implements the checks above.
* The compliance process and GovMarket take the extensions in a conformance declaration as input. The format of the declaration is defined with the compliance process, outside this ADR, as in ARCH-ADR-6.
* The namespaces chapter of the GovStack Process defines how an extension is cited, for example as an identifier of the specification plus the extension's id. Naming is under revision, so this ADR does not fix the form.
* The Domain Reference Architecture chapter can map a capability to "Building Block in a role, through extension X" in its Part 3, Capability mapping.
* Specifications already published have only a core. Moving their `requirements/` files into `modules/core/functionalities/`, with a `modules/core/introduction.md`, changes no requirement, and is a patch release.
* The Document Management draft moves its `conformance-modules/` pages and its `requirements/` files into `modules/`, and drops `conformance_modules` from `metadata.yml`.

### Confirmation

Confirmed by the Architecture Committee following Architecture Working Group discussion. Implemented in `chapters/functionalities_and_extensions.md`, `chapters/structure_of_specifications.md`, `chapters/introductory_chapters.md`, `chapters/requirements.md`, `resources/abstract_example.md`, `bb-template`, and the `publications-compiler` requirements, modules and toc parsers. The Wallet Building Block 2.0 and the Document Management Building Block are the first specifications to use it.

## Pros and Cons of the Options

### Option 1: Mark non-core functionalities `RECOMMENDED`

* Good, because no text, template or tooling changes
* Bad, because a software solution that claims a capability is not held to all of it: it can meet half of an extension and still score
* Bad, because it turns the presence of a capability into a quality score, which is not what the Working Groups mean
* Bad, because it cannot express that a part of the Building Block is `REQUIRED` once claimed
* Bad, because a buyer cannot cite "this Building Block, with this capability"

### Option 2: Separate specifications that extend the core

* Good, because it reuses `extends`, which exists
* Good, because each part has its own identifier, version and conformance
* Bad, because one Working Group maintains several publications for one Building Block, with separate releases to coordinate
* Bad, because a buyer cites several documents and versions for one product, and must check they are compatible
* Bad, because it stretches `extends` and profile, which mean inheriting and narrowing a whole specification, to mean adding a part
* Bad, because the parts' dependency on the core version makes every core release a cascade of releases

### Option 3: Core and extension classifiers

* Good, because the Building Block stays one publication, with one version and one identifier
* Good, because a claim is all or nothing, so GovMarket's 100% rule keeps its meaning for everything a software solution claims
* Good, because obligations towards a domain role get a defined place
* Good, because it follows established practice (OGC 08-131r3)
* Bad, because which functionalities make up an extension is visible only by opening every file, and the overview's table repeats the fields and drifts from them (Document Management v0.3)
* Bad, because an extension has no page of its own for a buyer or an assessor
* Bad, because every functionality carries two more fields, and `metadata.yml` one more block

### Option 4: Extensions as options of a variation point with `min: 0`

* Good, because it adds no new concept beyond ARCH-ADR-6
* Bad, because it needs ARCH-ADR-6 to allow `min: 0`, which turns a variation point into something a software solution can skip, against its definition
* Bad, because it uses a requirement as a switch: the variation point and its options state no behaviour, so they have no test
* Bad, because it has no place for the role an extension serves or for dependencies between extensions
* Bad, because it depends on ARCH-ADR-6 being accepted

### Option 5: Overlapping conformance profiles

* Good, because each profile lists everything a software solution that claims it must meet
* Good, because a profile can be read on its own
* Bad, because shared functionalities appear in several profiles, and every change to them touches every profile that lists them (Document Management v0.4)
* Bad, because there is no guaranteed common part: two profiles may share nothing, and "conformant to the Building Block" stops meaning one thing
* Bad, because a functionality may belong to several profiles, so membership cannot follow from where its file is

### Option 6: Profiles declared in `metadata.yml`, with a page per profile

* Good, because each profile has a page written for a buyer and an assessor (Document Management v0.5 and v0.6)
* Good, because functionality files carry no conformance fields
* Bad, because membership is stated three times: in `metadata.yml`, on the page and in `toc.yml`
* Bad, because a profile's page and its functionalities sit in different folders, and `requirements/` holds functionality files, not requirements

### Option 7: Conformance profile folders

* Good, because the Building Block stays one publication, with one version and one identifier
* Good, because a claim is all or nothing, so GovMarket's 100% rule keeps its meaning for everything a software solution claims
* Good, because membership is stated once, by where a functionality file is, so no table or field can disagree with it
* Good, because everything about one profile, its page and its functionalities, is in one folder, and an extension's folder holds only what it adds
* Good, because the folder names say what they hold, and the folder name is the id
* Good, because the Technical Overview becomes short: a reader chooses profiles there, and reads each profile's introduction for the rest
* Good, because it follows established practice (OGC 08-131r3), composes with ARCH-ADR-6 and works without it
* Good, because it was tested on a real draft (Document Management)
* Neutral, because "conformance profile" sounds like "profile"; the term is always written in full, and the glossary keeps them apart
* Bad, because moving a functionality between profiles moves its file, which changes its path and the links to it
* Bad, because the compiler must accept subsections in `toc.yml` outside `chapters`, and every existing specification moves its files once

## More information

* `chapters/structure_of_specifications.md`, *Module files* and *Functionality files*
* `chapters/functionalities_and_extensions.md`, *Core and extension functionalities*
* `chapters/introductory_chapters.md`, *Technical Overview* and *Scope*
* `chapters/versioning_and_change_documentation.md`, *Extended specifications*
* `govstack-process/chapters/reference_architectures.md`, *Relationship to other publications* and Part 5
* `bb-wallet/research/2.0-requirements-reorganization-proposal.md`, *Autonomous and Reference Architecture bound requirements* and *What a conformance claim looks like*
* `bb-file-management`, drafts v0.3 to v0.6, `CHANGELOG.md`
* ARCH-ADR-5, *Separate a requirement's obligation level from its lifecycle status*
* ARCH-ADR-6, *Model options*, `ADR/ARCH-ADR-6.md`
* ARCH-ADR-9 (proposed, not adopted for now), *Model conditional requirements*, `ADR/ARCH-ADR-9.md`
* OGC 08-131r3, *The Specification Model — A Standard for Modular Specifications*, Open Geospatial Consortium, 2009
