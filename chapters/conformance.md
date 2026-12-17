---
title: Conformance
status: draft
authors:
  - name: Nico Lueck
references:
  - ISO/IEC 17000:2020, Conformity assessment — Vocabulary and general principles
---

A software solution is assessed against the requirements of GovStack specifications (`chapters/requirements.md`). This chapter answers three questions: what a software solution can claim, how strongly each result is evidenced, and how GovStack's marketplace presents the result to buyers.

| Term | Describes | Values |
|---|---|---|
| Functional conformance class | Which requirements a software solution meets | Complementary Software, Building Block Software |
| Assurance level | How strongly a single result is evidenced | 0 to 3 |

Every listed software solution holds one functional conformance class. Each result behind it carries an assurance level, and [the maturity of the specification](specification_maturity.md) limits which assessments and assurance levels are possible.

# Functional conformance

Functional conformance assesses, requirement by requirement, whether a software solution meets the requirements of a specification. Its results decide the functional conformance class.

## Functional conformance classes

A functional conformance class is a named set of requirements that a software solution claims to meet as a whole. Every software solution listed on GovStack's marketplace holds one of two classes, and the second builds on the first.

| Class | Claimed by | The software solution meets |
|---|---|---|
| **Complementary Software** | A software solution that complements an architecture of Building Block Software without being an instance of a Building Block, such as a sector application that uses Building Blocks | Every `REQUIRED` published requirement of the cross-functional requirements, `govstack:spec:cfr` |
| **Building Block Software** | A software solution that claims to be an instance of a Building Block, in a named version | The Complementary Software class, and every `REQUIRED` published requirement of the Building Block's core and of each extension the software solution claims |

Rules:

1. Every requirement of the class is met at assurance level 1 or higher (see *Assurance levels*). Higher levels are optional, and GovStack's marketplace shows them.
2. A software solution that does not meet one `REQUIRED` requirement of a class does not hold that class.
3. The share of `RECOMMENDED` requirements met is reported, and does not decide the class.
4. A software solution may hold the Building Block Software class for several Building Blocks. It holds the Complementary Software class once.

## Assessing the requirements

Rules:

1. Only `PUBLISHED` requirements are assessed.
2. A requirement is met by what the software solution does, in its own design. A software solution can meet a `SERVICE_API` requirement through an operation that differs from the operation of the contract named in `api_operation_id`.
3. Which extensions a software solution claims, and which requirements then apply, follows *Conformance* in `chapters/functionalities_and_extensions.md`.
4. A requirement whose condition does not hold for a software solution, such as an API rule where the software solution offers no API, is not applicable: neither met nor not met, and left out of the shares reported. The condition is part of the requirement's statement or `documentation`.
5. Each result carries an assurance level (see *Assurance levels*).

# Assurance levels

Every result carries one assurance level. The levels test the same thing with stronger evidence, so a result has exactly one level, and a higher level includes everything a lower one shows.

An assurance level here describes evidence for a result of conformance. It is not a level of assurance of identity, such as those of eIDAS or NIST SP 800-63, which some Building Block specifications use.

| Assurance | Procedure | Evidence |
|---|---|---|
| 0 Not assessed | — | None |
| 1 Self-declared | The vendor marks the requirement as met or not met, and attaches proof, such as a screenshot or a log file. For an `AUDITABLE` requirement, the proof is the evidence listed in its `documentation` | The vendor's declaration, checked for completeness by the GovStack team |
| 2 Manually tested | The vendor receives the test scenarios of the requirement with their steps and input data, runs them on its own test instance, and enters the results. The testing application compares them with the expected results. The GovStack team repeats a sample of the scenarios. For a requirement that a linter can check on a document the vendor submits, such as an API rule, the testing application runs the linter | Reproducible results against a published procedure; the vendor supplies the input |
| 3 Automatically tested | The testing application runs the test against a deployment of the vendor's software solution, and attaches the log to the compliance report | Results produced and recorded by GovStack |

What each level needs:

| Assurance | Possible for | Needs from the specification |
|---|---|---|
| 1 Self-declared | Every requirement | Specification maturity 1 |
| 2 Manually tested | A requirement with at least one test scenario; an API rule that the lint ruleset of the API Ruleset checks | The requirement's scenarios in `resources/tests/` |
| 3 Automatically tested | A requirement whose outcome a script can check | The requirement's scenarios, and for a `SERVICE_API` requirement the contract of specification maturity 2 |

A result can reach a higher assurance level as soon as its requirement has what that level needs, even before the specification reaches maturity 3. Where nothing more exists, the result stays at self-declaration. As the Working Groups add scenarios and contracts, more requirements can be tested at higher levels, without any change to what the requirements demand.

Where a requirement carries the `interaction` classifier, it tells the test author which harness an automated test needs: a client, a stand-in for a counterpart, a simulator, reference hardware or sample files (`chapters/requirements.md`, *Interaction types*). A requirement of type `USER_INTERFACE` is usually tested manually.

# GovStack's marketplace

GovStack's marketplace lists software solutions by functional conformance class:

- **Complementary Software:** software solutions that hold the Complementary Software class and no Building Block Software class.
- **Building Block Software:** software solutions that hold the Building Block Software class, listed under each Building Block and version, with the extensions they claim (see *Conformance* in `chapters/functionalities_and_extensions.md`).

Each listed software solution shows these markers.

| Marker | Shows | Example |
|---|---|---|
| Requirements met | All `REQUIRED` requirements of the class met, and the share of `RECOMMENDED` ones met | REQUIRED: all · RECOMMENDED: 64 % |
| Requirement assurance | The share of results tested at assurance level 2 or 3: for the `REQUIRED` requirements, and for the `RECOMMENDED` requirements the software solution meets. The count per assurance level is on the detail page | REQUIRED: 83 % tested · RECOMMENDED: 40 % tested |

The `RECOMMENDED` share of *Requirement assurance* counts only the requirements the software solution meets. A recommendation it does not meet lowers *Requirements met*, and is not counted a second time.
