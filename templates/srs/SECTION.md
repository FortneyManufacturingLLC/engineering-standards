---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "<NN> - <Section Title>"
version: 0.1.0
status: draft
owner: "<section owner / role>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "<one-line scope of this section>"
---
<!-- Full SRS section template. Copy to docs/development/SRS/sections/<NN>-<slug>.md. -->

# <NN> — <Section Title>

*(Section status: Collecting proposals)*  
Use one of: Collecting proposals → Under review → Ready for ADR → Decided.

**Section ID:** <NN>  
**Editors:** <owner / reviewers>  
**Related sections:** <links/IDs>  
**Upstream dependencies:** <links/IDs>  
**Downstream impacts:** <links/IDs>

## <NN>.1 Purpose and scope

State what this section governs, what capability/risk it covers, and what outcomes it
enables. List explicit exclusions.

## <NN>.2 Context and dependencies

- Dependencies/interfaces with other sections/systems.
- Baseline/legacy behaviour and source links (informative).
- Assumptions and preconditions.

### Definitions

| Term | Definition |
|---|---|
| <Term> | <Meaning in this section> |

## <NN>.3 Requirements

Normative statements only in the tables. Each row has one requirement, a source/rationale
and a verification method. The Priority column is authoritative; do not repeat the modal
verb in the Requirement text.

| ID | Priority | Category | Requirement | Source / Rationale | Verification |
|---|---|---|---|---|---|
| `R-<NN>-000` | MUST | <Category> | <single observable behaviour/constraint> | <source and why> | `<I/A/T/D/E>`: <concrete check/threshold> |
| `R-<NN>-001` | SHOULD | <Category> | <single observable behaviour/constraint> | <source and why> | `<I/A/T/D/E>`: <concrete check/threshold> |

### <NN>.3.1 Requirement rationale and sources

| Requirement ID | Source (issue/discussion/standard/evidence) | Rationale |
|---|---|---|
| `R-<NN>-000` | <link/ref> | <one line> |

## <NN>.4 Acceptance criteria and verification

- How compliance with the requirements is demonstrated (test/analysis/inspection plan).
- Evidence locations/links; current verified/failed/waived status belongs in the
  [Traceability Matrix](../TRACEABILITY_MATRIX.md).

| Requirement ID | Verification type | Artifact / location | Pass/fail threshold or criteria |
|---|---|---|---|
| `R-<NN>-000` | <I/A/T/D/E> | <path/artifact> | <measurable pass condition> |

## <NN>.5 Constraints, assumptions and risks

### Constraints

- <Constraint and source>

### Risks and open issues

| ID | Description | Impact | Mitigation / next action | Owner |
|---|---|---|---|---|
| `RISK-<NN>-001` | <risk> | High/Medium/Low | <mitigation> | <owner> |
| `ISSUE-<NN>-001` | <open question/dependency> | <impact> | <next action / link to ADR> | <owner> |

## <NN>.6 Options and decision links

| Option ID | Status | Summary | Document |
|---|---|---|---|
| `<NN>-O1` | Proposed | <approach summary> | [<title>](../options/<NN>-O1-<slug>.md) |

### Decision summary

- **Selected option / ADR:** <link or TBD>
- **Rationale:** <short summary or link to ADR>

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial draft. | <Author> | |
