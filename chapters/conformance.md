---
title: Conformance
status: draft
authors:
  - name: Nico Lueck
references:
  - ISO/IEC 17000:2020, Conformity assessment — Vocabulary and general principles
  - OpenAPI Specification 3.1.0, OpenAPI Initiative
---

A software solution is assessed against the requirements of GovStack specifications (`chapters/requirements.md`). This chapter answers three questions: what a software solution can claim, how strongly each result is evidenced, and how GovStack's marketplace presents the result to buyers.

| Term | Describes | Values |
|---|---|---|
| Functional conformance class | Which requirements a software solution meets | Compatible Software, Building Block Software |
| API operations conformance | Which operations of a Building Block's contract a software solution offers in a shape that a client of the contract can call. It is informative | Compatible, compatible with notes, incompatible or not offered, per operation |
| Assurance level | How strongly a single result is evidenced | 0 to 3 |

Every listed software solution holds one functional conformance class. API operations conformance is reported next to it, and does not decide the class. Each result behind both carries an assurance level, and [the maturity of the specification](specification_maturity.md) limits which assessments and assurance levels are possible.

# Functional conformance

Functional conformance assesses, requirement by requirement, whether a software solution meets the requirements of a specification. Its results decide the functional conformance class.

## Functional conformance classes

A functional conformance class is a named set of requirements that a software solution claims to meet as a whole. Every software solution listed on GovStack's marketplace holds one of two classes, and the second builds on the first.

| Class | Claimed by | The software solution meets |
|---|---|---|
| **Compatible Software** | A software solution that is to work in a GovStack stack without being an instance of a Building Block, such as a sector application that uses Building Blocks | Every `REQUIRED` published requirement of the cross-functional requirements, `govstack:spec:cfr` |
| **Building Block Software** | A software solution that claims to be an instance of a Building Block, in a named version | The Compatible Software class, and every `REQUIRED` published requirement of the Building Block's core and of each extension the software solution claims |

Rules:

1. Every requirement of the class is met at assurance level 1 or higher (see *Assurance levels*). Higher levels are optional, and GovStack's marketplace shows them.
2. A software solution that does not meet one `REQUIRED` requirement of a class does not hold that class.
3. The share of `RECOMMENDED` requirements met is reported, and does not decide the class. Neither does API operations conformance.
4. A software solution may hold the Building Block Software class for several Building Blocks. It holds the Compatible Software class once.

## Assessing the requirements

Rules:

1. Only `PUBLISHED` requirements are assessed.
2. A requirement is met by what the software solution does, in its own design. A software solution can meet a `SERVICE_API` requirement through an operation that differs from the operation of the contract named in `api_operation_id`. Whether it offers that operation in the contract's shape is the subject of *API operations conformance*.
3. Which extensions a software solution claims, and which requirements then apply, follows *Conformance* in `chapters/functionalities_and_extensions.md`.
4. A requirement whose condition does not hold for a software solution, such as an API rule where the software solution offers no API, is not applicable: neither met nor not met, and left out of the shares reported. The condition is part of the requirement's statement or `documentation`.
5. Each result carries an assurance level (see *Assurance levels*).

# API operations conformance

Functional conformance says what a software solution does. API operations conformance says whether a client written against a Building Block's contract can call the software solution without an adapter. It serves integrators, and AI agents that call or adapt GovStack APIs. It is informative: it does not decide the functional conformance class, and it is not a condition for being listed on GovStack's marketplace.

API operations conformance is assessed for a software solution that claims a Building Block whose specification has its own contract in `resources/api.yml` (specification maturity 2 or higher). A specification that reaches maturity 2 by referencing a domain standard has no contract of its own to compare with; the standard's own conformance suite applies instead.

It is assessed **per operation** of the contract. Each operation has its own result and its own assurance level, as a requirement has. A path is not the unit, because one path usually carries several operations, such as reading and deleting an item.

## Mapping the operations

A software solution keeps its own paths and operation identifiers. In the OpenAPI document it submits, it marks which of its operations serves which operation of the contract, with the extension field `x-govstack-operation`:

```yaml
paths:
  /v2/records:
    get:
      operationId: getRecords
      x-govstack-operation: listItems
```

The testing application checks that every mark names an operation that exists in the contract. An operation of the contract that no mark names is not offered.

## Comparing each operation with the contract

For each marked operation, the testing application compares the parameters, request body and responses with those of the contract operation. Paths and operation identifiers may differ: the marks connect them. The comparison asks one question:

> **Does a client written against the contract keep working without change?**

| Difference in the software solution's operation | Client keeps working? | Result |
|---|---|---|
| Other path or `operationId` | Yes, the mark connects them | No difference |
| Returns response fields the contract does not have | Yes, where clients ignore fields they do not know | Note |
| Ignores an optional request field of the contract | Mostly | Note |
| Accepts as optional a request field the contract requires | Yes, the client always sends it | No difference |
| Lacks a response field the contract requires, or returns it as optional | No | Breaking |
| Requires a request field the contract does not have, or has as optional | No, the client does not send it | Breaking |
| Renames a field or parameter, or changes its type or format | No | Breaking |
| Takes a request of another structure, such as one item where the contract sends a list | No | Breaking |

Each operation of the contract gets one result:

- **Compatible:** marked, with no difference.
- **Compatible with notes:** marked, with only differences marked *Note*.
- **Incompatible:** marked, with at least one breaking difference. An adapter is needed.
- **Not offered:** not marked.

The comparison applies the client side of *Interface changes* in `chapters/versioning_and_change_documentation.md`: the differences that break a client there break a client here.

## Reporting the results

Rules:

1. The share of the contract's operations that are compatible, or compatible with notes, is reported, with the assurance level of each result.
2. The comparison report is published with the results, for every marked operation, including the incompatible ones. It lists each difference, and is the starting point for anyone who writes an adapter.
3. API operations conformance concerns the shape of the operations. It does not show that an operation behaves as the contract describes. Behaviour is the subject of functional conformance, through the `SERVICE_API` requirements that name the operation.

# Assurance levels

Every result carries one assurance level. The levels test the same thing with stronger evidence, so a result has exactly one level, and a higher level includes everything a lower one shows.

An assurance level here describes evidence for a result of conformance. It is not a level of assurance of identity, such as those of eIDAS or NIST SP 800-63, which some Building Block specifications use.

## Assurance levels of functional conformance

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

## Assurance levels of API operations conformance

| Assurance | Procedure | Shows |
|---|---|---|
| 0 Not assessed | — | Nothing |
| 2 Manually tested | The vendor submits its OpenAPI document. The testing application checks the marks and compares each marked operation with the contract | The operations as the vendor's document describes them |
| 3 Automatically tested | In addition, the testing application sends the contract's example requests to a deployment of the software solution, and validates each response against the contract | The operations as the deployment offers them |

Level 2 needs the contract of specification maturity 2; level 3 also needs its examples, which maturity 2 requires. There is no level 1: once a specification has a contract, the check at level 2 can run, so a declaration adds nothing.

# GovStack's marketplace

GovStack's marketplace lists software solutions by functional conformance class:

- **Compatible Software:** software solutions that hold the Compatible Software class and no Building Block Software class.
- **Building Block Software:** software solutions that hold the Building Block Software class, listed under each Building Block and version, with the extensions they claim (see *Conformance* in `chapters/functionalities_and_extensions.md`).

Each listed software solution shows up to three markers.

| Marker | Shows | Example |
|---|---|---|
| Requirements met | All `REQUIRED` requirements of the class met, and the share of `RECOMMENDED` ones met | REQUIRED: all · RECOMMENDED: 64 % |
| Requirement assurance | The share of results tested at assurance level 2 or 3: for the `REQUIRED` requirements, and for the `RECOMMENDED` requirements the software solution meets. The count per assurance level is on the detail page | REQUIRED: 83 % tested · RECOMMENDED: 40 % tested |
| API operations | The share of the contract's operations that are compatible, or compatible with notes, and the share of those tested on a deployment (assurance level 3). Building Block Software only, when its specification has its own contract. The result of each operation and the comparison report are on the detail page | 90 % compatible · 60 % tested on the deployment |

The `RECOMMENDED` share of *Requirement assurance* counts only the requirements the software solution meets. A recommendation it does not meet lowers *Requirements met*, and is not counted a second time.
