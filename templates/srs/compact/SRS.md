<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- Compact SRS template (org extension). Uses the same conventions as the AgOpenGPS-Nexus SRS templates. -->

# [Project Name] System Requirements Specification (SRS)

*(Status: Proposed)*

**Version:** 0.1.0
**Authors:** [Author / Team]
**Reviewers:** [Reviewers]
**Created:** YYYY-MM-DD
**Last Updated:** YYYY-MM-DD

> **Compact profile:** This single-file format is an org extension for boards, firmware
> components, libraries or single subsystems. It uses the same inline metadata, requirement
> table, IDs, verification and change-log conventions as the full SRS workspace. Graduate
> to the full workspace without renumbering requirement IDs.

## At a glance

| Item | Summary |
|---|---|
| Status | [Proposed / Draft / Accepted] — [not validated / etc.] |
| Baseline | [Existing revision or prior art] |
| Requirements | [N] requirements across [M] canonical tables (`R-<AREA>-<NNN>`) |
| Verification | [Method codes / evidence status; link to evidence register] |
| Companion reports | [health](srs-health.md) · [evidence](srs-evidence.md) · [index](srs-index.md) |

## On this page

- [Purpose & Scope](#1-purpose--scope)
- [Context & Constraints](#2-context--constraints)
- [Requirements](#3-requirements)
- [Acceptance Criteria & Verification](#4-acceptance-criteria--verification)
- [Constraints, Risks & Open Issues](#5-constraints-risks--open-issues)
- [Options & Decisions](#6-options--decisions)
- [Traceability & Conformance](#7-traceability--conformance)
- [Change Log](#change-log)

---

## 1. Purpose & Scope

- **Purpose:** [What this document governs and what decisions it supports.]
- **In Scope:** [Capabilities/interfaces covered.]
- **Out of Scope:** [Deliberate exclusions and non-goals.]

## 2. Context & Constraints

- [Existing baseline, revision, prior art and links.]
- [Platform, standard, interface, environment, budget or schedule constraints.]
- [Assumptions and dependencies.]
- [Definitions for non-obvious terms.]

## 3. Requirements

> **Rule:** Requirements follow the RFC-2119 grammar: **MUST / MUST NOT** = mandatory with a
> test; **SHOULD / SHOULD NOT** = strong recommendation; **MAY** = optional. The Priority
> column is authoritative; avoid repeating the modal verb in the Summary. Each requirement
> is one observable behaviour/constraint with a single actor, condition and metric where
> applicable.

| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |
|----|----------|----------|---------|----------------|-----------------------------|
| R-[DOMAIN]-000 | MUST | Capability | [Single observable behaviour or constraint.] | [C1, issue/discussion/standard] | [Measurable verification method or artifact.] |
| R-[DOMAIN]-001 | SHOULD | Performance | [Quantified goal with conditions.] | [C2, source] | [Benchmark/test and pass threshold.] |

> **Example — weak vs better:** "Output is fast." → "Output reaches steady state within
> 10 ms of enable at 25 °C." See the [Markdown style guide](../../docs/MARKDOWN_STYLE.md).

### Resource requirements

| Resource | Quantity |
|---|---|
| Logical [resource] | [N] |
| External connector pins required | [N] |
| Physical MCU pins | Determined by ADR |

> **Capability decomposition:** this functional SRS states required capabilities, behavior,
> performance and logical resources. Electrical constraints belong in the hardware SRS,
> implementation choices in ADRs, physical pin assignments in the pin allocation, and test
> procedures/acceptance criteria in the verification specification. Constrain the design
> only as much as necessary to achieve the intended functionality.

### 3.1 Requirement Sources & Rationale

| Req ID | Source (issue/discussion/standard) | Rationale (one line) |
|--------|------------------------------------|----------------------|
| R-[DOMAIN]-000 | [Source link/reference] | [Why this requirement exists.] |

## 4. Acceptance Criteria & Verification

- [How compliance will be validated and where evidence lives.]
- [Waivers: identity, rationale, approver.]

| Req ID | Verification Type | Artifact / Location | Pass/Fail Threshold |
|--------|-------------------|---------------------|---------------------|
| R-[DOMAIN]-000 | [Test/Analysis/Inspection/Demonstration] | [Path/record] | [Explicit pass condition.] |

### 4.1 Verification evidence & waivers

> **Rule:** A requirement is `verified` only when concrete evidence is linked. `planned`/`TBD`
> rows are open work; `waived` rows need a reason and approver. Prefer generating this table
> with `scripts/srs_report.py`; see [`EVIDENCE_REGISTER.md`](EVIDENCE_REGISTER.md).

| Requirement ID | Priority | Verification | Evidence | Status | Waiver |
|---|---|---|---|---|---|
| `R-[DOMAIN]-000` | MUST | [Method and pass criterion] | TBD | planned | — |

## 5. Constraints, Risks & Open Issues

- **Constraints:** [Explicit boundaries.]
- **Design considerations:** [C1, C2, ... factors shaping options.]

| ID | Risk / Open Issue | Impact | Mitigation / Next Action | Owner |
|----|-------------------|--------|--------------------------|-------|
| RISK-[DOMAIN]-1 | [Hazard, gap or dependency.] | High/Medium/Low | [Mitigation/status.] | [Owner] |

## 6. Options & Decisions

[Summarize options/alternatives and the selected approach, or link to ADR files.]

| Option ID | Status | Summary | Decision / ADR |
|-----------|--------|---------|----------------|
| [DOMAIN]-O1 | Proposed | [Approach summary.] | [ADR/Draft/TBD] |

> **Decision card (optional):** for new ADRs, prepend the compact card from
> [`ADR_DECISION_CARD.md`](ADR_DECISION_CARD.md) above the upstream ADR template body.

## 7. Traceability & Conformance

- **Traceability:** Every requirement above maps to verification and evidence; for larger
> efforts use the full workspace with each section's `[X.16] Traceability` table.
- **Conformance:** An implementation conforms when all MUST requirements are verified, all
> SHOULD requirements are met or explicitly waived with justification, and no MUST NOT
> requirement is violated.

## 8. Interfaces & Cross-Repo Links (optional)

> **Purpose:** Index external systems/repos/contracts this SRS depends on or provides; see
> [`INTERFACES.md`](INTERFACES.md).

| Interface / counterpart | Direction | Contract / requirement IDs | Counterpart repo/doc | Status / notes |
|---|---|---|---|---|
| [System / repo / bus] | provides / consumes / bidirectional | `R-[DOMAIN]-000` | [link] | [planned/verified/TBD] |

## 9. Hazard Trace (optional)

> **Purpose:** Link hazards/failure modes to requirements, mitigations and verification; see
> [`HAZARD_TRACE.md`](HAZARD_TRACE.md).

| Hazard ID | Hazard / failure mode | Requirement(s) | Mitigation | Verification / evidence | Status |
|---|---|---|---|---|---|
| `HAZ-001` | [What can go wrong] | `R-[DOMAIN]-000` | [Mitigation] | [Test/analysis or TBD] | planned |

## 10. Open requirements

| ID | Open requirement / question | Owner / next step |
|---|---|---|
| OPEN-[DOMAIN]-1 | [Unresolved functional or performance requirement] | [Owner / ADR / test] |

## Change Log

| Date | Summary | Author | PR / Issue |
|------|---------|--------|------------|
| YYYY-MM-DD | Initial compact SRS draft. | [Author] | |

---

**Read next:** [SRS standard](../../standards/srs/README.md) · [Review checklist](../../standards/srs/review-checklist.md) · [Markdown style guide](../../docs/MARKDOWN_STYLE.md)
