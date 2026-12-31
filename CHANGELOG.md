# Changelog

All notable changes to the GovStack Specification Framework are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), as the chapter *Versioning and Change Documentation* requires of every GovStack specification. No version has been released yet: `metadata.yml` lists `1.0-draft`, so every change merged so far is collected under `Unreleased`.

## [Unreleased]

### Added

- The rules of GovStack publications as requirements, in `modules/`: a core that every publication follows, and one extension per type of publication. The GovStack compiler reads its rules from them. They are all `DRAFT`, so a failure is a warning until they are published. ([ARCH-ADR-10](ADR/ARCH-ADR-10.md), proposed)
- Chapter *Compiling Publications*, moved from the GovStack Process. It has a new section, *Rulesets*, in place of the compilation profiles and the common checks, and describes `modules/` in place of `requirements/`.
- Chapter *Structure of Specifications*: the repository outline of a specification, with its compilation, introduction, module and functionality files and the table of contents.
- Chapter *Introductory Chapters*: guidance for writing the Purpose, Scope, Technical Overview, Terminology and References of a specification, ordered for non-technical readers, with checks before publication. (#6)
- Chapter *Functionalities and Extensions*: how a specification declares capabilities, groups its functionalities into a core and extensions, and how a software solution states a conformance claim. (#1, #12)
- Chapter *Requirements*: what a requirement is, how to write its statement, its unique identifier, its classifiers (level, status, observability, mutability), its optional interaction type and its front matter. (#1, #13)
- Chapter *Versioning and Change Documentation*: semantic versioning for specifications, how to decide the release type, how to manage breaking changes, and the changelog, migration notes, decision records and release metadata that document a release. (#1)
- Layout of functionalities in `modules/core/` and `modules/extensions/<id>/`, each with an `introduction.md` and a `functionalities/` folder. An extension is declared in the front matter of its `introduction.md`, with a kebab-case `id` equal to its folder name and a lifecycle `status`; only a `PUBLISHED` extension can be claimed. The chapters also define how extension and requirement statuses combine and which release type publishing, deprecating or reinstating an extension takes. (#12, [ARCH-ADR-7](ADR/ARCH-ADR-7.md))
- Terminology in `introduction/terminology.yml`, including software, core, extension, core functionality, extension functionality, module and conformance declaration. (#1, #12)
- Options: a variation point is a requirement a software solution meets by meeting at least `min` of its options, which are nested beneath it with level `OPTION` and ids such as 30.1. An option may be met by claiming an extension, and a core may need at least one extension this way. *Requirements* describes how to write them, and *Versioning and Change Documentation* how changes to them are released. (#2, [ARCH-ADR-6](ADR/ARCH-ADR-6.md))
- `resources/abstract_example.md`: an abstract Example Building Block that every example in the chapters, resources and ADRs now uses. (#12)
- `resources/preparatory_work.md`: a reworked guide to the work to do before drafting a specification.
- Architecture decision records:
  - [ARCH-ADR-5](ADR/ARCH-ADR-5.md) (closed): separate a requirement's obligation level from its lifecycle status.
  - [ARCH-ADR-6](ADR/ARCH-ADR-6.md) (closed): model options. (#2)
  - [ARCH-ADR-7](ADR/ARCH-ADR-7.md) (closed): organise a specification's functionalities into a core and extensions. (#1, #12)
  - [ARCH-ADR-8](ADR/ARCH-ADR-8.md) (closed): keep observability mandatory, with `OBSERVABLE` as the default, and make interaction optional. (#13)
  - [ARCH-ADR-9](ADR/ARCH-ADR-9.md) (proposed, not adopted for now): model conditional requirements. Extensions are preferred. (#14)
  - [ARCH-TDR-1](ADR/ARCH-TDR-1.md) (closed): declare capabilities and link functionalities to them. (#1)
- `.github/CODEOWNERS` and the list of contributing authors in `authors.yml`.
- `.github/workflows/compile.yml`, which runs the GovStack publications compiler on every pull request and published release.
- The preparatory work, the requirements template and the abstract example are listed under `resources` in `toc.yml`.

### Changed

- The framework applies to every GovStack publication, not only to specifications. Reference architectures, guides, terminologies and the GovStack Process follow it in their form. ([ARCH-ADR-10](ADR/ARCH-ADR-10.md), proposed)
- Autonomous now means that a Building Block needs no other Building Block to work, not that its core conforms without extensions. A core may need at least one extension, and the specification says why. Requirements that look conditional go into an extension, or to the Architecture Working Group. (#14, [ARCH-ADR-9](ADR/ARCH-ADR-9.md))
- The framework now says "software solution" everywhere it said "solution", and "Building Block software" where it said "system under test", so that readers who are not technical are not left guessing. (#5)
- References are formatted in the Chicago Manual of Style. (#6)
- The terminology moved from `introduction/terminology.md` to `introduction/terminology.yml`. (#6)
- The Technical Overview is reduced to the market assessment and one table of the core and extensions, with example conformance claims and how the core and extensions divide the capabilities. Why to choose an extension, example use cases, the functionality map and optional actors and interfaces now belong in each module's introduction. (#12)
- Extensions are no longer listed in `metadata.yml`. The `conformance` and `extension` fields of a functionality file stay, and must agree with the folder the file sits in, or the specification fails to compile. (#12, [ARCH-ADR-7](ADR/ARCH-ADR-7.md))
- Folder trees in the chapters use the beta tree view.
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
