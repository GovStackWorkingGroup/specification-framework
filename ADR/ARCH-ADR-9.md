---
title: Introduce API operations conformance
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
# Introduce API operations conformance

## Context and Problem Statement

The functional conformance class (Compatible Software or Building Block Software) says **what** a software solution does. In the current draft, a software solution meets a requirement in its own design. It can meet "the Example Building Block deletes an item on request" with an operation that deletes one item, even when the contract's operation deletes a list of items.

Two kinds of users need more than that:

* A developer who lets an AI coding agent write an adapter, so that a legacy software solution serves a Building Block's contract
* A citizen chatbot that calls the APIs of conformant software solutions through the Information Mediator, with no adapter

Both need to know whether a software solution offers the contract's operations, and in what shape.

Two earlier ideas are not part of this decision:

* **API Ruleset conformance** is dropped. The rules of the API Ruleset are cross-functional requirements, so a software solution of either class already meets them. Linting only raises the assurance level of the rules it checks, which the *Requirement assurance* marker already shows.
* **Interface conformance as a condition for the functional classes** would require every software solution to offer the contract's operations in the contract's shape. It is listed below as Option 4.

How should GovStack assess whether a software solution offers a Building Block's operations, and show the result?

## Decision Drivers

* Integrators and AI agents should see, before they connect, whether an adapter is needed, and for which operations
* Listing on GovStack's marketplace stays possible for legacy software solutions whose API differs from the contract
* Checks should be cheap and repeatable, and generated from the contract rather than written by hand
* A result must not promise more than the check shows: a check of an operation's shape does not show its behaviour
* It must work for specifications that reach maturity 2 by referencing a domain standard, which have no contract of their own

## Considered Options

* **Option 1:** No operation check. The contract serves as guidance only
* **Option 2:** An informative API operations conformance, checked per operation for compatibility with the contract, at assurance levels 2 and 3
* **Option 3:** An optional marker for the mapping alone, without a comparison of shapes
* **Option 4:** Offering the contract's operations in the contract's shape becomes part of meeting each `SERVICE_API` requirement

## Decision Outcome

*To be completed by the Architecture Committee.*

This record makes no recommendation. The current draft of `chapters/conformance.md` follows Option 2, so that the Working Groups can review a concrete text.

## Pros and Cons of the Options

### Option 1: No operation check

* Good, because there is nothing new to build or explain
* Bad, because integrators and AI agents learn whether an adapter is needed only when they try to connect
* Bad, because the contract has no visible effect on GovStack's marketplace, which gives vendors little reason to follow it

### Option 2: Informative API operations conformance with a compatibility check

API operations conformance is assessed per operation of the contract, as requirements are. The software solution marks which of its operations serves which operation of the contract, with `x-govstack-operation`. The testing application compares each marked operation with the contract, and asks one question: does a client written against the contract keep working without change? Each operation is compatible, compatible with notes, incompatible or not offered. GovStack's marketplace shows the share of the contract's operations that are compatible, with their assurance levels. It does not decide the functional conformance class.

At assurance level 2 the comparison runs on the OpenAPI document the vendor submits. There is no level 1: once a specification has a contract, the check at level 2 can run. At assurance level 3 the testing application also sends the contract's example requests to a deployment, and validates the responses. The comparison report is published, including for incompatible operations.

* Good, because the result answers the integrator's question directly: an adapter is needed or not, and for which differences
* Good, because the comparison report is a ready specification for an adapter, which an AI coding agent can use as it is
* Good, because the checks are generated from the contract and its examples; nobody writes them per requirement
* Good, because legacy software solutions can still be listed, and improve their share later
* Good, because a share is more informative than a single pass or fail, and a threshold can be added later without changing the assessment
* Bad, because it is one more result to explain next to functional conformance
* Bad, because the threshold depends on a rule of the API Ruleset that is not yet written: clients ignore response fields they do not know
* Bad, because the level 3 check needs test data and care with operations that change data
* Bad, because it is only open to Building Block Software whose specification has its own contract

### Option 3: Mapping marker only

The marks are checked, and nothing more. GovStack's marketplace shows the share of the contract's operations that are marked.

* Good, because it is the cheapest check, and still tells an AI agent where to look
* Bad, because "mapped" can be read as "compatible". A software solution that deletes one item, mapped to an operation that deletes a list, would count as mapped
* Bad, because the integrator still learns about differences only when connecting

### Option 4: Shape conformance as part of each `SERVICE_API` requirement

A `SERVICE_API` requirement is met only through the operation named in `api_operation_id`, in the contract's shape.

* Good, because every listed Building Block Software solution can be called without an adapter, which helps the chatbot use case most
* Good, because there is one claim per software solution, and no extra marker
* Bad, because the bar for listing rises sharply, and many legacy software solutions drop out
* Bad, because raising a specification from maturity 1 to 2 becomes a major release whenever it adds a contract for the Service API
* Bad, because it does not work for specifications that reference a domain standard and have no contract of their own

## More information

* `chapters/conformance.md`, *API operations conformance*
* `chapters/versioning_and_change_documentation.md`, *Interface changes*: the client side of that table sets the threshold of Option 2
* ARCH-ADR-8 (proposed): the Compatible Software class
