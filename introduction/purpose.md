---
title: Purpose
---

This publication sets the rules that every GovStack publication follows, and the further rules of those that state requirements.

## Value

GovStack publishes specifications, reference architectures, guides, terminologies and the process it works by. Different Working Groups write them, and governments, vendors and integrators read them together. The GovStack Specification Framework exists so that these readers can find, compare, cite and rely on any of them in the same way, whoever wrote it.

Without common rules, each Working Group decides what its publication contains, how it numbers its requirements and what a new version means. A reader has to learn each publication anew, and no tool can check any of them. This publication provides:

- **Publication Compilation.** Every GovStack publication can be checked, rendered and cited by the same tools, whatever its type and whoever wrote it.
- **Reader Orientation.** A reader finds what a publication is about, who wrote it and what it asks for, without reading all of it.
- **Requirement Verifiability.** Everyone who reads a requirement reaches the same conclusion about whether it is met. Only publications that state requirements provide this one.

Requirements are an essential part of what GovStack offers. They allow a builder to identify precisely what is expected from a system, an implementer to identify whether a software product performs the minimum functionalities required, and a procurer to measure offers or write contracts. When they are applied as a policy, in one organisation or across several, they make interoperability between software systems possible. This only works if they are well formed: unambiguous enough that a reader can tell what conformance demands, and structured enough that a tool can check it.

## Place among GovStack publications

What separates a GovStack specification from other publications is that it contains requirements that can be tested against, which makes it an instrument for evaluation[^spec-definition]. Each publication identifier starts with a class, which records what the publication asserts requirements about:

| Class | Asserts requirements about | Publications |
|---|---|---|
| `govstack:spec` | publications | This publication |
| `govstack:spec:cfr` | software | The Cross-Functional Requirements: interoperability of protocols, and the minimum practices interoperability is built upon |
| `govstack:spec:bb:*` | software | Building Block Specifications: interoperability for common technology components, prioritising replaceability of the essential characteristics across compliant implementations |
| `govstack:ra:*`, `govstack:guide:*`, `govstack:terminology`, `govstack:process` | nothing | Reference architectures, guides, terminologies and the GovStack Process |

This publication is itself a GovStack publication, so it governs itself: `govstack:spec` conforms to `govstack:spec`. ISO/IEC Directives Part 2 has the same property, for the same reason: a document setting out how normative documents are written is itself a normative document.

Two other publications complete it. The GovStack Process (`govstack:process`) sets which types of publication exist and how they are proposed, reviewed and retired. The GovStack Architecture (`govstack:ra:architecture`) describes the systems that specifications serve, in [GovStack Interoperability](govstack:ra:architecture#govstack-interoperability) and [Building Block Approach](govstack:ra:architecture#building-block-approach).

## Footnotes
[^spec-definition]: from ./terminology#specification and originally from ./references#SEVOCAB
- (1) information item that identifies, in a complete, precise, and verifiable manner, the requirements, design, behavior, or other expected characteristics of a system, service, or process (ISO/IEC/IEEE 15289:2019 Systems and software engineering--Content of life-cycle information items (documentation), 5.24) 
- (2) detailed formulation, in document form, which provides a definitive description of a system for the purpose of developing or validating the system (ISO/IEC 2382:2015 Information technology -- Vocabulary) 
- (3) information part that identifies, in a complete, precise and verifiable manner, the requirements, design, behavior, or other expected characteristics of an entity (ISO/IEC/IEEE 42010:2022, Software, systems and enterprise  Architecture description, 3.16) 
- (4) concrete representation of a model in some notation (ISO/IEC 10746-2:2009 Information technology -- Open Distributed Processing -- Reference Model: Foundations, 7.4) 
- (5) attribute that is necessary to be present in a project deliverable to help meet or exceed a target business objective (A Guide to the Project Management Body of Knowledge (PMBOK(R) Guide) -- Eighth Edition)
