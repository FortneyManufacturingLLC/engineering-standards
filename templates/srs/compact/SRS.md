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

Requirements follow the RFC-2119 grammar: **MUST / MUST NOT** = mandatory with a test;
**SHOULD / SHOULD NOT** = strong recommendation; **MAY** = optional. The Priority column is
authoritative; avoid repeating the modal verb in the Summary. Each requirement is one
observable behaviour/constraint with a single actor, condition and metric where applicable.

| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |
|----|----------|----------|---------|----------------|-----------------------------|
| R-[DOMAIN]-000 | MUST | Capability | [Single observable behaviour or constraint.] | [C1, issue/discussion/standard] | [Measurable verification method or artifact.] |
| R-[DOMAIN]-001 | SHOULD | Performance | [Quantified goal with conditions.] | [C2, source] | [Benchmark/test and pass threshold.] |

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

## 7. Traceability & Conformance

- **Traceability:** Every requirement above maps to verification and evidence; for larger
  efforts use the full workspace with each section's `[X.16] Traceability` table.
- **Conformance:** An implementation conforms when all MUST requirements are verified, all
  SHOULD requirements are met or explicitly waived with justification, and no MUST NOT
  requirement is violated.

## Change Log

| Date | Summary | Author | PR / Issue |
|------|---------|--------|------------|
| YYYY-MM-DD | Initial compact SRS draft. | [Author] | |
