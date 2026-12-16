---
title: Introduce the Compatible Software conformance class
status: proposed
date: 2026-12-15
decision-makers:
  - Architecture Committee
consulted:
  - Architecture Working Group
  - GovStack Technical Committee
informed:
  - All Working Groups
  - GovMarket
---
<!-- markdownlint-disable-next-line MD025 -->
# Introduce the Compatible Software conformance class

## Context and Problem Statement

Today, a software solution can only claim to be **Building Block Software**: an instance of a Building Block that meets the Building Block's requirements and the cross-functional requirements (CFRs).

Many software solutions in a GovStack stack are not an instance of any Building Block. Examples are a sector application, such as a health information system, or a citizen portal that uses the Registration and Payments Building Blocks. These software solutions can still meet the CFRs, which cover security, the API Ruleset, accessibility and similar topics. At present they have no way to show it, and GovStack's marketplace cannot list them.

Should GovStack let such software solutions claim conformance to the CFRs alone?

## Decision Drivers

* Software solutions that work with Building Blocks, without being one, should be able to show that they fit a GovStack stack
* A buyer must be able to tell an instance of a Building Block from a software solution that only follows the common rules
* The CFRs are assessed the same way for every software solution, and only once
* Working Groups do not have to write new requirements
* The model stays simple enough to explain in one table

## Considered Options

* **Option A:** Introduce a new class, **Compatible Software**, below Building Block Software
* **Option B:** Keep **Building Block Software** as the only class

## Decision Outcome

*To be completed by the Architecture Committee.*

The author recommends **Option A**, as drafted in `chapters/conformance.md`:

| Class | The software solution meets |
|---|---|
| **Compatible Software** | Every `REQUIRED` published requirement of the CFRs, at assurance level 1 or higher |
| **Building Block Software** | The Compatible Software class, and every `REQUIRED` published requirement of the Building Block's core and of each extension it claims |

The classes build on each other. GovStack's marketplace shows two lists, one for each class.

### Consequences

* Good, because sector applications and other software solutions that use Building Blocks can be listed on GovStack's marketplace
* Good, because it gives vendors a first step: a software solution can become Compatible Software first, and Building Block Software later
* Good, because a CFR result is assessed once and reused for every Building Block that a software solution claims
* Bad, because GovStack's marketplace has a second list, and buyers must understand the difference
* Bad, because "compatible" may be read as "works with a Building Block's API", which the class does not promise. The definition in `introduction/terminology.yml` must make this clear
* Bad, because the CFRs now apply to software solutions of every kind, so each CFR must state when it does not apply, for example an API rule for a software solution with no API

### Confirmation

`chapters/conformance.md` and `introduction/terminology.yml` define both classes, and GovStack's marketplace shows the two lists.

## Pros and Cons of the Options

### Option A: Introduce the Compatible Software class

* Good, because the CFRs become useful on their own, and not only as part of a Building Block claim
* Good, because no new requirements are needed: the class reuses the CFRs as they are
* Neutral, because the testing application handles one more class, with the same assurance levels
* Bad, because there is one more term to explain

### Option B: Keep only the Building Block Software class

* Good, because the model stays as it is, with one list on GovStack's marketplace
* Bad, because software solutions that are not a Building Block cannot be assessed or listed, even when they meet every CFR
* Bad, because a vendor gets no recognition until its software solution covers a whole Building Block

## More information

* `chapters/conformance.md`, *Functional conformance classes*
* ARCH-ADR-7 (proposed): core and extensions of a specification
