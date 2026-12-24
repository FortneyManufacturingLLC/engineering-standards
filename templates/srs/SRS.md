---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "<Project> System Requirements Specification"
version: 0.1.0
status: draft
owner: "<role, team or person>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Compact SRS: requirements, verification and decisions in one controlled document."
---
<!-- Compact SRS template. Copy to docs/SRS.md and replace placeholders. -->

# <Project> System Requirements Specification (SRS)

> **Status:** Proposed requirements — not a validated design/BOM/implementation.
> Use this compact profile for a board, firmware component, library or single subsystem.
> Graduate to the full workspace when multiple domains/owners/decisions need a graph.

## 1. Purpose and scope

- **Purpose:** What this document governs and what decisions/support it enables.
- **In scope:** …
- **Out of scope / non-goals:** …

## 2. Context, constraints and assumptions

- Context and baseline (existing implementation, hardware revision, prior art) with links.
- Constraints (platform, standards, interfaces, environment, budget, schedule).
- Assumptions and dependencies (link references/sources).
- Terms and abbreviations that are not obvious.

## 3. Requirements

Requirements use the canonical table format from the org SRS standard. Split by domain or
subsystem as needed. Remove `MUST`/`SHOULD`/`MAY` words from the Requirement text; the
Priority column is authoritative.

### 3.1 <Domain / subsystem>

| ID | Priority | Category | Requirement | Source / Rationale | Verification |
|---|---|---|---|---|---|
| `R-<NS>-001` | MUST | Functional | The <system> performs <single observable behaviour> when <condition>. | <source / issue / rationale> | `T`: <test/check and threshold> |
| `R-<NS>-002` | SHOULD | Performance | The <system> completes <operation> within <measurable threshold> under <conditions>. | <source / rationale> | `T`: <measurement method and pass threshold> |

### 3.2 <Next domain / subsystem>

| ID | Priority | Category | Requirement | Source / Rationale | Verification |
|---|---|---|---|---|---|

## 4. Options and decisions

### 4.1 Considered options

| Option | Summary | Trade-offs / why not selected | Links |
|---|---|---|---|

Record significant decisions as ADR links/files or a short decision log:

| Decision | Rationale | Affected requirements | Status |
|---|---|---|---|

## 5. Risks, assumptions and open questions

| ID | Description | Impact | Mitigation / next action | Owner / link |
|---|---|---|---|---|

## 6. Verification and evidence

- Summarise how requirements are verified and where evidence lives (tests, analyses,
  measurements, review records).
- Current verified/failed/waived status and gaps. Do not present unrun checks as passed.

## 7. Compatibility and migration notes

- Interfaces, data/format compatibility, migration/deprecation or upgrade path (if any).

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial draft. | <Author> | |
