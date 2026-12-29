# Changelog

All notable changes to this project are documented in this file.

Changes are organized into the following categories:

- **Added:** New features or functionality introduced to the project.
- **Changed:** Modifications to existing functionality that do not add new features.
- **Fixed:** Bug fixes that resolve issues or correct unintended behavior.
- **Removed:** Features or components that have been removed from the project.

## [Unreleased]

## [0.1.0] - 2026-12-31

The first release: a small library with real CI, and the first repository Mender repaired as a GitHub App.

### Added

- **Invoices.** Lines, a subtotal, a discount, and tax, using `Decimal` and rounded to the cent. The discount comes off before tax is added.
- **Receipts and reminders.** Plain text, with amounts written the way they appear on an invoice.
- **CI.** Lint and tests on every push and pull request, except pushes to Mender's own branches, which are checked through their pull requests.
- **Mender.** `mender.yaml` opts the repository in, and limits a patch to 3 files and 60 lines inside `src/` and `tests/`.
- A regression test written by Mender, which imports the modules that use `format_currency`.

### Changed

- `format_price` is now `format_currency`.

### Fixed

- `invoicing.reminder` still imported `format_price` after the rename. Mender found and fixed this in [#2](https://github.com/dileepadev/mender-experiment/pull/2).

[Unreleased]: https://github.com/dileepadev/mender-experiment/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/dileepadev/mender-experiment/releases/tag/v0.1.0
