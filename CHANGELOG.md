# Changelog

All notable changes to the GovStack Specification Framework are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), as the chapter *Versioning and Change Documentation* requires of every GovStack specification. No version has been released yet: `metadata.yml` lists `1.0-draft`, so every change merged so far is collected under `Unreleased`.

## [Unreleased]

### Added

- Chapter *Structure of Specifications*: the repository outline of a specification, with its compilation, introduction, module and functionality files and the table of contents.
- Chapter *Introductory Chapters*: guidance for writing the Purpose, Scope, Technical Overview, Terminology and References of a specification, ordered for non-technical readers, with checks before publication. (#6)
- Chapter *Functionalities and Extensions*: how a specification declares capabilities, groups its functionalities into a core and extensions, and how a software solution states a conformance claim. (#1, #12)
- Chapter *Requirements*: what a requirement is, how to write its statement, its unique identifier, its classifiers (level, status, observability, mutability), its interaction types and its front matter. (#1)
- Chapter *Specification Maturity*: specification maturity 0 to 3 (none, functional scope, interface scope, testing scope), with the files, sections, fields and classifiers mandatory at each level, the OpenAPI contract and the alternative of referencing a domain standard at maturity 2, test scenarios at maturity 3, and how existing specifications are placed. A specification declares its maturity in `metadata.yml`, under `maturity`.
- *Maturity changes* in *Versioning and Change Documentation*: the release type of raising a specification's maturity.
- Term *specification maturity* in `introduction/terminology.yml`.
- Chapter *Conformance*: functional conformance with the class Building Block Software, assurance levels 0 to 3, and how GovStack's marketplace presents the results.
- Terms *functional conformance class* and *assurance level* in `introduction/terminology.yml`. The term *building block software* now names a functional conformance class.
- Functional conformance class *Complementary Software*, for software solutions that meet every `REQUIRED` cross-functional requirement and so can complement an architecture of Building Block Software without being an instance of a Building Block. Building Block Software builds on it, and GovStack's marketplace lists each class separately. Term *complementary software* in `introduction/terminology.yml`.
- Chapter *Versioning and Change Documentation*: semantic versioning for specifications, how to decide the release type, how to manage breaking changes, and the changelog, migration notes, decision records and release metadata that document a release. (#1)
- Layout of functionalities in `modules/core/` and `modules/extensions/<id>/`, each with an `introduction.md` and a `functionalities/` folder. An extension is declared in the front matter of its `introduction.md`, with a kebab-case `id` equal to its folder name and a lifecycle `status`; only a `PUBLISHED` extension can be claimed. The chapters also define how extension and requirement statuses combine and which release type publishing, deprecating or reinstating an extension takes. (#12, [ARCH-ADR-7](ADR/ARCH-ADR-7.md))
- Terminology in `introduction/terminology.yml`, including software, core, extension, core functionality, extension functionality, module and conformance declaration. (#1, #12)
- `resources/abstract_example.md`: an abstract Example Building Block that every example in the chapters, resources and ADRs now uses. (#12)
- `resources/preparatory_work.md`: a reworked guide to the work to do before drafting a specification.
- Architecture decision records:
  - [ARCH-ADR-5](ADR/ARCH-ADR-5.md) (proposed): separate a requirement's obligation level from its lifecycle status.
  - [ARCH-ADR-7](ADR/ARCH-ADR-7.md) (closed): organise a specification's functionalities into a core and extensions. (#1, #12)
  - [ARCH-TDR-1](ADR/ARCH-TDR-1.md) (proposed): declare capabilities and link functionalities to them. (#1)
- `.github/CODEOWNERS` and the list of contributing authors in `authors.yml`.
- `.github/workflows/compile.yml`, which runs the GovStack publications compiler on every pull request and published release.
- The preparatory work, the requirements template and the abstract example are listed under `resources` in `toc.yml`.

### Changed

- The framework now says "software solution" everywhere it said "solution", and "Building Block software" where it said "system under test", so that readers who are not technical are not left guessing. (#5)
- References are formatted in the Chicago Manual of Style. (#6)
- The terminology moved from `introduction/terminology.md` to `introduction/terminology.yml`. (#6)
- The Technical Overview is reduced to the market assessment and one table of the core and extensions, with example conformance claims and how the core and extensions divide the capabilities. Why to choose an extension, example use cases, the functionality map and optional actors and interfaces now belong in each module's introduction. (#12)
- Extensions are no longer listed in `metadata.yml`. The `conformance` and `extension` fields of a functionality file stay, and must agree with the folder the file sits in, or the specification fails to compile. (#12, [ARCH-ADR-7](ADR/ARCH-ADR-7.md))
- Folder trees in the chapters use the beta tree view.
- Raising a specification from maturity 1 to 2 is a major release only when a `REQUIRED` requirement gains a binding `contract`. A contract for the Service API alone does not change what a software solution must do, because a software solution meets the requirements in its own design.
- Which files, sections, fields and classifiers are mandatory is set only in *Specification Maturity*. The other chapters describe their content and point there: the sections of a module's introduction are no longer marked optional or required, and `api_operation_id` and `resources/api.yml` are needed once the specification has a contract for its Service API.
- **BREAKING:** `terminology.yml` takes the format set in GovStack Terminologies, *Structure of a Term entry*, *Machine-readable form*, shared with the GovStack Process, `bb-template` and the compiler: a `terms` list whose entries carry `term`, `definition` and `urn`, and optionally `abbreviation`, `origin`, `source`, `notes` and `related`. `designation`, `description` and `designated_at` become `term`, `definition` and `source`; `urn` stays and is left empty until term identifiers are defined. Notes to entry clarify a term and never continue its definition. *Introductory Chapters*, *Terminology* describes each field.

### Removed

- The first drafts of the framework (*Crafting Building Block Specifications*, *Crafting Well-Formed Requirements*, the requirements, specifications and functionality models, the specification template, the SRS outline and the slide deck), replaced by the chapters above.
- The Wallet worked example in `resources/examples/wallet/` and `resources/wallet_worked_example.md`, replaced by the abstract example. (#12)
- The `requirements/` folder layout for functionalities, replaced by `modules/`. (#12)
- A duplicate copy of ARCH-ADR-1 in `resources/`.
- The empty `resources/skills.md`.

### Fixed

- Links to the GovStack Architecture in the overview and scope use the publication identifier `govstack:ra:architecture`, and no longer point to paths that do not exist.
- The example tables in *Introductory Chapters* and *Functionalities and Extensions* show the paths of module and functionality files as code, instead of links to files this repository does not hold.
- The foreword has a title.
