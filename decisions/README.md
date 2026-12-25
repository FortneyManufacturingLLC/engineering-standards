# Engineering Standards Decisions

This directory records decisions about the standards repository itself, using the same
discipline we ask of project repositories: context, explicit decision, consequences,
alternatives and change log. Statuses follow the ADR template (`Proposed`, `Accepted`,
`Superseded`, `Deprecated`, `Rejected`).

| ADR | Title | Status |
|---|---|---|
| [ADR-001](ADR-001-agopengps-nexus-baseline.md) | Adopt AgOpenGPS-Nexus as the canonical SRS baseline | Accepted |
| [ADR-002](ADR-002-srs-syntax-and-template-policy.md) | SRS syntax and template policy | Accepted |
| [ADR-003](ADR-003-validator-strictness-and-legacy-drift.md) | Validator strictness and legacy drift | Accepted |
| [ADR-004](ADR-004-org-extensions.md) | Org extensions to the upstream SRS standard | Accepted |
| [ADR-005](ADR-005-versioning-template-sync-and-alignment.md) | Versioning, template sync and alignment governance | Accepted |
| [ADR-006](ADR-006-cad-in-code-build123d-and-shared-tooling.md) | CAD in code: build123d default and shared CAD tooling | Accepted |

Rules for changing these decisions: follow `CONTRIBUTING.md` and update
[`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) in the
same PR. Supersede an ADR with a new one rather than rewriting an accepted decision.
