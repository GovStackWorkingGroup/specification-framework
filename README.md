# GovStack Specification Framework

The rules every GovStack publication follows, whatever its type, and how to write GovStack specifications and requirements.

- `modules/core/` holds the requirements every publication meets.
- `modules/extensions/` holds one extension per type of publication, such as `building-block`, `ra` and `guides`.
- `chapters/` explains them. Start with [Compiling Publications](chapters/compiling_publications.md) for what a publication repository contains.

The [GovStack compiler](https://github.com/GovStackWorkingGroup/publications-compiler) reads its rules from `modules/`, and checks this publication with them too.
