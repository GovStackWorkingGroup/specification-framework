---
title: Scope
---

## Subject and applicability

This document specifies what a GovStack publication is made of: the files of its repository, its metadata, its pages and, if it states requirements, how they are written, organised and versioned.

Its boundary is the form of a publication. It excludes what a publication says about its subject.

It is applicable to every GovStack publication, of every type listed in the *GovStack Publications* chapter of `govstack:process`, including this one. Every publication meets the core of this document, and one of its two extensions:

- **[Publication](../modules/extensions/publication/introduction.md)**, for a publication that states no requirements: a reference architecture, a guide, a terminology or the GovStack Process.
- **[Normative](../modules/extensions/normative/introduction.md)**, for a specification: a Building Block Specification, the Cross-Functional Requirements or this publication.

The `urn` of a publication gives its type, and so its extension. A publication does not choose which one to follow.

A publication that states no requirements follows this document in its form only. No software is assessed against it.

## Relationships

This document extends no other. Its rules on pages follow the GovStack Process, *Writing Pages*, and its rules on identifiers follow *GovStack Namespaces*. Its rules on term entries follow Crafting GovStack Terminologies (`govstack:terminology`).

## Covered

**Core**

- Repository and Compilation: the files of a repository, the table of contents, and how a version is checked, rendered and released
- Metadata and Authors: the identifier of a publication, its versions, and the people credited
- Pages: what makes a page render, and the tags it may use
- Terms and References: the files that define terms and list sources

**Publication**

- Chapters: the body of a publication that states no requirements, with one option for each type (`reference-architecture`, `guide`, `terminology`, `process`)

**Normative**

- Purpose, Scope and Technical Overview: the introduction of a specification
- Modules and Functionalities: the core and extensions of a specification, its capabilities, and how to decide what goes where
- Requirements: how they are written, classified, identified and offered as options, with one option for each type of specification (`building-block`, `cross-functional-requirements`, `specification-framework`)
- Versions and Changes: what a version number promises, and how changes are documented

## Not covered

| Excluded | Owned by |
|---|---|
| Which types of publication exist, their identifiers, and the tracks they go through | `govstack:process` |
| The governance of Working Groups, and how a new template is adopted, phased in or made mandatory | `govstack:process` |
| What a reference architecture or a guide says | `govstack:process`, in the chapter on each type |
| How to choose and define a term | `govstack:terminology` |
| How a specification fits a systems architecture | `govstack:ra:architecture`, in [Interoperability Architecture](govstack:ra:architecture#interoperability-architecture) |
| Requirements that every Building Block shares | `govstack:spec:cfr` |
| The content of each specification | The Working Group that owns it |
| How the compiler runs the tests, and compiles and releases a publication | The `publications-compiler` repository |

## Ownership

This publication is owned by the GovStack Architecture Committee. Change requests are welcome on its [discussion channel](https://govstack.slack.com/archives/C04SZC0PADU).
