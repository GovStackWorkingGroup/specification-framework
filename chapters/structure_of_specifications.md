---
title: Structure of Specifications
authors:
  - name: Ali González-García
  - name: Kristo Vaher
references:
  - ISO/IEC/IEEE 29148:2018(E) Systems and software engineering — Life cycle processes — Requirements engineering, International Organization for Standardization, International Electrotechnical Commission, 2018.
---

This chapter describes publications that state requirements. What every GovStack publication has in common is described in `chapters/compiling_publications.md`.

## Repository outline

The structure of GovStack Specifications is based off the Software Requirements Specification instrument outlined at ISO/IEC/IEEE 29148:2018 Systems and software engineering — Life cycle processes — Requirements engineering. It takes the sections as a starting point and discards everything related to specific implementations. The minimum structure is as follows:

```mermaid
treeView-beta
  .github/
  ADR/
  assets/
  introduction/
      purpose.md
      scope.md
      technical_overview.md
      terminology.yml
      references.md
  modules/
      core/
          introduction.md
          functionalities/
              functionality-1.md
              functionality-2.md
      extensions/
          extension-1/
              introduction.md
              functionalities/
                  functionality-3.md
  resources/
      api.yml
      skills.md
      tests/
  metadata.yml
  authors.yml
  toc.yml
```

## Compilation files

metadata.yml, authors.yml and toc.yml are files necessary for the compilation of a specification. Every GovStack publication has them. They are described in `chapters/compiling_publications.md`.

A specification declares its capabilities in metadata.yml, under `capabilities`. Its extensions are not declared in metadata.yml: each is declared in the front matter of its own `introduction.md` (see *Module files* below, and `chapters/functionalities_and_extensions.md`).

## Introduction files

The `introduction/` directory opens the specification. It tells a reader why the Building Block exists, what this document covers, and what a conformant software solution is. Each kind of content has its own file, so that a reader looking for the scope of a specification always finds it in the same place.

| File | Holds |
|---|---|
| `purpose.md` | The value the Building Block provides, the capabilities it offers, and its place in the Digital Service Systems and reference architectures it operates in |
| `scope.md` | What this document specifies, where the boundary of the Building Block sits and what conforms to it, what it extends, what it covers, and what it does not cover, with the owner of each excluded item |
| `technical_overview.md` | The market assessment that led to the core and extensions, one table of the modules, what a conformance claim looks like, and how the core and extensions divide the capabilities |
| `terminology.yml` | Terms used in a non-obvious sense, and terms shared with adjacent specifications |
| `references.md` | Every external document the specification depends on |

Readers meet the files in the order Purpose, Scope, Technical Overview. `purpose.md` and `scope.md` are written for a wide, non-technical audience such as decision-makers and buyers; `technical_overview.md` is written for teams that build, implement or assess a solution, and comes last so that other readers can stop before it. Authors usually write the Technical Overview before the Scope, because the scope is derived from it. The modules named in the Technical Overview are the folders in `modules/`, with the same titles.

See `chapters/introductory_chapters.md` for guidance on writing each section, and `resources/abstract_example.md` for the abstract Building Block the examples use.

## Module files

The `modules/` directory holds the normative part of the specification: the core, in `modules/core/`, and one folder per extension, in `modules/extensions/<id>/`. A specification has requirements rather than chapters, so this directory takes the place that `chapters/` has in other GovStack publications.

```mermaid
treeView-beta
  modules/
      core/
          introduction.md
          functionalities/
              file-storage.md
              access-control.md
      extensions/
          records-management/
              introduction.md
              functionalities/
                  records-capture.md
```

- **`modules/core/`** holds the core, which every conformant software solution meets. It is always present
- **`modules/extensions/<id>/`** holds one extension, which a software solution may claim in addition to the core. The folder name is the extension's `id`, in kebab-case, as `records-management`. It names the extension, never its type. Present only when the specification has extensions
- **`introduction.md`** describes the module in its body: why a buyer would choose it, example use cases, its functionalities, and the actors and interfaces relevant for testing it. In an extension, its front matter also declares the extension. See `chapters/functionalities_and_extensions.md`, *The introduction of a module*
- **`functionalities/`** holds one file per functionality of the module

The folder a functionality's file sits in matches its `conformance` and `extension` fields. When they disagree, the specification fails to compile.

The front matter of the core's `introduction.md` has a `title` and a `description` only. The front matter of an extension's `introduction.md`:

```yaml
---
id: <extension-id> # kebab-case; the name of the extension's folder
status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
title: <extension name>
description: <one sentence: what a software solution that claims it can do that the core alone cannot>
requires: [] # ids of other extensions this one depends on
role: # optional: the role the Building Block performs through the extension, and towards whom
reference_architecture: # optional: the Domain Reference Architecture that describes the role
---
```

## Functionality files

Each file in a `functionalities/` folder is one functionality. It carries its requirements in its YAML front matter and describes the functionality, its workflows and its data structures in the body. Here's an example template

```yaml
---
title: <functionality name>
description: |
   <description from the business point of view>
realises: [] # ids of capabilities declared in metadata.yml
conformance: CORE # CORE, EXTENSION; must agree with the folder of the file
extension: # id of the extension; only when conformance is EXTENSION
requirements:
  - id: # the next free number, issued when the requirement is ACCEPTED; empty while DRAFT or CANDIDATE
    status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
    level: RECOMMENDED # RECOMMENDED, REQUIRED; OPTION only for an option, under options
    observability: # OBSERVABLE, AUDITABLE
    mutability: # IMMUTABLE, EXTENSIBLE, REPLACEABLE, INAPPLICABLE
    interaction: # optional, left empty when not known: SERVICE_API, CONSUMED_API, PROTOCOL, EVENT, USER_INTERFACE, DEVICE, FILE, INTERNAL
    contract: # where the contract is defined, when it is defined elsewhere
    statement: <one sentence>
    documentation: # conditions, constraints and, for AUDITABLE requirements, the evidence a vendor produces
    api_operation_id:
    test:
  - id: '1' # a variation point: no interaction, api_operation_id or test
    status: ACCEPTED
    level: REQUIRED
    statement: <the choice, and how many options a software solution meets>
    select:
      min: 1
    options:
      - id: '1.1'
        key: # only if the option is named elsewhere, such as in a conformance declaration
        status: ACCEPTED
        level: OPTION
        observability:
        interaction: # optional
        statement: <one sentence>
        test:
      - id: '1.2'
        status: ACCEPTED
        level: OPTION
        extension: # id of an extension, when the option is met by claiming it; then no interaction or test
        statement: <one sentence>
---
```

Options are explained in `chapters/requirements.md`, *Options*.

`realises` lists the capabilities the functionality realises. Every functionality realises at least one, and every capability declared in metadata.yml is realised by at least one functionality.

`conformance` says whether the functionality is part of the core or of an extension, and `extension` names the extension. `conformance` defaults to `CORE`. Moving a functionality to another module means changing these fields and moving its file, in the same change. See `chapters/functionalities_and_extensions.md`.

## Table of contents

`toc.yml` lists the modules under `modules`: the core first, with the key `core`, then one subsection per extension, with the key `extensions/<id>`. The pages of a subsection are relative to the module's folder, and the introduction comes first:

```yaml
toc:
  modules:
    - core:
        - introduction.md
        - functionalities/file-storage.md
        - functionalities/access-control.md
    - extensions/records-management:
        - introduction.md
        - functionalities/records-capture.md
```
