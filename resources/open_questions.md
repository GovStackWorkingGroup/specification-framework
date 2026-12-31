---
title: Open Questions
---

These questions are for the Architecture Working Group.

## Requirements

1. How should the list of interaction types change? Server-sent events, WebSockets and input from sensors have no clear place in it, and `EVENT` overlaps with other types (question 3). ARCH-ADR-8 leaves the list open until writing tests shows what is needed.
2. Some requirement files carry a `type` field with the values `FUNCTIONAL`, `WEBSERVICE` and `INTERFACE`. Should it be dropped, now that `interaction` is optional? `WEBSERVICE` corresponds to `SERVICE_API`. `INTERFACE` and `FUNCTIONAL` have no single equivalent, so their `interaction` would be filled in only where it is known.
3. Is `EVENT` needed as a type of its own, or is it a `SERVICE_API` or `CONSUMED_API` over a messaging channel?
4. Should `contract` be a free reference, or a publication identifier with a defined anchor syntax, like requirement ids?
5. Is an interface requirement a separate type of requirement, or a functional requirement with an interaction type? The framework takes the second view.
6. Do the cross-functional requirements need interaction types of their own, for instance for logging or configuration files?
7. Do Service API and cross-functional requirements share the sequence of numbers of the functional requirements, or have their own, such as `#req-` and `#cfr-`?

## Departures from the current text

The page [Versions and Changes, *Deciding the release type*](../modules/extensions/normative/functionalities/versions-and-changes.md#deciding-the-release-type) departs from `requirements/use_semantic_versioning.md` in these places:

| The current text says | This proposal says | Why |
|---|---|---|
| A minor increment can add new "OPTIONAL or RECOMMENDED rules" | A minor increment can add RECOMMENDED requirements, and states that adding a REQUIRED requirement is major | `OPTIONAL` is not a classifier, and the current text does not say what adding a REQUIRED rule is |
| "Extensions to an existing enumerated value set" are minor | It depends on whether the software solution accepts or returns the values, and whether the set is declared open | A new value a software solution must accept breaks existing software solutions; a new value it may return breaks existing clients |
| "Clarifications that broaden but do not narrow acceptable behaviour" are minor | Broadening the intent of a REQUIRED requirement is major | Broadening breaks dependents, who could rely on the narrower behaviour from every conformant software solution |
| Patches "update references to external standards" | Updating a link is a patch; moving to another version of a standard is classified by its effect | A new version of a referenced standard can change what a software solution must do |
| Any classifier change requires a version bump | Each classifier change has a defined release type | So that two Working Groups make the same call |
| (not addressed) | Within a major version, the set of REQUIRED obligations is fixed | It follows from the two promises, and is what procurement needs |

## Versioning

1. **Two-sided compatibility.** This proposal treats a change as breaking if it hurts implementers *or* dependents, so relaxing a REQUIRED obligation is a major change. The alternative is to protect implementers only: a software solution that conformed keeps conforming, and relaxations become minor. That gives fewer major releases, but conformance to "Example 2" would then mean different things in different minor versions. Which does the Working Group want?
2. **New REQUIRED requirements.** Is the Working Group prepared to treat every new REQUIRED requirement as a major release, relying on *recommend first, require later* to keep major releases rare?
3. **Tolerant clients and open value sets.** Should the cross-functional requirements oblige every client to ignore response fields it does not recognise, and should value sets be open by default? Either would turn several breaking interface changes into minor ones, across every Building Block. Variation points are always open sets (ARCH-ADR-6).
4. **Observability changes.** Moving a requirement from `OBSERVABLE` to `AUDITABLE` does not change what a software solution must do, but it changes the evidence a vendor must produce. Is that minor, as proposed, or major?
5. **Release cadence.** Should there be a minimum interval between major releases of a specification, or a minimum number of minor releases between a deprecation announcement and the retirement?
6. **Unpublished requirements in releases.** Under ARCH-ADR-5, a release may contain `DRAFT` or `CANDIDATE` requirements to invite experimentation. This proposal treats changes to them as patch changes. Should introducing a significant body of draft requirements be signalled with a minor release instead?
7. **Changes to RECOMMENDED requirements.** Changing the intent of a RECOMMENDED requirement is minor here, because conformance is unaffected. An integrator that relies on a particular software solution implementing it is still affected. Is the changelog warning enough, or should these be major too?
8. **Where the changelog lives.** This proposal places `CHANGELOG.md` at the repository root. The repository outline in [Modules and Functionalities, *Repository outline*](../modules/extensions/normative/functionalities/modules-and-functionalities.md#repository-outline) would need to include it, and `requirements/keeping_changelog.md` would carry the rule as a requirement of this specification.
