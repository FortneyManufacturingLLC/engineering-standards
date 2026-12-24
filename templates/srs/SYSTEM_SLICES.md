---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "<Project> System Slices"
version: 0.1.0
status: draft
owner: "<role, team or person>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Maps project domains to SRS sections and upstream/downstream dependencies."
---
<!-- System slices index template. Copy to docs/development/SRS/SYSTEM_SLICES.md. -->

# System Slices

A slice is a domain of responsibility with a single owning SRS section. Use this index to
find the right section and to expose dependencies between domains.

## Slice index

| Section | Domain / responsibility | Primary owner | Upstream dependencies | Downstream impacts |
|---|---|---|---|---|
| [<NN> — <Title>](sections/<NN>-<slug>.md) | <what this section governs> | <owner> | <sections/systems> | <sections/systems> |

## Coverage check

- [ ] Every requirement has exactly one owning section and appears in
  [Traceability Matrix](TRACEABILITY_MATRIX.md).
- [ ] Cross-domain dependencies are linked in both directions where practical.
- [ ] Safety, security, operability and verification responsibilities are assigned.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial slice index. | <Author> | |
