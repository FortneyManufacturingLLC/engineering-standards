# ADR-003 - Validator strictness and legacy drift

*(Status: Accepted)*

**Authors:** Jon Fortney
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Related:** [validator](../scripts/validate_srs.py), [alignment](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md)

## 1) Context

AgOpenGPS-Nexus is a large, evolving SRS with mechanical drift from its own template:
broken relative links, legacy requirement ID forms, non-canonical table headers, missing
change logs/traceability and a few `COULD` priorities. A validator should help clean this
up without pretending the drifted state is the standard, and without silently rewriting
requirements.

## 2) Decision

- `scripts/validate_srs.py` is intentionally **strict about the upstream template** and is
  an **opt-in CI check** for project repositories (reusable workflow).
- It reports mechanical template drift as errors/warnings; it does **not** auto-fix,
  auto-rename IDs, or edit documents.
- `--profile full` validates the AgOpenGPS-Nexus-style workspace: required `00_ReadMe.md`,
  `01_Project_Charter.md`, `02_System_Slices.md` and `sections/`; inline status/change-log
  checks for section/option/ADR docs; canonical requirement and traceability tables;
  relative links; table shapes. `*_Template.md` and sample/schema asset directories are
  skipped; script/sample/fixtures are not part of the SRS.
- `--profile compact` validates the org compact extension with the same requirement table,
  ID, link and change-log rules (no separate traceability file required).
- Legacy repos are expected to first run the validator as an **audit**, group findings, and
  fix mechanical issues in reviewable batches. IDs are mapped/preserved; changing meaning
  is a separate reviewed decision.
- Warnings (weak words, missing `PR / Issue` column) are advisory; errors are structural or
  template violations.

## 3) Consequences

- The validator can show an honest gap report for AgOpenGPS-Nexus (445 errors / 8 warnings
  at the reviewed commit) while still passing clean example workspaces.
- New repos get a hard CI gate; existing repos can adopt incrementally.
- If a rule is too noisy or wrong, change the standard through an ADR/PR here, not by
  weakening individual repositories.

## 4) Alternatives considered

- Lenient validator accepting all historical variants (rejected: would not protect the
  template from further drift).
- Auto-fix mode (rejected for now: table/ID/traceability edits need human review).
- Enforce the validator on AgOpenGPS-Nexus immediately (rejected: upstream currently has
  mechanical backlog; adopt via audit/cleanup PRs first).

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Accepted: validator is strict to the template, opt-in CI, no auto-rewrite; legacy repos use it as an audit then clean up incrementally. | Jon Fortney | |
