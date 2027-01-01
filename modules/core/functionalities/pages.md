---
title: Pages
description: |
  Every page renders the same everywhere, and none of its links, images or tags is broken.
realises: [publication-compilation, reader-orientation]
conformance: CORE
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication encodes every page in UTF-8."
    documentation:
    test: resources/tests/core/pages/encoding.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication writes the front matter of every page as a valid YAML map between two lines `---`."
    documentation:
    test: resources/tests/core/pages/front_matter.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every page a title."
    documentation:
    test: resources/tests/core/pages/titles.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no key in the front matter of a page that is not defined for that page."
    documentation:
    test: resources/tests/core/pages/unknown_front_matter.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication links only to files that exist."
    documentation:
    test: resources/tests/core/pages/links_to_existing_files.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication links to no path outside its repository."
    documentation:
    test: resources/tests/core/pages/links_inside_the_repository.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication links only to pages that `toc.yml` lists."
    documentation:
    test: resources/tests/core/pages/links_to_listed_pages.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps its images in `assets/`."
    documentation:
    test: resources/tests/core/pages/images_in_assets.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication refers to a file in `assets/` with a path from the root of the repository."
    documentation:
    test: resources/tests/core/pages/paths_to_assets.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication closes every tag that has a body."
    documentation:
    test: resources/tests/core/pages/closed_tags.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every tag its required attributes."
    documentation:
    test: resources/tests/core/pages/required_attributes.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives a tag only the attributes and the values defined for it."
    documentation:
    test: resources/tests/core/pages/accepted_attributes.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses only accepted tags, each alone on its line."
    documentation:
    test: resources/tests/core/pages/accepted_tags.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts no hint inside another hint."
    documentation:
    test: resources/tests/core/pages/nested_hints.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts every `tab` directly in `tabs`, and nothing else beside it."
    documentation:
    test: resources/tests/core/pages/tabs.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives the tabs of a group different titles."
    documentation:
    test: resources/tests/core/pages/titles_of_tabs.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts every `step` directly in `stepper`, and nothing else beside it."
    documentation:
    test: resources/tests/core/pages/steps.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts exactly one fenced code block in every `code` tag."
    documentation:
    test: resources/tests/core/pages/code_blocks.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives a title to every `content-ref` whose target has none."
    documentation:
    test: resources/tests/core/pages/titles_of_cards.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives the `url` of every `embed` as an absolute `https` URL."
    documentation:
    test: resources/tests/core/pages/embeds.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication includes only Markdown files, and none that includes itself."
    documentation:
    test: resources/tests/core/pages/includes.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication includes no page that `toc.yml` also lists."
    documentation:
    test: resources/tests/core/pages/included_pages.py
---

What a page may contain is described in the GovStack Process (`govstack:process`), chapter *Writing Pages*.

## Tags

The tags are described in the GovStack Process (`govstack:process`), chapter *Writing Pages*. They are proposed in PROC-ADR-5: these requirements stay `DRAFT` until it is accepted.
