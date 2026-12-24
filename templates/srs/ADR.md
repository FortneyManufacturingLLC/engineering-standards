---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "<NN>-ADR-<nnn> - <Decision Title>"
version: 0.1.0
status: proposed
owner: "<decision owner>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "<one-line decision summary>"
---
<!-- ADR template. Copy to docs/development/SRS/adr/<NN>-ADR-<nnn>-<slug>.md. -->

# <NN>-ADR-<nnn> — <Decision Title>

*(ADR status: Proposed | Accepted | Superseded | Deprecated | Rejected)*

**ADR ID:** `<NN>-ADR-<nnn>`  
**Section:** `<NN> — <Section Title>`  
**Authors:** <names>  
**Reviewers:** <roles/names>  
**Created / Last updated:** YYYY-MM-DD  
**Supersedes:** <optional ADR ID>  
**Superseded by:** <optional ADR ID>  
**Related options:** `<NN>-O#`  
**Affected requirements:** `R-<NN>-###`, …

## 1. Context

Describe the background, problem, constraints and what motivated the decision. Link the SRS
requirements, options, benchmarks, issues or discussions that informed it.

## 2. Decision

State the final, explicit decision and its scope.

- **Scope:** which modules/systems/populations are affected.
- **Boundary:** what remains out of scope.
- **Implementation level:** policy / design / interface / code / process.

## 3. Consequences

### Positive

- <benefit>

### Negative / trade-offs

- <trade-off and mitigation>

### Follow-up actions

- <action, owner, issue/PR link>

## 4. Rationale

Explain why this option was chosen over the alternatives, referencing the decision matrix/
evidence. State key assumptions and what evidence supports them.

## 5. Alternatives considered

| Option | Summary | Reason not selected |
|---|---|---|
| `<NN>-O#` | <short description> | <key drawback/risk> |

## 6. Implementation and governance

- Owner/maintainer of the decision, review cadence and how it is revalidated.
- What must stay synchronized (requirements, schemas, interfaces, tests, docs).
- Migration/rollout/backout conditions if relevant.

## 7. Risks and mitigations

| ID | Risk | Likelihood | Impact | Mitigation / monitoring |
|---|---|---|---|---|
| `RISK-<NN>-ADR-<nnn>-1` | <risk> | Medium | Medium | <mitigation> |

## 8. Legacy notes

Summarise how prior implementations or the baseline handled this area and why it is being
kept, changed or replaced. Preserve required baseline functions unless explicitly removed
and justified.

## 9. References

- **SRS section:** [<NN> — <Section Title>](../sections/<NN>-<slug>.md)
- **Options:** <links>
- **Prior ADRs:** <links>
- **External references:** <standards/datasheets/benchmarks/issues>

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial proposed decision. | <Author> | |
