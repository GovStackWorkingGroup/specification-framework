---
title: Functionalities and Extensions
---

{% hint style="info" %}
This chapter describes the core and extensions adopted by the Architecture Working Group in ARCH-ADR-7 (`ADR/ARCH-ADR-7.md`), and the capabilities proposed in ARCH-TDR-1 (`ADR/ARCH-TDR-1.md`), which has not yet been decided.
{% endhint %}

A Building Block specification is organised by functionalities, and each functionality realises one or more capabilities. This chapter says what a capability is, what a functionality is, how the two are linked, and how a specification sorts its functionalities into a **core**, which every conformant software solution meets, and **extensions**, which a software solution may claim in addition to the core.

# Capabilities

A capability is an outcome the Building Block makes possible for its beneficiaries: "Credential Custody", "Selective Disclosure", "Holder Control". Capabilities are named in the *Purpose*, for a reader deciding whether the Building Block is relevant to them (`chapters/introductory_chapters.md`, *Value*).

A capability states **what**, never **how**. It names no product, vendor, protocol or technology, and it carries no requirements. Capabilities are informative: a software solution does not claim a capability and is not assessed against one. It is assessed against the functionalities that realise them.

Each capability is declared once, in `metadata.yml`:

```yaml
capabilities:
  - id: custody
    title: Credential Custody
    description: A person keeps the credentials issued to them and can use them whenever they need to.
  - id: disclosure
    title: Selective Disclosure
    description: A person shares only the attributes of a credential that a party needs to see.
```

| Field | Content |
|---|---|
| `id` | A short identifier, unique in the specification and never reused |
| `title` | A noun phrase, used in the *Purpose* |
| `description` | One sentence: the outcome, from the point of view of the beneficiary |

## Capabilities and functionalities

Capabilities and functionalities answer different questions, for different readers, and are cut along different lines:

| | Capability | Functionality |
|---|---|---|
| Answers | What the Building Block makes possible | What a conformant software solution does, and for which actor |
| Written for | A decision-maker or buyer reading the *Purpose* | An implementer or assessor reading the requirements |
| Carries requirements | No | Yes, in its own file |
| Core or extension | Neither. It follows from the functionalities that realise it | Exactly one of the two, in its `conformance` and `extension` fields, and shown by the folder its file sits in |
| Declared in | `metadata.yml`, `capabilities` | Its own file, in the `functionalities/` folder of its module under `modules/` |

A functionality names the capabilities it realises in its `realises` field. The link is many-to-many. One capability is often realised by several functionalities, and these may sit on both sides of the line between the core and an extension: in the Wallet, Credential Intake (core) and Credential Issuance (Issuance extension) both realise Credential Custody. One functionality may also realise several capabilities: Credential Management realises both Credential Custody and Holder Control.

A capability is therefore not a container for requirements. If it were, each requirement would belong to exactly one capability, and a capability that spans the core and an extension would have to be split in two, along a line drawn for conformance rather than for value.

Rules:

1. Every capability is realised by at least one functionality.
2. Every functionality realises at least one capability. A functionality that realises none serves no outcome the *Purpose* names: either the *Purpose* is missing a capability, or the functionality belongs elsewhere.
3. A capability that at least one core functionality realises is provided by every conformant software solution. A capability that only extension functionalities realise is provided only by software solutions that claim one of those extensions, and the *Purpose* says so.
4. When the core and an extension both realise a capability, the *Technical Overview* says what a software solution that claims the extension provides beyond the core.

A Domain Reference Architecture has capabilities of its own, in its capability map, and maps each one to a Building Block in a role (`govstack-process/chapters/reference_architectures.md`, Part 3). That mapping may cite the capabilities of a Building Block specification by their ids. The relationship runs one way, as for extensions: a Building Block's capabilities never reference a reference architecture.

# Functionalities

A functionality is a service the Building Block provides to an actor outside it, realised by a set of requirements. It is the unit a specification is organised by: each functionality has its own file in the `functionalities/` folder of the core or of one extension, under `modules/`, and the functionalities named in the Technical Overview are those files, with the same names (`chapters/structure_of_specifications.md`).

This follows the "feature" organisation of requirements in ISO/IEC/IEEE 29148: a feature is a service the system provides externally, which may need a sequence of inputs to produce its result. A functionality is such a feature, and the sequence of inputs and responses that realises it is its workflow, described in the body of its file.

A functionality file holds:

| Part | Where | Content |
|---|---|---|
| Title | front matter, `title` | The name of the functionality, as in the Technical Overview |
| Description | front matter, `description` | What the functionality provides, from the point of view of the business. No requirements language. The *Functionalities* table of the Technical Overview repeats it |
| Realises | front matter, `realises` | The ids of the capabilities, declared in `metadata.yml`, that the functionality realises |
| Conformance | front matter, `conformance` and `extension` | Whether the functionality is in the core or in an extension, and which one |
| Requirements | front matter, `requirements` | The requirements that realise the functionality |
| Body | below the front matter | Description, workflows and data structures. Free text that does not embed requirements |

A functionality is reached by an actor, directly or through another functionality. A functionality that no actor reaches is usually an internal mechanism, and may be better expressed as requirements of another functionality (`chapters/introductory_chapters.md`, *Functionalities*).

# Core and extension functionalities

Every functionality carries one classifier for conformance:

| Value | Meaning |
|---|---|
| `CORE` | Every conformant software solution meets this functionality |
| `EXTENSION` | A software solution meets this functionality if it claims the extension the functionality belongs to |

```yaml
---
title: Credential Issuance
description: |
   The holder obtains credentials from an issuer through the issuance exchange.
realises: [custody] # ids of capabilities declared in metadata.yml
conformance: EXTENSION # [CORE, EXTENSION]
extension: issuance # only when conformance is EXTENSION
requirements:
  - ...
---
```

`conformance` defaults to `CORE`. A specification with no extensions is all core.

## Layout

The core and each extension are **modules** of the specification. Each module has a folder under `modules/`, at the root of the repository, and each functionality file sits in the folder of the module its classifiers name:

```text
modules/
├── core/
│   ├── introduction.md
│   └── functionalities/
│       ├── credential-intake.md
│       ├── credential-management.md
│       ├── credential-presentation.md
│       ├── holder-consent.md
│       └── key-management.md
└── extensions/
    ├── issuance/
    │   ├── introduction.md
    │   └── functionalities/
    │       └── credential-issuance.md
    └── presentation/
        ├── introduction.md
        └── functionalities/
            └── presentation-exchange.md
```

| Folder | Holds |
|---|---|
| `modules/core/` | The functionalities whose `conformance` is `CORE` |
| `modules/extensions/<id>/` | The functionalities of one extension. The name of the folder is the extension's id |
| `introduction.md` | In each module: prose that introduces the module to a reader of the requirements. In an extension, its front matter also declares the extension |
| `functionalities/` | In each module: one file per functionality, in the format of the requirement file template (`chapters/structure_of_specifications.md`) |

A specification with no extensions has only `modules/core/`, and no `extensions/` folder.

The folder of a functionality file and its `conformance` and `extension` fields say the same thing twice: the folder for a reader of the repository and the table of contents, the fields for the compiler and the compliance process. The two must agree. When a folder disagrees with the fields of a file, the specification fails to compile, and the Working Group corrects whichever is wrong. To move a functionality to another module, change its fields and move its file in the same change.

## The core

The core is what makes a software solution an instance of the Building Block. A software solution that meets the core is a useful, conformant product on its own, even if it claims no extension.

The core of a specification is never empty, and never depends on an extension.

`modules/core/introduction.md` says what a software solution that meets only the core can do, and why that is enough to make it an instance of the Building Block. A reader who knows what the core guarantees knows what every conformant software solution guarantees.

## Extensions

An extension is a named set of one or more functionalities that a software solution may claim in addition to the core. A software solution that claims an extension meets every `REQUIRED` requirement in it, as it does for the core. An extension is therefore all or nothing: a software solution cannot claim half of one.

Each extension is declared once, in the front matter of its `introduction.md`. For `modules/extensions/issuance/introduction.md`:

```yaml
---
id: issuance # kebab-case; the name of the extension's folder
status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
title: Issuance
description: Obtaining credentials from an Issuer through the issuance exchange.
role: Credential Holder, towards the Credential Issuer
reference_architecture: govstack:ra:credentials # optional
requires: [] # ids of other extensions this one depends on
---
```

| Field | Content |
|---|---|
| `id` | A short identifier in `kebab-case`, lowercase words joined by hyphens, unique in the specification. The extension's folder carries the same name, `modules/extensions/<id>/`. Permanent once the extension is accepted: never changed and never reused |
| `status` | Where the extension is in its lifecycle (see *Status of an extension*). `DRAFT` when missing |
| `title` | The name used in the Technical Overview, the scope and GovMarket |
| `description` | One sentence: what a software solution that claims the extension can do that the core alone cannot |
| `role` | The role the Building Block performs through the extension, and towards whom. Optional when the extension serves no particular role |
| `reference_architecture` | The Domain Reference Architecture that describes that role. Optional |
| `requires` | Other extensions a software solution must also claim when it claims this one |

The body of the extension's `introduction.md` says what a software solution that claims the extension can do that the core alone cannot, written for a buyer deciding whether to require it, and why the extension is not core (see *Deciding what is core and what is an extension*). The *Core and extensions* section of the Technical Overview summarises every module in one table; the introduction of each module is where a reader of the requirements finds it in full (`chapters/introductory_chapters.md`).

The core has no `id` and no `status`. It is what the specification is, and it is released with every version.

### Status of an extension

An extension moves through the same lifecycle as a requirement (`chapters/requirements.md`, *Requirement status*; ARCH-ADR-5), as a whole:

| Status | Meaning | Can be claimed |
|---|---|---|
| `DRAFT` | Being written. Its id, functionalities and declaration may change freely | No |
| `CANDIDATE` | Submitted to the Working Group's review: is it an extension and not core, do its functionalities stand together, is its declaration complete | No |
| `ACCEPTED` | Approved by the Working Group, not yet in a released version. Its id is now permanent | No |
| `PUBLISHED` | In a released version of the specification | Yes |
| `DEPRECATED` | Retired. It keeps its folder, id and requirements, so that past claims can be audited, and may be reinstated as `PUBLISHED` | No new claims |
| `WITHDRAWN` | Abandoned before publication. Before acceptance it may be deleted or reopened as `DRAFT`; after acceptance it keeps its folder, so that its id is never reused | No |

The permitted transitions are those of a requirement: `DRAFT` to `CANDIDATE` or `WITHDRAWN`; `CANDIDATE` to `DRAFT`, `WITHDRAWN` or `ACCEPTED`; `WITHDRAWN` to `DRAFT`, only before acceptance; `ACCEPTED` to `PUBLISHED`, when a version containing it is released, or to `WITHDRAWN`; `PUBLISHED` to `DEPRECATED`; and `DEPRECATED` back to `PUBLISHED`.

The status of an extension and the status of its requirements work together:

- A requirement in an extension takes part in compliance only when both the requirement and its extension are `PUBLISHED`.
- A requirement is `PUBLISHED` only in an extension that is `PUBLISHED` or `DEPRECATED`. When a version is released, an `ACCEPTED` extension and the `ACCEPTED` requirements in it become `PUBLISHED` together.
- The one exception is a requirement already published elsewhere and moved into an extension that is not yet published, in a major release. It keeps its `PUBLISHED` status, since a published requirement never returns to an unpublished one, but it binds only once its new extension is published.
- A released version may contain extensions that are not yet published, so that implementations can experiment with them. They are rendered as not normative, and cannot be claimed.
- A `PUBLISHED` extension requires only `PUBLISHED` extensions, so that it can always be claimed.
- Deprecating an extension does not change the status of its requirements. They stop binding because the extension can no longer be claimed.

Rules:

1. A functionality is either core or in exactly one extension, and its file sits in the `functionalities/` folder of that module. Its requirements are not split between the two.
2. An extension may add to the behaviour of a core functionality when it is claimed. It may not weaken or replace a core requirement.
3. An extension may require other extensions. The core never depends on an extension, and there are no cycles.
4. A variation point (ARCH-ADR-6) may sit in an extension. It then binds only the software solutions that claim the extension.
5. With ARCH-ADR-6, `applies_when` may name an extension id, so that a requirement in a core functionality applies only to software solutions that claim the extension. Use it when the requirement belongs in the core functionality by meaning, for example "the wallet logs the verifier's identity for each presentation" in a transaction log that is core. Without ARCH-ADR-6, write such a requirement in a functionality of the extension.

# Deciding what is core and what is an extension

Start from the core. For each functionality, ask whether a product without it would still be an instance of the Building Block. If it would not, the functionality is core.

Make a functionality an extension when one of these holds:

| Reason | Example |
|---|---|
| **Some conformant products legitimately lack it.** The capability adds to the Building Block, and a product without it still does the Building Block's job | A Payments Hub that does not issue vouchers |
| **It is an obligation towards a role in a domain.** The functionality exists to work with a counterpart that follows the protocol of a particular domain, and not every deployment has that counterpart | A wallet's exchange with an Issuer that follows the issuance protocol of a credentials reference architecture |
| **It depends on infrastructure that not every deployment has.** | Checking issuers against a trust registry that a country may not operate |

The second reason follows from how reference architectures work. A Domain Reference Architecture carries no requirements. The obligations a Building Block has towards a role in it belong in the Building Block specification (`govstack-process/chapters/reference_architectures.md`, Part 5). When those obligations are not part of what makes a software solution an instance of the Building Block, they are an extension. This keeps the Building Block autonomous: a software solution can conform to the core without any counterpart following a domain's protocol.

An extension names the role it serves and the reference architecture that describes the role, for the reader. Its requirements cite the standards they use directly, and are complete without the reference architecture. The relationship still runs one way: a reference architecture references the specification, never the reverse.

## Other mechanisms, and when to use them instead

| The need | Use | Not an extension because |
|---|---|---|
| Every software solution does something, but may do it in one of several ways | A variation point with alternatives (ARCH-ADR-6) | The software solution cannot skip it |
| A behaviour improves quality and a software solution may skip it | A `RECOMMENDED` requirement | Nothing is claimed; GovMarket reports the share met |
| A whole specification is narrowed for one context, such as a country | A profile: a separate specification that extends this one | The narrowing is decided by someone other than the Working Group, for one context |
| The part can be assessed as a software component on its own | A separate Building Block specification | It does not need this Building Block's core |

## Warning signs

- **Every product would claim the extension.** It is core in disguise. Move it to the core.
- **The extension has no `REQUIRED` requirement.** Claiming it guarantees nothing. Write its requirements as `RECOMMENDED` requirements in the core instead.
- **The core cannot stand alone.** A software solution that meets only the core would not be useful. A functionality the core needs has been placed in an extension.
- **The extension can be assessed without the core.** It may be a separate Building Block.
- **Extensions multiply with each combination.** Two extensions that differ only in how they do the same thing are a variation point inside one extension.

# Conformance

- Every conformant software solution meets the core.
- A software solution declares the extensions it claims, in its conformance declaration. For each claimed extension, and each extension it requires, the software solution meets every `REQUIRED` requirement.
- The requirements of an extension that is not claimed are **not applicable**, neither passed nor failed. A `RECOMMENDED` requirement in an unclaimed extension is left out of the share GovMarket reports.
- GovMarket shows the claimed extensions as facts about the software solution, not as a score: "Wallet 2.0: core, Issuance, Presentation". A buyer can filter on them, and cite them in a procurement.
- A software solution can claim only a `PUBLISHED` extension, and is judged on the extension's `PUBLISHED` requirements (ARCH-ADR-5). An extension can be released before it is published, so that implementations can experiment with it before it binds anything.
- A `DEPRECATED` extension is not accepted in a new conformance declaration. GovMarket keeps the claims made while it was published, marked as deprecated.

# Versioning

An extension's requirements follow the rules of *Versioning and Change Documentation*, judged against the software solutions that claim the extension. Changes to the extensions themselves are classified as follows:

| Change | Release | Reason |
|---|---|---|
| Publishing an extension, or reinstating a deprecated one | minor | No existing claim changes |
| Changing the status of an extension that is not published, including withdrawing an accepted one | none of its own | Nothing a software solution can claim changes |
| Moving a functionality from the core into an extension | major | Every citation of the specification loses a guarantee |
| Moving a functionality from an extension into the core | major | Every software solution gains obligations |
| Moving a functionality from one extension into another | major | What each claim guarantees changes |
| Deprecating an extension | major | Software solutions that claim it lose their claim |
| Adding an extension to another one's `requires` | major | Software solutions that claim the first must now claim the second |

Capabilities are informative. Adding, rewording or removing a capability, or changing the functionalities that realise it, is on its own a **patch** change: no software solution's conformance changes. A capability id is never reused, so a citation of a capability in a reference architecture never comes to mean something else.

# Terms that sound alike

| Term | Means | Unit |
|---|---|---|
| **extends** | One specification inherits another, and may tighten it. Every Building Block specification extends the cross-functional requirements | A whole specification |
| **Profile** | A separate specification that extends a Building Block specification and narrows it for one context, such as a national profile | A whole specification |
| **Extension** | A named set of functionalities inside one Building Block specification, which a software solution may claim in addition to the core | Functionalities |
| **Variation point** | A requirement a software solution meets by meeting some of its alternatives (ARCH-ADR-6) | A requirement |

Do not use "optional" for an extension. In GovStack usage, "optional" already means `RECOMMENDED`.

# Example: the Wallet Building Block

The Wallet performs the Credential Holder role in the Issuer-Holder-Verifier model. What makes a product a wallet is that it holds credentials issued to its holder and presents them at the holder's direction. That is the core. The exchanges with Issuers and Verifiers follow the protocols of the credentials domain, and not every wallet takes part in them. They are extensions.

The Wallet declares three capabilities: Credential Custody (`custody`), Selective Disclosure (`disclosure`) and Holder Control (`control`).

| Functionality | Realises | Conformance | Extension |
|---|---|---|---|
| Credential Intake: receiving a credential the holder supplies, by a scanned code, a file or a link, and checking it before storage | `custody` | `CORE` | |
| Credential Management | `custody`, `control` | `CORE` | |
| Key Management | `disclosure` | `CORE` | |
| Holder Consent | `control` | `CORE` | |
| Credential Presentation: presenting a credential with only the attributes the holder agreed to disclose, at least by showing it for the verifier to scan | `disclosure` | `CORE` | |
| Credential Issuance: obtaining credentials from an Issuer through the issuance exchange | `custody` | `EXTENSION` | `issuance` |
| Presentation Exchange: answering a Verifier's request through the presentation exchange, with holder binding | `disclosure` | `EXTENSION` | `presentation` |

Every capability is realised by at least one core functionality, so every conformant Wallet provides all three. The extensions add to two of them: Credential Issuance adds a way to obtain credentials, and Presentation Exchange adds remote presentation with holder binding.

A product that holds keys but no credential issued by anyone, such as a crypto hardware wallet, fails the core. A wallet that imports credentials from files and presents them through the presentation exchange claims the `presentation` extension only. A wallet built for a credentials ecosystem claims both.

A complete worked example of the introductory chapters, with this split, is in `resources/examples/wallet/introduction/`.

# References

- ARCH-ADR-5, *Separate a requirement's obligation level from its lifecycle status*
- ARCH-ADR-6 (proposed), *Model alternative and conditional requirements*
- ARCH-ADR-7, *Organise a specification's functionalities into a core and extensions*
- ARCH-TDR-1 (proposed), *Declare capabilities and link functionalities to them*
- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*
- OGC 08-131r3, *The Specification Model — A Standard for Modular Specifications*, Open Geospatial Consortium, 2009
