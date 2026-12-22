---
title: Keep observability mandatory and make interaction optional
status: closed
date: 2026-11-23
updated:
  - date: 2026-12-22
    message: "Rewritten to record the decision the Architecture Working Group took on 9 December 2026. The first draft proposed the opposite: removing `observability` and inferring it from `interaction` (now Option 4). Also changes the default of `observability` to `OBSERVABLE`, which that meeting did not discuss."
decision-makers:
  - Architecture Committee
consulted:
  - Architecture Working Group
  - Document Management Working Group
  - GovStack Technical Committee
informed:
  - All Working Groups
  - GovMarket
---
<!-- markdownlint-disable-next-line MD025 -->
# Keep observability mandatory and make interaction optional

## Context and Problem Statement

Two fields of a requirement describe how it is checked (`chapters/requirements.md`, *Classifiers*):

| Field | Values | Answers |
|---|---|---|
| `observability` | `OBSERVABLE`, `AUDITABLE` | Whether it is verified from outside the running system, or by inspecting evidence |
| `interaction` | `SERVICE_API`, `CONSUMED_API`, `PROTOCOL`, `EVENT`, `USER_INTERFACE`, `DEVICE`, `FILE`, `INTERNAL` | Where a tester has to stand to see it met: across which boundary, or at none |

`observability` was agreed by the Architecture Working Group, and Working Groups have already classified their requirements with it. `interaction` was added later, in a draft of the *Requirements* chapter, without a decision of its own.

The two overlap. A requirement that crosses a boundary can usually be observed there, and one that crosses none usually needs an audit. Authors fill in both by hand, and nothing says whether both are needed. The question is which of the two every requirement must carry.

### What the Document Management draft shows

The Document Management draft (`bb-file-management`, v0.6), whose `interaction` values were filled in with the help of an AI tool, sets both fields on all of its 150 requirements:

| `interaction` | `OBSERVABLE` | `AUDITABLE` |
|---|---|---|
| `SERVICE_API` | 113 | 1 |
| `USER_INTERFACE` | 10 | |
| `FILE` | 10 | |
| `EVENT` | 5 | |
| `CONSUMED_API` | 1 | |
| `PROTOCOL` | 1 | |
| `INTERNAL` | 3 | 6 |

* **Most values are the same.** 114 of the 150 requirements (76%) are `SERVICE_API`. `interaction` tells a reader something they would not have assumed for only about a quarter of them.
* **The fields mostly agree.** In 146 of the 150, `INTERNAL` goes with `AUDITABLE` and every other type with `OBSERVABLE`. The extra detail in `interaction` matters mainly to whoever writes the test.

## Decision Drivers

* Authors and readers who are not testers can understand and fill in every mandatory field
* GovMarket and the compliance process know, for every requirement, whether it is tested or audited
* Specifications being written today, the Wallet included, can comply without waiting for full test coverage, which is years away for most of them
* A field is mandatory only if something defined depends on it
* What test authors need to know can still be recorded where it is known
* A value that is not known is left empty, not guessed

## Considered Options

* **Option 1:** Keep both fields mandatory, and check that they agree
* **Option 2:** Keep `observability` mandatory, and make `interaction` optional metadata
* **Option 3:** Keep `observability`, and remove `interaction`
* **Option 4:** Remove `observability` from Building Block specifications, and infer it from `interaction`

## Decision Outcome

Chosen option: **Option 2**, `observability` mandatory and `interaction` optional. Decided by the Architecture Working Group on 9 December 2026.

`observability` treats the Building Block software as a black box: a requirement can be checked from outside, or it cannot. That is simple for authors to decide and for readers to understand, and it is what GovMarket needs. `interaction` is harder to understand, adds information for a minority of requirements, and has no defined use in tests yet. It stays available for the Working Groups that need it.

### Rules

1. Every requirement has an `observability`. Its values and their definitions do not change. The default, when the field is missing, changes from `AUDITABLE` to `OBSERVABLE`.
2. `interaction` is optional metadata, not a classifier. A requirement without it is complete, and takes part in compliance like any other.
3. A Working Group fills in `interaction` where it helps, for example when it plans to write test cases. Specifications such as the Wallet fill it in where they can.
4. `interaction` is never guessed. When the information is not there, the field stays empty. This applies to people and to AI tools alike.
5. The two fields are independent. `observability` is not derived from `interaction`, and `INTERNAL` does not mean `AUDITABLE`.

`OBSERVABLE` is the default because a Building Block is assessed as a black box wherever possible, and most requirements can be checked from outside. `AUDITABLE` is the exception: it asks a vendor to produce evidence, so a Working Group chooses it on purpose and lists that evidence in `documentation`.

The `interaction` field is marked "(optional)", not "experimental". That label was considered and rejected, because it would discourage Working Groups from using the field at all.

### The list of values is not final

The values come from an ISO requirements-engineering standard, not from experience with GovStack tests. The Working Group has already found:

* **Gaps:** server-sent events, WebSockets and input from sensors have no clear place.
* **An overlap:** an `EVENT` can also be seen as a `SERVICE_API` or a `CONSUMED_API` over a messaging channel.

The list will be revised as writing tests shows which distinctions are needed. Because the field is optional and takes no part in compliance, revising it does not affect the conformance of any software solution.

### Versioning

| Field | Change | Release |
|---|---|---|
| `observability` | `OBSERVABLE` ↔ `AUDITABLE`, demand unchanged | MINOR, as before: GovMarket re-verifies the requirement |
| `interaction` | added, corrected or removed, statement unchanged | PATCH |

### Consequences

* *Requirements* (`chapters/requirements.md`) changes the default of `observability` to `OBSERVABLE`. It moves *Interaction types* to the end of the classifier descriptions, marks it "(optional)", and says when to fill it in. Its rules apply only to requirements that carry the field.
* *Structure of Specifications* and `bb-template` mark `interaction` as optional in the functionality file template. `observability` stays.
* *Functionalities and Extensions* no longer assumes that every requirement has an `interaction` when it describes the *Interfaces* table.
* *Versioning and Change Documentation* updates its *Classifier changes* table as above.
* The instructions for AI tools, in the `govstack-skills` repository, say not to invent `interaction` values.
* The `publications-compiler` reads `observability` for every requirement, with `OBSERVABLE` as the default, does not derive it from `interaction`, and does not warn when `interaction` is missing. Checks that depend on `interaction` run only on requirements that carry it.
* A specification that leaves `observability` out of a requirement meant to be audited writes `AUDITABLE` explicitly. No other specification has to change.

### Confirmation

Confirmed by the Architecture Working Group on 9 December 2026. Implemented in `chapters/requirements.md`, `chapters/structure_of_specifications.md`, `chapters/functionalities_and_extensions.md` and `chapters/versioning_and_change_documentation.md`. `bb-template`, the `publications-compiler` and `govstack-skills` follow in their own repositories.

## Pros and Cons of the Options

### Option 1: Keep both mandatory, and check that they agree

* Good, because every requirement tells the test author which set-up it needs
* Good, because a check would catch classification mistakes, such as a `SERVICE_API` requirement marked `AUDITABLE`
* Bad, because existing specifications, the Wallet included, would not comply until every requirement is classified
* Bad, because authors have to understand and fill in a field that adds information for a minority of requirements
* Bad, because it makes metadata mandatory before anything defined uses it

### Option 2: Keep `observability` mandatory, and make `interaction` optional

* Good, because the mandatory field is the one authors and readers understand
* Good, because GovMarket and the compliance process know how every requirement is verified, and existing specifications barely change
* Good, because Working Groups that write tests can record what they know, and their experience shows how to improve the list of values
* Neutral, because tools cannot rely on `interaction` being there
* Bad, because the two fields can still disagree where both are set

### Option 3: Keep `observability`, and remove `interaction`

* Good, because it is the simplest model to write and to read
* Bad, because specifications that already know where a requirement is exercised lose the place to record it
* Bad, because the categories would have to be rebuilt from nothing when tests are written

### Option 4: Remove `observability`, and infer it from `interaction`

The first draft of this ADR recommended this option: `INTERNAL` is audited, and every other type is observed.

* Good, because how a requirement is verified is recorded once, so two fields cannot disagree
* Bad, because the harder of the two fields becomes the one every requirement must carry
* Bad, because existing specifications would lose a classification their Working Groups have already agreed, and would have to add another before they comply
* Bad, because a wrong or guessed `interaction` silently changes how the requirement is verified
* Bad, because `INTERNAL` has to be redefined, so that "keeps items across a restart" becomes a `SERVICE_API` requirement
* Bad, because the cross-functional requirements carry no `interaction`, and would need a different rule

## Left for later

* **The list of values**, as described above.
* **How specifications are displayed.** The renderer could tuck secondary metadata, `interaction` included, into a drop-down below the main fields. This was suggested in the discussion and not decided.

## More information

* `chapters/requirements.md`, *Observability* and *Interaction types*
* `chapters/versioning_and_change_documentation.md`, *Classifier changes*
* `bb-file-management`, v0.6, the requirement files
* ARCH-ADR-5, *Separate a requirement's obligation level from its lifecycle status*
