---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Provenance
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Where the engineering standards and contributor profile conventions came from.
---

# Provenance

This repository synthesises earlier Fortney Manufacturing work so it is not lost or
re-invented. All source material is first-party Fortney/AgOpenNexus work unless noted.

## SRS and governance lineage

- **`FortneyMFG/AgOpenGPS-Nexus`** (public, default branch `develop`) — the original
  AgOpenGPS Next / Nexus SRS repository:
  - `docs/development/SRS/` is the primary full SRS workspace: `00_ReadMe.md`,
    `01_Project_Charter.md`, `02_System_Slices.md`, `03_SRS_Section_Template.md`,
    `04_Option_Template.md`, `05_ADR_Template.md`, `NOTES.md`, `sections/` (including
    ADRs), `references/` and `appendices/` with schemas/samples. At review time the
    workspace contained 120 Markdown files and hundreds of `R-` requirement IDs.
  - Its `00_ReadMe.md` documents the original SRS → option → ADR graph and section/option
    catalog; the templates define the RFC-2119 requirement grammar, decision matrices and
    standards context (ISO/IEC/IEEE 29148, IEEE 1016).
  - `AGENTS.md` carries the project's contributor workflow: ticket mapping, ownership
    bands, quality gates, PR template, freeze windows and human-in-the-loop verification.
  - `docs/development/INDEX.md`, `docs/development/catalog.md` and
    `docs/development/SRS/00_ReadMe.md` show the documentation navigation/catalog habits.
  - The `codex/add-front-matter-template-to-docs` branch adds front matter to docs and a
    shell linter (`tools/scripts/lint-doc-front-matter.sh`) requiring `owner`, `status`,
    `last_reviewed` and `related_tickets`; that metadata convention informed the front
    matter rules here.
- **`FortneyManufacturingLLC/AgOpenNexus`** (private) — earlier/later Nexus mirror and
  stabilization branch history:
  - Commit `31f93be` (2025-11-08, “Transfer Files Direct from Nexus (no edits)”) imported
    the SRS workspace into this repository: `00_ReadMe.md`, `01_Project_Charter.md`,
    `02_System_Slices.md`, `03_SRS_Section_Template.md`, `04_Option_Template.md`,
    `05_ADR_Template.md`, foundation sections and ADRs.
  - Commit `b75196e` (2025-11-16) expanded section group 2X, added the Canonical Unit Set
    reference and ADRs.
  - Commits `570c8f4` / `4849973` (2026-01-30) added further SRS sections, references,
    traceability and data; later cleanup condensed several sections to stubs while the
    project pivoted toward implementation.
  - The `docs/team/` directory (Nov 2025) defined the per-contributor profile system:
    `README.md` role/roster guidance, `TEMPLATE.md` and a filled profile for Jon Fortney.
    The profile system was not present in `AgOpenGPS-Nexus` at review time and is imported
    here from this line of work.
  - `docs/governance/INTERIM_GOVERNANCE.md` documents the maintainer-led interim model.
- **`double07killor/AgOpenNext-JonsPlayground`** (public fork of AgOpenNext):
  - `docs/development/SRS/README.md`, `03_SRS_Section_Template.md`,
    `04_Option_Template.md`, `05_ADR_Template.md`, `TRACEABILITY_MATRIX.md`, system slices,
    sections, references and schemas.
  - `docs/governance/GOVERNANCE.md`, `DECISIONS.md`, `docs/DOC_TEMPLATE.md`,
    `docs/DEVELOPER_GUIDE.md` and `docs/team/` contributor profiles.
  - These expanded the metadata/change-log policy, RFC-2119 requirement grammar, decision
    levels and contributor role definitions.
- **`FortneyManufacturingLLC/CM5-AIO-V1`**:
  - The 2026-12-24 `docs/srs.md` (proposed AgOpenNexus Universal Field Controller SRS)
    informed the hardware/embedded addendum and compact profile: provisional vocabulary,
    pin/interface contract expectations, independent hardware safety, sourcing snapshots
    and scaling gates.
- **`FortneyManufacturingLLC/governance`**:
  - The public Open Source, Community Stewardship & Intellectual Property Policy supplies
    the licensing/contribution facts summarised in `contributors/README.md`.

## What this repo changes or adds

- One canonical entry point instead of scattered templates/branches.
- Two explicit profiles: compact single-file SRS and full SRS workspace.
- Requirement priority/verification vocabulary and traceability status model that can be
  machine-checked.
- A dependency-free validator (`scripts/validate_srs.py`) and reusable GitHub workflow.
- A hardware/embedded addendum separating proposed targets from validated limits.
- Consolidated contributor facts (roles, `L0`–`L4` review levels, licensing summary,
  evidence, AI/agent rules) plus the imported contributor profile format.
- ASCII kebab-case file naming recommendation to avoid the link/encoding issues found in
  older documents (for example spaces in filenames and replacement characters from legacy
  encoding conversions).

## Licensing and attribution

- Source documents and this adaptation are documentation; they are distributed under
  **CC-BY-SA-4.0** with attribution to Fortney Manufacturing LLC and the original
  contributors. See [`LICENSE`](../LICENSE).
- Validation scripts and workflows are distributed under **GPL-3.0-only**; see
  [`LICENSES/GPL-3.0-only.txt`](../LICENSES/GPL-3.0-only.txt).
- Third-party names, projects and licenses mentioned here remain with their respective
  owners. The AgOpenNexus/AgOpenNext work is credited to its contributors; this repo does
  not assert ownership of any third-party material.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Recorded source repos, commits, profiles and what the new standard adds. | Jon Fortney | |
