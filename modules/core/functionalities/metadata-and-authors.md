---
title: Metadata and Authors
description: |
  A publication says what it is, who owns it, which versions it has and who wrote them, under identifiers that never change.
realises: [publication-compilation, reader-orientation]
conformance: CORE
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` of the form `govstack:<class>`, `govstack:<class>:<name>` or `govstack:<class>:<node>:<name>`."
    documentation:
    test: resources/tests/core/metadata-and-authors/form_of_the_urn.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` that is not in a retired namespace."
    documentation:
    test: resources/tests/core/metadata-and-authors/retired_namespaces.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` in a publication namespace of *GovStack Namespaces*."
    documentation:
    test: resources/tests/core/metadata-and-authors/publication_namespaces.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` whose type has an extension of the Specification Framework."
    documentation:
    test: resources/tests/core/metadata-and-authors/type_of_the_urn.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` for which *GovStack Namespaces* gives a publication path."
    documentation:
    test: resources/tests/core/metadata-and-authors/publication_path.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has an approved proposal record in the GovStack Index."
    documentation:
    test:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `metadata.yml` that is a valid YAML map."
    documentation:
    test: resources/tests/core/metadata-and-authors/metadata_file.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives its `name`, `abstract`, `repository`, `urn`, `owner_group` and `versions` in `metadata.yml`."
    documentation:
    test: resources/tests/core/metadata-and-authors/required_metadata.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no key in `metadata.yml` that the Specification Framework does not define."
    documentation:
    test: resources/tests/core/metadata-and-authors/unknown_metadata.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `name` that does not end with its publication type."
    documentation:
    test: resources/tests/core/metadata-and-authors/name_without_type.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives its `repository` as an absolute `https` URL."
    documentation:
    test: resources/tests/core/metadata-and-authors/repository_url.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives as `repository` the repository it is compiled from."
    documentation:
    test: resources/tests/core/metadata-and-authors/repository_it_is_compiled_from.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives its `url`, when it has one, as an absolute `https` URL."
    documentation:
    test: resources/tests/core/metadata-and-authors/url_of_the_publication.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives a `url`, when it has one, whose path is the one derived from its `urn`."
    documentation:
    test: resources/tests/core/metadata-and-authors/path_of_the_url.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives as `owner_group` the identifier of a Working Group or a team."
    documentation:
    test: resources/tests/core/metadata-and-authors/owner_group.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has an `owner_group` that is recorded in the GovStack Index."
    documentation:
    test:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one version, each as a map of fields."
    documentation:
    test: resources/tests/core/metadata-and-authors/list_of_versions.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists each version number once."
    documentation:
    test: resources/tests/core/metadata-and-authors/versions_listed_once.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every version a `version`, a `release_date` and a `short_description`."
    documentation: "`release_date` and `short_description` may be empty."
    test: resources/tests/core/metadata-and-authors/fields_of_a_version.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every `release_date` as an existing date in the form `YYYY-MM` or `YYYY-MM-DD`."
    documentation:
    test: resources/tests/core/metadata-and-authors/release_dates.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication marks exactly one version with `latest: true`."
    documentation:
    test: resources/tests/core/metadata-and-authors/latest_version.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication omits `latest` from every version that is not the latest."
    documentation:
    test: resources/tests/core/metadata-and-authors/latest_only_when_true.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication numbers its versions by semantic versioning."
    documentation: "The forms the compiler accepts, such as `1.0-draft`, are wider than semantic versioning until this is settled."
    test: resources/tests/core/metadata-and-authors/version_numbers.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives no version a `url_suffix`."
    documentation: "The URL of a version is derived from `urn` and `version`."
    test: resources/tests/core/metadata-and-authors/no_url_suffix.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one person in `authors.yml`."
    documentation:
    test: resources/tests/core/metadata-and-authors/list_of_authors.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every person a `name`, `roles` and a `urn`."
    documentation:
    test: resources/tests/core/metadata-and-authors/fields_of_an_author.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication identifies every person as `govstack:person:<id>`."
    documentation:
    test: resources/tests/core/metadata-and-authors/person_identifiers.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists every person once."
    documentation:
    test: resources/tests/core/metadata-and-authors/authors_listed_once.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every person the identifier derived from their name."
    documentation:
    test: resources/tests/core/metadata-and-authors/identifiers_from_names.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives the `url` of a person, when it has one, as an absolute `https` URL."
    documentation:
    test: resources/tests/core/metadata-and-authors/urls_of_authors.py
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no key in `authors.yml` that the Specification Framework does not define."
    documentation:
    test: resources/tests/core/metadata-and-authors/unknown_author_keys.py
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every person one or more of the roles `Author`, `Editor`, `Contributor` and `Reviewer`."
    documentation:
    test: resources/tests/core/metadata-and-authors/roles.py
---

This page describes `metadata.yml`, which says what a publication is and which versions it has, and `authors.yml`, which credits the people who made this version.

## Publication Identifier

Namespaces, publication paths and the extension of each namespace are listed in the GovStack Process (`govstack:process`), chapter *GovStack Namespaces*.

## Publication Metadata

`metadata.yml` identifies the publication and lists its versions.

```yaml
---
name: Wallet
abstract: |
  One paragraph that says what the publication is.
url: https://specs.govstack.global/bb/wallet/
repository: https://github.com/GovStackWorkingGroup/bb-wallet
urn: govstack:spec:bb:wallet
owner_group: govstack:wg:cfid
versions:
  - version: 1.2.0
    release_date: 2026-06
    short_description: Adds credential presentation.
    latest: true
  - version: 1.1.0
    release_date: 2025-11-20
    short_description:
```

| Field | Required | Content |
|---|---|---|
| `name` | yes | The short name of the publication, such as `Wallet`. The compiler adds the publication type. |
| `abstract` | yes | One paragraph that says what the publication is. |
| `url` | no | Informative: where to find the publication, for someone who has only the repository. It does not set where the publication is served, which the compiler derives from `urn` (see *GovStack Namespaces*, *Publication URLs*). |
| `repository` | yes | The repository the publication is compiled from. |
| `urn` | yes | The publication's identifier (see *GovStack Namespaces*). It names the publication, not a version, and decides the URL it is served at. |
| `owner_group` | yes | The group that owns the publication: a Working Group, `govstack:wg:<id>`, or a team, `govstack:team:<id>`. |
| `versions` | yes | One entry per version (see *Versions*). |
| `capabilities` | in a specification | The capabilities the specification offers (see [Modules and Functionalities, *Capabilities*](../../extensions/normative/functionalities/modules-and-functionalities.md#capabilities)). No other publication has them. |

## Versions

`metadata.yml` lists every version of the publication under `versions` (see *Publication Metadata*). Each entry has these fields:

| Field | Required | Content |
|---|---|---|
| `version` | yes | The version number. |
| `release_date` | yes, may be empty | `YYYY-MM` or `YYYY-MM-DD`. |
| `short_description` | yes, may be empty | One sentence that says what the version changes. |
| `latest` | exactly one entry | `true` on the version served at the publication URL. Omitted on every other entry. |

A version has no URL field. The compiler derives the version URL from `urn` and `version`, by the
rules in *GovStack Namespaces*, *Publication URLs*.

How to choose the number of a version is described in [Versions and Changes](../../extensions/normative/functionalities/versions-and-changes.md).

## Authors

`authors.yml` lists the people credited in **this** version. It does not carry over authors from
earlier versions.

```yaml
---
authors:
  - name: Yuliia Kravchenko
    roles: [Author]
    urn: govstack:person:yuliia-kravchenko
    url: <GovStack website>/<person page>
```

| Field | Required | Content |
|---|---|---|
| `name` | yes | The person's name as it is shown in the publication. |
| `roles` | yes | One or more of `Author`, `Editor`, `Contributor`, `Reviewer`. |
| `urn` | yes | The person's identifier, `govstack:person:<id>`. Use the same identifier in every publication the person is credited in (see *GovStack Namespaces*, *Person identifiers*). |
| `url` | no | The person's page on a GovStack website. The pages are built later from the person records in the GovStack Index. |
