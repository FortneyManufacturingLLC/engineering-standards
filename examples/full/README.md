---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "Example Platform SRS Overview"
version: 0.1.0
status: draft
owner: "Systems Engineering"
authors:
  - "Example Author"
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Minimal full SRS workspace example used for template and validator demonstration."
---
<!-- Example full SRS workspace overview that passes validate_srs.py --profile full -->

# Example Platform SRS

This example demonstrates the full SRS workspace shape. It is not a real product
specification. Start with the [SRS standard](../../standards/srs/README.md).

## Quick read

1. [System Slices](SYSTEM_SLICES.md)
2. [Section 10 — Example Safety](sections/10-example-safety.md)
3. [Option 10-O1 — Example Option](options/10-O1-example-option.md)
4. [ADR 10-ADR-001 — Example Decision](adr/10-ADR-001-example-decision.md)
5. [Traceability Matrix](TRACEABILITY_MATRIX.md)
6. [References](references/README.md)

## Document index

| Document | Purpose |
|---|---|
| [System Slices](SYSTEM_SLICES.md) | Map domains to sections |
| [10 — Example Safety](sections/10-example-safety.md) | Normative safety requirements |
| [10-O1 — Example Option](options/10-O1-example-option.md) | Option evaluation |
| [10-ADR-001 — Example Decision](adr/10-ADR-001-example-decision.md) | Accepted decision |
| [Traceability Matrix](TRACEABILITY_MATRIX.md) | Requirement verification status |
| [References](references/README.md) | Reference material index |

## Workflow expectations

1. Propose requirement/option/ADR changes via PR.
2. Keep sections decision-neutral until an ADR is accepted.
3. Update the traceability matrix and change logs in the same PR.
4. Run `python scripts/validate_srs.py --profile full examples/full`.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial full SRS example workspace. | Example Author | |
