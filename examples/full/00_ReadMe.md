<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- Example full SRS workspace overview mirrored from the AgOpenGPS-Nexus 00_ReadMe structure. -->

# Example Platform SRS

*(Status: Drafting)*

**Authors:** Example Author
**Last Updated:** 2026-12-24

---

This example demonstrates the full SRS workspace shape from the
[SRS standard](../../standards/srs/README.md). It is not a real product specification.

## What lives here

- **Software Requirements Specification (SRS)** — the living catalogue of what the Example
  Platform must do, linked to decisions and evidence.
- **Architecture Decision Records (ADRs)** — decisions that explain why a direction was
  chosen, kept alongside the relevant section.
- **Options, decision matrices, and references** — supporting material that keeps trade-offs
  grounded and traceable from requirement → option → decision.

### Quick start for new readers

1. Skim the [Project charter & vision guardrails](01_Project_Charter.md).
2. Jump to the [System slices](02_System_Slices.md) index.
3. Open [Section 10 — Example Safety](sections/1X_Platform_Foundations/10_Example_Safety.md).
4. Follow links to [Option 10-O1](sections/1X_Platform_Foundations/10-O1%20-%20Example%20Option.md),
   [ADR 10-ADR-001](sections/1X_Platform_Foundations/10-ADR-001%20-%20Example%20Decision.md)
   and the [references](references/README.md).

## Revision log

| Date | Summary | Key slices |
|------|---------|------------|
| 2026-12-24 | Initial example workspace. | [1X] |

## How this SRS is organized

- **Project charter & vision guardrails** capture the product direction and non-goals.
- **System slices** map domains to sections under `sections/`.
- **Sections** collect requirements and enumerate options; they stay decision-neutral until
  an ADR is accepted.
- **Options** expand alternatives, trade-offs and validation plans.
- **References** hold canonical facts/schemas/baselines cited by requirements.
- **ADRs** record finalized decisions and link back to sections and options.

## Document index

### Core overview

- [Project charter & vision guardrails](01_Project_Charter.md)
- [System slices](02_System_Slices.md)

### Section catalog

#### 1X - Platform Foundations

- [10 - Example Safety](sections/1X_Platform_Foundations/10_Example_Safety.md)

### Reference library

- [References overview](references/README.md)

### Option catalog

| Option | Section | Summary |
|---|---|---|
| [10-O1 — Example Option](sections/1X_Platform_Foundations/10-O1%20-%20Example%20Option.md) | 10 — Example Safety | Hardware inhibit with firmware timeout |

### ADR index

- [10-ADR-001 — Example Decision](sections/1X_Platform_Foundations/10-ADR-001%20-%20Example%20Decision.md)

## Workflow expectations

1. Propose requirement/option/ADR changes via PR.
2. Keep sections decision-neutral until an ADR is accepted.
3. Update the section traceability table and change log in the same PR.
4. Run the SRS validator before requesting review.

## Status transitions

### Section status flow

- **Collecting proposals**: problem statement and at least one requirement documented.
- **Under review**: requirements complete enough to evaluate options; traceability rows and dependencies addressed.
- **Ready for ADR**: preferred option family and draft acceptance criteria exist.
- **Decided**: ADR merged; later changes require an ADR update or follow-on requirements.

### Option status flow

- **Draft** → **Under comparison** → **Candidate decision** → **Retired** (or the template's
  status labels: Proposed / Favored / In Review / Approved / Deprecated).

## Conventions

- IDs: `R-` requirements, `O-` options, `Q-` open questions, `ADR-` decisions.
- SRS docs use inline metadata headers from the upstream templates, not YAML front matter.
- Requirement tables use: `ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification`.

## Traceability matrix

| Requirement | Options / Workstreams | References & tooling | ADR placeholder |
|-------------|-----------------------|----------------------|-----------------|
| R-EX-010 | 10-O1 | [Section 10](sections/1X_Platform_Foundations/10_Example_Safety.md) | [10-ADR-001](sections/1X_Platform_Foundations/10-ADR-001%20-%20Example%20Decision.md) |
| R-EX-011 | 10-O1 | [Section 10](sections/1X_Platform_Foundations/10_Example_Safety.md) | [10-ADR-001](sections/1X_Platform_Foundations/10-ADR-001%20-%20Example%20Decision.md) |
| R-EX-012 | 10-O1 | [Section 10](sections/1X_Platform_Foundations/10_Example_Safety.md) | [10-ADR-001](sections/1X_Platform_Foundations/10-ADR-001%20-%20Example%20Decision.md) |

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Initial example overview. | Example Author | |
