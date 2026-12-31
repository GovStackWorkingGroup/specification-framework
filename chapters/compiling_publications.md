---
title: Compiling Publications
---

Every GovStack publication is compiled from its repository. Compiling a publication does three
things:

1. **It checks the publication.** The compiler checks that the repository has the files every
   publication needs, that they are well formed, and that the publication follows the rules of its
   type.
2. **It renders the book.** The compiler produces a static website of the publication, served at
   the publication's URL.
3. **It writes to the GovStack Index.** When a version is released, the compiler records that
   the version exists and where it is published, and records the people credited in it.

This chapter tells a Working Group what its repository must contain for compilation to succeed, and applies to every type of GovStack publication. The rules themselves are the requirements in `modules/` (see *Rulesets*): the chapter explains them, and the requirements apply if the two disagree.

Three chapters of the GovStack Process (`govstack:process`) are used here: *GovStack Namespaces* lists the identifiers and the URL of each publication, *Writing Pages* describes what a page may contain, and *GovStack Index* describes the records.

## Repository layout

Every publication repository has these files and folders at its root:

```text
.
├── .github/        CODEOWNERS and the compile workflow
├── ADR/            decision records of the Working Group
├── assets/         images and other files the pages use
├── introduction/   overview, scope, references and terminology
├── chapters/       the body of the publication; or modules/ if it is a specification
├── resources/      supporting material: APIs, tests, skills, scripts
├── LICENSE         the license to the publication
├── README.md       a readme file for orientation to people viewing the repository
├── CHANGELOG.md
├── RELEASE_NOTES.md
├── metadata.yml    what the publication is
├── authors.yml     who wrote this version
└── toc.yml         which pages are rendered, and in which order
```

A folder can be empty. The three `.yml` files are required.

A specification has requirements rather than chapters. Its body is in `modules/`, one folder for the
core and one for each extension, and it has no `chapters/` folder. The layout of a specification is
described in `chapters/structure_of_specifications.md`. This publication has both: its requirements
are in `modules/`, and its chapters explain them.

Files listed in `toc.yml` are named using `snake_case`, except for functionality files, which are named using `kebab-case`. Other files, such as those under `resources/` and `assets/`, can have any name.

## metadata.yml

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
| `versions` | yes | One entry per version. |
| `capabilities` | in a specification | The capabilities the specification offers (see `chapters/functionalities_and_extensions.md`, *Capabilities*). No other publication has them. |

Each entry in `versions` has these fields:

| Field | Required | Content |
|---|---|---|
| `version` | yes | The version number. |
| `release_date` | yes, may be empty | `YYYY-MM` or `YYYY-MM-DD`. |
| `short_description` | yes, may be empty | One sentence that says what the version changes. |
| `latest` | exactly one entry | `true` on the version served at the publication URL. Omitted on every other entry. |

A version has no URL field. The compiler derives the version URL from `urn` and `version`, by the
rules in *GovStack Namespaces*, *Publication URLs*.

## authors.yml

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

## toc.yml

`toc.yml` is the table of contents. It decides which pages are rendered and in which order.

```yaml
---
toc:
  introduction:
    - overview.md
    - scope.md
    - references.md
    - terminology.yml
  chapters:
    - first_chapter.md
    - second_chapter.md
  resources:
    - skills.md
```

- The keys are the folders `introduction`, `chapters` and `resources`, in that order. A
  specification has `modules` in place of `chapters`, with one subsection per module (see
  `chapters/structure_of_specifications.md`, *Table of contents*). This publication has `chapters`
  and then `modules`.
- Each entry is a path relative to its folder.
- Pages are rendered in the order they are listed.
- Every listed file must exist.
- A file that is not listed is not rendered. The compiler reports it as a warning.

### Subsections

The pages under `chapters` can be grouped into subsections. A subsection is an entry with a single
key, its title, whose value is the list of its pages:

```yaml
  chapters:
    - Publication types:
        - first_type.md
        - second_type.md
    - Publication process:
        - first_step.md
    - closing_chapter.md
```

- These subsections are allowed under `chapters` only. `introduction` and `resources` list pages
  only, and the subsections of `modules` are its modules.
- Subsections are one level deep. A subsection lists pages, not further subsections.
- A subsection has a title and at least one page. Titles are unique within `chapters`.
- Subsections and pages can be mixed, and are rendered in the order they are listed.
- A subsection groups pages in the table of contents only. It does not change where the files are
  kept: each page is still a path relative to `chapters/`.

## Rulesets

The rules a publication follows are requirements of this publication, in `modules/`. The compiler
reads them from there, so a rule is written once and is the same for the people who write
publications and for the tool that checks them.

**Which rules apply.** Every publication follows the core. It also follows the extension of its
type, which the compiler finds from the `urn` in `metadata.yml`, and every extension that one
requires:

| Extension | Applies to | Requires |
|---|---|---|
| `process` | `govstack:process` | |
| `ra` | `govstack:ra:*` | |
| `specification-framework` | `govstack:spec` | `specification` |
| `cross-functional-requirements` | `govstack:spec:cfr` | `specification` |
| `building-block` | `govstack:spec:bb:*` | `specification` |
| `guides` | `govstack:guide:*` | |
| `terminologies` | `govstack:terminology`, `govstack:terminology:*` | |

The extension of a publication follows from its type. Unlike a software solution, a publication
does not choose which extensions it claims. The extension of each namespace is recorded in *GovStack Namespaces*.

**How a rule is checked.** The `test` field of a requirement names the checks of the compiler that
verify it, such as `toc_parser#req-3`. What each check does is described in the
`publications-compiler` repository. The compiler reports a requirement that it cannot check yet, or
that a person has to judge, as not checked. It never reports it as met.

**How strict a rule is.** The severity of a failed check follows from the requirement:

| `status` | `level: REQUIRED` | `level: RECOMMENDED` |
|---|---|---|
| `PUBLISHED` | Error | Warning |
| `DRAFT`, `CANDIDATE`, `ACCEPTED` | Warning | Warning |
| `WITHDRAWN`, `DEPRECATED` | Not checked | Not checked |

A requirement binds only when it is published, for a publication as for a software solution
(`chapters/requirements.md`, *Requirement status*). Until the first release of this publication, every failure is
therefore a warning. The compiler says which warnings will become errors. A requirement in
an extension binds only once the extension is published too.

**Which version of the rules.** Each release of the compiler carries a copy of one version of this
publication. A change to a rule takes effect in a publication when the compiler that carries it is
released, not when the change is merged here.

**This publication follows its own rules.** The compiler checks `govstack:spec` with the core and
with the extension `specification-framework`, like any other publication. It uses the copy it
carries, not the text being changed, so a pull request cannot loosen the rules it is checked by.

### Requirement identifier checks

A requirement keeps its identifier for the life of a specification. It is never removed,
renumbered or reused (`chapters/requirements.md`, *Unique identifier*). The compiler enforces
this for every specification.

**The baseline.** The compiler compares a specification with its **last released version, as
published**. On every release it publishes an index of the version's requirements alongside the
book, at `<version url>/requirements.json`:

```json
{
  "urn": "govstack:spec:bb:wallet",
  "version": "1.2.0",
  "requirements": [
    { "id": "1", "status": "PUBLISHED", "level": "REQUIRED", "mutability": "IMMUTABLE",
      "statement": "..." },
    { "id": "2", "status": "DEPRECATED", "level": "RECOMMENDED", "mutability": "EXTENSIBLE",
      "statement": "..." }
  ]
}
```

To find the baseline, the compiler looks up the version marked `latest` in the GovStack Index
and fetches that version's requirement index from its URL. Release records in the GovStack Index are never changed, and a
published version does not change. The baseline therefore cannot be altered by editing the
repository or its history.

**The checks.** Compared with the baseline:

| # | Check | On failure |
|---|---|---|
| 1 | Every identifier is unique within the specification. | Error |
| 2 | Every identifier in the baseline is still present, whatever its status. A requirement that no longer applies is marked `DEPRECATED`, not removed. | Error |
| 3 | Every identifier not in the baseline is higher than the highest identifier in the baseline. | Error |
| 4 | A requirement that is `IMMUTABLE` in the baseline has the same statement. | Warning for the reviewers, who judge whether the intent changed |

**Pull requests.** On a pull request the compiler also runs checks 1 and 3 against the default
branch. Two pull requests that each take the next free number cannot both merge: the second one
fails and takes the next number.

**First release.** A specification with no released version has no baseline. The compiler runs
check 1 only, and the first release sets the baseline.

**Drafts and release candidates.** A draft or a release candidate does not set a baseline.
Requirements are not final until they are in a released version, so a Working Group can still
renumber or remove a requirement it introduced in a release candidate.

## When the compiler runs

| Event | The compiler |
|---|---|
| A pull request is opened or updated | Checks the publication and reports the result on the pull request. It renders nothing and writes nothing. |
| A version is released | Checks the publication, renders the book and writes to the GovStack Index. |

**Drafts and release candidates are checked, not published.** A version whose number carries a
pre-release suffix, such as `1.0-draft` or `2.0.0-rc`, is checked like any other. It is not
rendered and not written to the GovStack Index.

**One compiler for every publication.** The compiler runs as a GitHub Action. Its code is kept in
one place, the `publications-compiler` repository, so that a change to a rule applies to every
publication at once. Which failures are errors and which are warnings follows from the requirements
of this publication (see *Rulesets*).

Each publication repository has a short workflow, `.github/workflows/compile.yml`, that calls the
central one:

```yaml
name: Compile
on:
  pull_request:
  release:
    types: [published]
jobs:
  compile:
    uses: GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml@v1
```

The repository's own pull requests and releases start the compiler, and the compiler's code comes
from `publications-compiler`. The reference `@v1` names the compiler's version. Moving the `v1` tag
in `publications-compiler` updates the compiler for every publication at once.

## Releasing a version

The Working Group decides that a version is ready, and the Editorial Committee releases it. The
Editorial Committee approves at two points:

1. **The Working Group opens a release pull request.** It adds the version to `metadata.yml` with
   `latest: true`, a `release_date` and a `short_description`, removes `latest` from the previous
   version, and adds the release notes. The compiler checks the pull request like any other.
2. **The Editorial Committee approves the pull request.** The repository's `.github/CODEOWNERS`
   file makes the Editorial Committee the owner of `metadata.yml`, and a branch rule requires the
   owner's approval. No version reaches the default branch without it.

   ```text
   /metadata.yml @GovStackWorkingGroup/editorial-committee
   ```

3. **The Editorial Committee publishes the release.** After the merge, a member of the Technical
   Committee publishes a GitHub Release whose tag is the version number preceded by `v`, for
   example `v1.2.0`. A tag rule allows only the Editorial Committee to create tags that start with
   `v`.
4. **The release starts the compiler.** Before it checks the publication, the compiler confirms
   that:
   - the tag matches a version in `metadata.yml`;
   - that version carries `latest: true`;
   - the version number has no pre-release suffix.

   It then checks the publication, renders the book, and opens a pull request to
   `govstack-index` with the release record. If any step fails, nothing is published and the
   Editorial Committee is told why.
5. **The Editorial Committee merges the release record.** The version is registered once the
   record is merged (see *GovStack Index*, *Records*).

In the publication track, step 1 follows the Working Group's verdict on the release candidate, and
step 3 is the move to *Published* (see the GovStack Process, *Publication Tracks*).

### Repository settings

The Editorial Committee sets up every publication repository with:

- a `.github/CODEOWNERS` file that names the Editorial Committee as owner of `metadata.yml`;
- a branch rule on the default branch that requires a code owner's approval;
- a tag rule that allows only the Editorial Committee to create tags matching `v*`;
- the compile workflow, `.github/workflows/compile.yml`.

`bb-template` includes the `CODEOWNERS` file and the compile workflow, so a repository created from
it starts with both. Every file the compiler requires is present in `bb-template`.

## Outputs

When every check passes, the compiler:

1. **Renders the book.** It produces a static website of the version, served at its
   version URL. The version marked `latest` is also served at the publication URL. Both are derived
   from `urn` (see *GovStack Namespaces*, *Publication URLs*). For a specification, the book
   includes the requirement index.
2. **Opens the records pull request.** It opens one pull request to `govstack-index` that:
   - adds the release record, which says that version *Y* of publication *X* is published at URL
     *Z*. Nothing else about the publication is written to the GovStack Index: its content and metadata
     stay in its repository;
   - updates the person records: for every person in `authors.yml`, that the person is credited in
     this version, and in which roles.

   The Editorial Committee merges the pull request.

When a check fails, the compiler renders nothing and writes nothing to the GovStack Index. It reports
every failed check.

## To be decided

- [ ] **Migrating existing specifications.** How specifications released before the compiler
  existed, with no requirement index, get a baseline.
