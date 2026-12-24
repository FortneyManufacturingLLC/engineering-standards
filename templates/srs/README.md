---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "<Project> SRS Overview"
version: 0.1.0
status: draft
owner: "<role, team or person>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "SRS workspace overview, indexes and workflow orientation."
---
<!-- Full SRS workspace overview template. Copy to docs/development/SRS/README.md. -->

# <Project> SRS

This workspace is the requirements and decision record for <Project>. It captures
requirements (`R-`), options (`O-`), open questions (`Q-`), risks, and accepted decisions
(ADRs), linked by a traceability matrix.

## Quick read

1. Read the project charter: <link>.
2. Find the domain in [System Slices](SYSTEM_SLICES.md).
3. Read the matching section under [`sections/`](sections/) for normative requirements.
4. Follow links to options, references and ADRs.
5. Check [Traceability Matrix](TRACEABILITY_MATRIX.md) for verification status/evidence.

## Document index

### Core overview

- [Project Charter](<link>)
- [System Slices](SYSTEM_SLICES.md)
- [Traceability Matrix](TRACEABILITY_MATRIX.md)

### Sections

| Section | Domain | Status | Owner | Document |
|---|---|---|---|---|
| <NN> | <domain> | Collecting proposals | <owner> | [<title>](sections/<NN>-<slug>.md) |

### Active ADRs

| ADR | Decision | Status | Related section |
|---|---|---|---|
| <NN>-ADR-001 | <title> | Accepted | [<section>](sections/<NN>-<slug>.md) |

### References

- [Reference library](references/README.md)

## How this SRS is organised

- **Charter** captures scope, vision and non-goals.
- **System slices** map domains to sections.
- **Sections** hold normative requirements and evaluate options; they are
  decision-neutral until an ADR is accepted.
- **Options** capture alternatives, analysis and decision matrices.
- **ADRs** record accepted decisions, rationale and consequences.
- **References** hold canonical facts/schemas/baselines cited by requirements.
- **Traceability Matrix** maps every requirement to verification, evidence and ADRs.

## Workflow expectations

1. Propose requirement/option changes via PR; keep one logical change per PR.
2. Move sections through: Collecting proposals → Under review → Ready for ADR → Decided.
3. Record accepted decisions in an ADR (supersede old ADRs; do not rewrite history).
4. Update [Traceability Matrix](TRACEABILITY_MATRIX.md) when requirements or evidence change.
5. Run the SRS validator before requesting review.

## Conventions

- IDs: `R-` requirement, `O-` option, `Q-` open question, `ADR-` decision.
- Requirement tables and IDs follow the org SRS standard.
- Normative = requirement tables; everything else is informative unless explicitly stated.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial workspace overview. | <Author> | |
