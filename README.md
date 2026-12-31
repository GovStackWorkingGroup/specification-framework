# GovStack Specification Framework

The rules every GovStack publication follows, whatever its type, and how to write GovStack specifications and requirements.

- `modules/core/` holds the requirements every publication meets.
- `modules/extensions/publication/` holds what a publication without requirements adds: reference architectures, guides, terminologies and the GovStack Process.
- `modules/extensions/normative/` holds what a specification adds.
- `resources/` holds working material, such as the guide to the preparatory work and an abstract example.

Each page in `modules/` states the rules on one topic and explains them. Start with the [Technical Overview](introduction/technical_overview.md), which says which rules apply to your publication and where to find them.

The [GovStack compiler](https://github.com/GovStackWorkingGroup/publications-compiler) reads its rules from `modules/`, and checks this publication with them too.
