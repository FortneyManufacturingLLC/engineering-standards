---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "Traceability Matrix"
version: 0.1.0
status: draft
owner: "<Systems Engineering / Documentation Steward>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Repository-wide requirement-to-verification and decision linkage."
---
<!-- Traceability matrix template. Copy to docs/development/SRS/TRACEABILITY_MATRIX.md. -->

# Traceability Matrix

## Plain-language summary

- **Purpose:** links every requirement to its verification method, evidence and decisions.
- **Rule:** every active requirement appears exactly once; no unknown requirement IDs.
- **Status values:** `planned`, `verified`, `failed`, `waived`.
  - `verified` requires concrete, non-TBD Evidence.
  - `failed`/`waived` require a reason/next action; waivers name an approver/owner.

## Matrix

| Requirement ID | Section | Verification | Evidence | Status | ADR |
|---|---|---|---|---|---|
| `R-<NN>-000` | [<NN>-<slug>](sections/<NN>-<slug>.md) | `A/T`: <method and pass condition> | <artifact path/report/issue or TBD> | planned | `<NN>-ADR-###` or TBD |
| `R-<NN>-001` | [<NN>-<slug>](sections/<NN>-<slug>.md) | `T`: <method and pass condition> | <artifact path/report/issue> | verified | - |

## Coverage summary

- Total requirements: <n>
- Planned: <n> · Verified: <n> · Failed: <n> · Waived: <n>
- Gaps / notes: <links to open issues or waivers>

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial matrix. | <Author> | |
