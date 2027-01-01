---
title: State the rules of every GovStack publication as requirements of the Specification Framework
status: proposed
date: 2026-12-31
decision-makers:
  - Architecture Committee
consulted:
  - Architecture Working Group
  - GovStack Technical Committee
informed:
  - All Working Groups
---
<!-- markdownlint-disable-next-line MD025 -->
# State the rules of every GovStack publication as requirements of the Specification Framework

## Context and Problem Statement

The rules a GovStack publication follows are in three places. *Compiling Publications*, a chapter of the GovStack Process, sets the files every publication has. The chapters of the Specification Framework set how a specification is written. The `publications-compiler` repeats both as checks, and decides on its own which failures are errors.

The Specification Framework says that it governs itself: "`govstack:spec` conforms to `govstack:spec`" (`introduction/overview.md`). It has no requirements to conform to. The compiler shows the gap: it fails the framework, because the framework has `chapters/` and every specification must have `modules/`.

Where are the rules of publications stated, so that they are written once, the compiler applies them, and the framework follows them too?

## Decision Drivers

* A rule is written once, where the Working Group that owns it can change it
* The compiler applies the rules, and does not set them
* Publications share most of their rules, and differ most in whether they state requirements
* The framework is checked like every other publication
* No publication is blocked by a rule that has not been agreed

## Considered Options

* **Option 1:** Keep the rules where they are, and add an exception for the framework to the compiler
* **Option 2:** State the rules as requirements of the framework: a core for every publication, an extension for those without requirements and one for specifications, with the types as options
* **Option 2b:** The same, with an extension for each type
* **Option 3:** Publish a separate specification for each type of publication

## Decision Outcome

Proposed option: **Option 2**.

### Rules

1. The Specification Framework applies to every GovStack publication, whatever its type. Its scope is no longer limited to specifications.
2. `modules/core/` holds the requirements every publication meets.
3. `modules/extensions/` holds two extensions. `publication` is for publications that state no requirements, and `normative` for specifications. Every publication follows the core and one of them.
4. Each extension has one requirement whose options are the types of publication. The `urn` of a publication gives its extension and its option. A publication declares neither.
5. The subject of these requirements is the publication.
6. The `test` field of a requirement names its test, a file in `resources/tests/` of this repository, as in any other specification. The tests examine a publication and depend neither on the compiler nor on a test harness. A requirement without a test is reported as not checked.
7. A failed check is an error only if its requirement is `REQUIRED` and `PUBLISHED`. Every other failure is a warning.
8. The compiler carries a copy of one version of the framework, and checks the framework with that copy.
9. *Compiling Publications* moves from the GovStack Process to the framework. The GovStack Process keeps the types of publication, the namespaces, the publication tracks, *Writing Pages* and the GovStack Index.

### Consequences

* The framework has no `chapters/`, like any other specification. The text of its former chapters is in `modules/`, on the page of the requirements it explains, and the requirements apply if the two disagree. `introduction/technical_overview.md` says how the modules are organised and where to find a rule.
* Until the framework is released, every failure is a warning. When its requirements are published, the `REQUIRED` ones become errors in the compiler release that carries them.
* The requirements of this publication are written like those of any specification, so they are rendered, numbered and versioned in the same way.
* Reference architectures, guides and the GovStack Process follow the framework in their form only. They still state no requirements, and no software is assessed against them.
* *GovStack Namespaces* names the extension and the option of each namespace, in place of its compilation profile. The word "profile" is then free for the meaning PROC-ADR-6 gives it.
* The compiler drops its own table of severities.

### Confirmation

Confirmed by the Architecture Committee, with the agreement of the Technical Committee, which owns the GovStack Process, on moving the chapter. The compiler passes when it checks this publication with its own rules.

## Pros and Cons of the Options

### Option 1: Keep the rules where they are

* Good, because nothing moves
* Bad, because the framework is the one specification exempt from its rules
* Bad, because the compiler keeps deciding which rules are strict
* Bad, because a rule is stated in a chapter and again in the compiler, and the two can drift apart

### Option 2: A core and two extensions, in the framework

* Good, because it uses the model of ARCH-ADR-7, which readers of specifications already know
* Good, because the rules fit on a few pages: a first draft with an extension per type spread them over 34, and seven of its extensions held 24 rules between them
* Good, because the lifecycle of a requirement decides when a rule becomes strict
* Neutral, because a requirement still needs code to be checked
* Bad, because the framework now has two kinds of reader: authors of specifications, and authors of any publication

### Option 2b: A core and an extension per type, in the framework

* Good, because an extension shows a Working Group all the rules of its type
* Bad, because the rules the types share are repeated, or need extensions that no publication follows on its own
* Bad, because a reader has to open many short pages

### Option 3: A specification for each type

* Good, because each type can be released on its own
* Bad, because every type needs a repository, an owner and a namespace
* Bad, because the shared rules need a home anyway

## Left for later

* **Numbers.** The requirements have no `id` until they are accepted (ARCH-ADR-5). Until then the compiler names the functionality they are in.
* ***Writing Pages*.** Its rules are stated in the core. Whether the chapter moves too is not decided here, because PROC-ADR-5 is still open.
* **Requirements without a check.** The compiler lists them in its report.

## More information

* ARCH-ADR-5, ARCH-ADR-7
* PROC-ADR-5 and PROC-ADR-6, in the GovStack Process
* `introduction/technical_overview.md`
