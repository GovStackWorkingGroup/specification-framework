---
title: Abstract Example
---

The examples in the chapters of the Specification Framework describe one fictional Building Block, the **Example Building Block** (`govstack:spec:bb:example`). Its names are placeholders that show the shape of a specification, not the content of any real one. Replace each with the names of your own Building Block.

## Domain

The Example Building Block performs **Role B** in a fictional Domain Reference Architecture, `govstack:ra:example`. The other roles in that domain are:

| Role | Played by | Exchanges with the Building Block |
|---|---|---|
| Role P | System P | Protocol P, defined in `govstack:ra:example` |
| Role Q | System Q | Protocol Q, defined in `govstack:ra:example` |
| Registry operator | Registry R | Lookups that Protocol Q depends on, operated in some deployments only |

A person, the **End User**, uses the Building Block directly.

## Capabilities

| Id | Title | Outcome |
|---|---|---|
| `capability-a` | Capability A | An outcome every conformant software solution provides |
| `capability-b` | Capability B | An outcome the core provides, and Extension Y adds to |
| `capability-c` | Capability C | An outcome only Extension X provides |

## Core, extensions and functionalities

```text
modules/
  core/
    introduction.md
    functionalities/
      functionality-a.md       # conformance: CORE; realises capability-a
      functionality-b.md       # conformance: CORE; realises capability-a, capability-b
      functionality-c.md       # conformance: CORE; realises capability-b
  extensions/
    extension-x/               # id: extension-x; towards Role P
      introduction.md
      functionalities/
        functionality-x.md     # conformance: EXTENSION, extension: extension-x; realises capability-c
    extension-y/               # id: extension-y; towards Role Q; requires extension-x
      introduction.md
      functionalities/
        functionality-y.md     # conformance: EXTENSION, extension: extension-y; realises capability-b
```

| Module | Conformance | Functionalities | Requires | Why it is a separate module |
|---|---|---|---|---|
| Core | Core | Functionality A, Functionality B, Functionality C | | Every conformant software solution needs it |
| Extension X | Extension | Functionality X | | An obligation towards Role P that not every deployment has |
| Extension Y | Extension | Functionality Y | Extension X | An obligation towards Role Q that depends on Registry R, which not every deployment operates |

Real extension ids name the extension, as `records-management`. `extension-x` and `extension-y` are placeholders only. The core has no id.

## Options

Functionality A holds a variation point, requirement 30: the Example Building Block accepts items of at least one kind ([Requirements, *Options*](../modules/extensions/normative/functionalities/requirements.md#options)).

| Requirement | Key | Option | Met by |
|---|---|---|---|
| 30.1 | `kind-a` | Items of Kind A, from an imported file | The core alone |
| 30.2 | `kind-b` | Items of Kind B, from an imported file | The core alone |
| 30.3 | `kind-p` | Items of Kind P, supplied by System P | Claiming Extension X |

Kind A and Kind B are plain options because their statements say everything about them. If each brought requirements of its own, such as checking the signature of an item of Kind B, each would be an extension too. The core would then need at least one extension, and the Example Building Block would still be autonomous ([Modules and Functionalities, *Autonomous Building Blocks*](../modules/extensions/normative/functionalities/modules-and-functionalities.md#autonomous-building-blocks)).
