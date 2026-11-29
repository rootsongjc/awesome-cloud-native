# Contribution Guidelines

Thanks for helping keep this Kubernetes and cloud-native catalog sharp. Please follow the rules below so the list stays consistent and searchable.

## Inclusion criteria

Not every submission is accepted. A project has to clear all three groups below.

### Hard requirements

Failing any of these means the project cannot be listed:

- **An open source repository.** The link must be the project's public source repository. A product website or documentation site with no repository behind it is not a submission.
- **Open source license.** The repository must carry an OSI-approved license (Apache-2.0, MIT, BSD, MPL, GPL family, etc.). Source-available licenses such as PolyForm, BSL, or SSPL do **not** qualify, even for "community editions".
- **Canonical repository.** Link to the public upstream project itself, not a fork, mirror, or a URL that redirects elsewhere.
- **Not already listed.** One entry per project, in a single category.
- **Not archived.** Archived or deleted repositories are not added.

### Maturity thresholds

The list is a catalog of projects people can depend on, not a launch channel. A project that meets the hard requirements but not these is *too early*: the submission is closed, and is welcome back once the project meets them:

- **Adoption:** at least **50 GitHub stars**.
- **Age:** the repository is at least **90 days** old.
- **Release:** at least one tagged release (not required under *Tutorials & Learning*).
- **Activity:** a push within the last **12 months**.

Maintainers may waive a threshold for projects with clear standing, such as CNCF or other foundation-hosted projects.

### Relevance and quality

These are judgement calls made by a maintainer:

- **Cloud-native relevance.** The project must clearly benefit cloud-native or Kubernetes workloads. Quick test: would a platform/DevOps engineer reach for it when building or operating cloud-native systems?
- **Standalone and usable.** It has documentation that lets someone else install and use it. Vendor-affiliated tools are fine as long as the listed artifact is genuinely open source and useful without the vendor's paid product.
- **Best category.** It fits one existing top-level category.

### How submissions are reviewed

Every *Suggest a project* issue and every pull request that adds an entry is checked automatically by [@jimmysongio](https://github.com/jimmysongio), the maintainer's AI agent. It posts one comment with the result of each check and sets a label:

| Label | Meaning |
| --- | --- |
| `review/eligible` | Passes the automated checks; waiting for a maintainer's decision. |
| `review/needs-changes` | Fixable problems (link, name, description). Fix them and comment `/review`. |
| `review/rejected` | Clearly cannot be listed (see below). The issue or pull request is closed automatically. |
| `review/too-early` | Below the maturity thresholds, but left open for a maintainer. |
| `review/not-eligible` | Fails a hard requirement, but left open: a fork, an already listed project, or a case the agent may not close. |
| `review/needs-maintainer` | Could not be decided automatically, e.g. an unrecognised license. |
| `review/override` | Set by a maintainer: the agent keeps reviewing but will not close this. |

#### Submissions that are closed automatically

A submission is closed, with a comment listing each failed criterion and the measured value, when the project fails a check that editing the entry cannot fix:

- the link is a website (a home page or other top-level page) rather than a source repository, and the submission names no repository;
- the repository does not exist or is not public;
- the repository is archived;
- the license is a known source-available one (BUSL, SSPL, PolyForm, Elastic, CC BY-NC);
- the project is below a maturity threshold: fewer than 50 stars, repository younger than 90 days, or no push in the last 12 months.

Formatting problems, a wrong category, a fork or an already listed project are never closed automatically; you get a chance to fix them. A missing tagged release on its own is labelled `review/too-early` and left open, because it does not apply to every category. A pull request is closed only if it does nothing but add entries to `README.md` and every entry it adds is rejected. If only some are, you are asked to remove those. Nothing is closed when GitHub cannot be queried, and submissions from maintainers and bots are never closed.

**To appeal or resubmit:** once the project meets the criteria, comment `/review` on the closed issue or pull request. The checks run again and it is reopened automatically if they no longer fail. If you think the result is wrong, or the project deserves a waiver, reply there and a maintainer will look; a maintainer who reopens it overrules the agent.

The agent never merges anything. A maintainer makes the final call and may override any result. Comment `/review` on your issue or pull request to re-run the check.

Not sure? Open an issue using the *Suggest a project* template and ask. That's what it's for.

## General expectations

- Additions **must be open source** (ideally GitHub-hosted) and clearly benefit cloud-native workloads.
- Place each project in the **single best matching top-level category** from the table of contents. If unsure, explain the rationale in the PR description.
- Write descriptions in English, even if the upstream project documents itself in another language. Keep them on a single line, start with sentence case, and avoid marketing fluff.
- Use the project name in lowercase, without spaces or slashes, as the link text (e.g. `bank-vaults`, not `banzaicloud/bank-vaults`) and point directly to the canonical repository.

## Ordering & formatting

- Categories and items are maintained in **alphabetical order**. Run `go test ./...` (see below) before submitting; it will fail if ordering or duplicates are wrong.
- One entry per project. Remove retired or duplicate links when encountered.
- New entries go directly under the relevant `##` heading with a trailing period only if the sentence is complete.

## Local checks before PR

1. `gofmt -w repo.go repo_test.go` (only needed if you touched Go files).
2. `go test ./...` – verifies alphabetical ordering and ensures no duplicate links.

You only need to edit `README.md`. Do not commit `tmpl/index.html` or `tmpl/status.json` – they are generated files, rebuilt automatically by CI after merge.

Include the commands you ran in your pull request description.

## Reporting issues

Open an issue when you find outdated, broken, or abandoned projects, or when you’d like to propose a new category. Provide links or context so maintainers can validate quickly.

Thanks again for contributing!
