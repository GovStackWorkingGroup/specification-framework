---
title: Technical Overview
---

This page explains how the rules are organised, which of them apply to your publication, and how to read them. There are no chapters: each page in `modules/` states the rules on one topic and explains them.

## Market assessment

Two bodies of work shaped this publication:

- **Standards on requirements and on documents.** ISO/IEC/IEEE 29148 gave the outline of a specification, the characteristics of a well-formed requirement, and the grouping of requirements by what they provide. The OGC Specification Model (OGC 08-131r3) divides a specification into a core and extensions that are tested as a whole. ISO/IEC Directives Part 2 sets out how normative documents are drafted. Semantic Versioning and Keep a Changelog cover releases.
- **GovStack's own specifications.** The first version of the format had ten chapters, and the information about one requirement was spread across them. The [Foreword](foreword.md) describes what went wrong.

All GovStack publications share a repository layout, metadata, pages and a way to be released, whatever they say. That is the core. What divides them is whether they state requirements: only those that do need identifiers, classifiers, modules and rules for breaking changes. That is why there are two extensions, and not one for each type. What is left to tell one type from another is little enough to be an option.

## Core and extensions

| Module | Conformance | Functionalities | Requires | Suited to |
|---|---|---|---|---|
| [Core](../modules/core/introduction.md) | Core | Repository and Compilation, Metadata and Authors, Pages, Terms and References | | Every publication |
| [Publication](../modules/extensions/publication/introduction.md) (`DRAFT`) | Extension | Chapters | | Publications that state no requirements |
| [Normative](../modules/extensions/normative/introduction.md) (`DRAFT`) | Extension | Purpose, Scope and Technical Overview, Modules and Functionalities, Requirements, Versions and Changes | | Specifications |

The core alone is not enough: every publication follows the core and exactly one extension.

Each extension has one requirement whose options are the types of publication:

| Functionality | Choice | Options |
|---|---|---|
| [Chapters](../modules/extensions/publication/functionalities/chapters.md) | The content of the publication | `reference-architecture`, `guide`, `terminology`, `process` |
| [Requirements](../modules/extensions/normative/functionalities/requirements.md) | The subject of the requirements | `building-block`, `cross-functional-requirements`, `specification-framework` |

### Which rules apply to a publication

The compiler reads the `urn` in `metadata.yml`. A publication declares nothing else.

| `urn` | Extension | Option |
|---|---|---|
| `govstack:process` | `publication` | `process` |
| `govstack:ra:*` | `publication` | `reference-architecture` |
| `govstack:guide:*` | `publication` | `guide` |
| `govstack:terminology`, `govstack:terminology:*` | `publication` | `terminology` |
| `govstack:spec` | `normative` | `specification-framework` |
| `govstack:spec:cfr` | `normative` | `cross-functional-requirements` |
| `govstack:spec:bb:*` | `normative` | `building-block` |

This differs from a specification of software in one way: a software solution chooses which extensions it claims and which options it meets, and a publication does not.

### How the core and extensions divide the capabilities

| Capability | Core | Publication | Normative |
|---|---|---|---|
| Publication Compilation | Repository and Compilation, Metadata and Authors, Pages | Chapters | Modules and Functionalities |
| Reader Orientation | Repository and Compilation, Metadata and Authors, Pages, Terms and References | Chapters | Purpose, Scope and Technical Overview, Modules and Functionalities, Versions and Changes |
| Requirement Verifiability | | | Modules and Functionalities, Requirements, Versions and Changes |

## Where to find an answer

| Question | Page |
|---|---|
| Which files does my repository need, and what goes in `toc.yml`? | [Repository and Compilation](../modules/core/functionalities/repository-and-compilation.md) |
| How is a version checked and released? | [Repository and Compilation, *Compilation and Release*](../modules/core/functionalities/repository-and-compilation.md#compilation-and-release) |
| What goes in `metadata.yml` and `authors.yml`? | [Metadata and Authors](../modules/core/functionalities/metadata-and-authors.md) |
| What do I write in a specification before the requirements? | [Purpose, Scope and Technical Overview](../modules/extensions/normative/functionalities/purpose-scope-and-technical-overview.md) |
| What are capabilities, functionalities and extensions, and what goes where? | [Modules and Functionalities](../modules/extensions/normative/functionalities/modules-and-functionalities.md) |
| How do I write a requirement, or a choice between several? | [Requirements](../modules/extensions/normative/functionalities/requirements.md) |
| Is my next version major, minor or patch? | [Versions and Changes](../modules/extensions/normative/functionalities/versions-and-changes.md) |

## How to read a page

Each page in a `functionalities/` folder has two parts:

- **The requirements** are the rules. A publication is checked against them and nothing else. In the repository they are in the front matter, at the top of the file.
- **The text** explains the rules, with examples and advice on how to meet them. If the text and a requirement disagree, the requirement applies.

The `level` and `status` of a requirement decide what happens when a publication does not meet it. An option takes the `level` of the requirement it belongs to.

| `status` | `level: REQUIRED` | `level: RECOMMENDED` |
|---|---|---|
| `PUBLISHED` | Error | Warning |
| `DRAFT`, `CANDIDATE`, `ACCEPTED` | Warning | Warning |
| `WITHDRAWN`, `DEPRECATED` | Not checked | Not checked |

A requirement binds only when it is published, for a publication as for a software solution ([Requirements, *Requirement status*](../modules/extensions/normative/functionalities/requirements.md#requirement-status)). Until the first release of this publication, every failure is therefore a warning. The compiler says which warnings will become errors. A requirement in an extension binds only once the extension is published too.

## How the compiler uses the rules

The compiler reads its rules from the requirements in `modules/`, so a rule is written once, and is the same for the people who write publications and for the tool that checks them.

**How a rule is checked.** The `test` field of a requirement names its test, a file in
`resources/tests/` that examines a publication and reports where it does not meet the requirement.
The tests do not depend on the compiler or on a test harness, and `resources/tests/README.md` says
how to run them. A requirement that has no test yet, or that a person has to judge, is reported as
not run. It is never reported as met.

So far only *Repository and Compilation* has tests. On the other pages, `test` still names checks of
the compiler, such as `page_parser#req-3`, until they are moved here.

**Which version of the rules.** Each release of the compiler carries a copy of one version of this
publication. A change to a rule takes effect in a publication when the compiler that carries it is
released, not when the change is merged here.

**This publication follows its own rules.** The compiler checks `govstack:spec` with the core and
with the extension `normative`, like any other publication. It uses the copy it
carries, not the text being changed, so a pull request cannot loosen the rules it is checked by.
