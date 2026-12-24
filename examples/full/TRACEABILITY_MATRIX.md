---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "Example Traceability Matrix"
version: 0.1.0
status: draft
owner: "Systems Engineering"
authors:
  - "Example Author"
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Example traceability matrix for the full SRS example."
---

# Traceability Matrix

## Plain-language summary

- Links every requirement to verification, evidence and decisions.
- `R-10-000` and `R-10-001` are planned; no verification evidence exists yet.
- `R-10-002` is planned for the communication-loss test.

## Matrix

| Requirement ID | Section | Verification | Evidence | Status | ADR |
|---|---|---|---|---|---|
| `R-10-000` | [10-example-safety](sections/10-example-safety.md) | `A/T`: timing analysis then fault-injection measurement at reset, boot and run; output inactive within 10 ms | TBD — tests/safety_inhibit (not yet run) | planned | `10-ADR-001` |
| `R-10-001` | [10-example-safety](sections/10-example-safety.md) | `T`: boot/reset injection with output monitor; no active output pulse | TBD — tests/boot_safe_state (not yet run) | planned | `10-ADR-001` |
| `R-10-002` | [10-example-safety](sections/10-example-safety.md) | `T`: communication-loss injection; safe state within 250 ms | TBD — tests/link_loss (fixture pending ISSUE-10-001) | planned | `10-ADR-001` |

## Coverage summary

- Total requirements: 3
- Planned: 3 · Verified: 0 · Failed: 0 · Waived: 0
- Gaps: fault-injection fixture (see section 10 open issue).

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial example traceability matrix. | Example Author | |
