---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Provenance
version: 0.2.0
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

> **Lineage in one line:** `FortneyMFG/AgOpenGPS-Nexus` (canonical SRS templates and
> workspace) → `AgOpenNexus` / `AgOpenNext` (contributor profiles, governance facts) +
> `CM5-AIO-V1` hardware needs → this standards repo.

## SRS and governance lineage

- **`FortneyMFG/AgOpenGPS-Nexus`** (public, default branch `develop`) — **the canonical
  upstream for the SRS standard**, reviewed at commit
  `4ff3d5429f5d68cb213b952ff1def5b2e0d42e76` on 2026-12-24:
  - `docs/development/SRS/` is the original full SRS workspace: `00_ReadMe.md`,
    `01_Project_Charter.md`, `02_System_Slices.md`, `03_SRS_Section_Template.md`,
    `04_Option_Template.md`, `05_ADR_Template.md`, `NOTES.md`, `sections/` (42 section docs
    plus 56 ADRs alongside them at the reviewed snapshot), `references/` and `appendices/`.
  - `03_SRS_Section_Template.md`, `04_Option_Template.md` and `05_ADR_Template.md` are
    copied verbatim into `templates/srs/` here.
  - `00_ReadMe.md` supplied the document graph, workflow expectations, status flows,
    conventions and traceability roll-up; `01_Project_Charter.md` and `02_System_Slices.md`
    supplied the structure for the corresponding templates.
  - `AGENTS.md` supplied the contributor workflow (ticket mapping, task flow, ownership
    bands, quality gates, PR template, documentation/configs, freeze windows, human-in-loop
    verification); it is adapted as `templates/contributor/AGENTS.md`.
  - `docs/development/INDEX.md`, `docs/development/catalog.md`, `docs/README.md` and the
    `codex/add-front-matter-template-to-docs` branch (`tools/scripts/lint-doc-front-matter.sh`)
    supplied the general-doc navigation and minimal four-field front-matter convention.
  - The live repo has accumulated mechanical drift from its own templates (see
    [`ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) §4–5 for the
    audited snapshot). The standard bases itself on the template/conventions, not the drift.
  - Repository root carries GPL-3.0; the SRS templates/standard text are first-party work by
    Jon Fortney/Fortney Manufacturing LLC and are adapted/redistributed here with attribution
    under this repository's documentation license (CC-BY-SA-4.0).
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
    This profile system is not present in `AgOpenGPS-Nexus` at review time and is imported
    here from this line of work.
  - `docs/governance/INTERIM_GOVERNANCE.md` documents the maintainer-led interim model.
- **`double07killor/AgOpenNext-JonsPlayground`** (public fork of AgOpenNext):
  - `docs/development/SRS/README.md`, `03_SRS_Section_Template.md`,
    `04_Option_Template.md`, `05_ADR_Template.md`, `TRACEABILITY_MATRIX.md`, system slices,
    sections, references and schemas.
  - `docs/governance/GOVERNANCE.md`, `DECISIONS.md`, `docs/DOC_TEMPLATE.md`,
    `docs/DEVELOPER_GUIDE.md` and `docs/team/` contributor profiles.
  - These supplied org-level metadata/change-log policy, decision levels (`L0`–`L4`) and
    contributor role definitions used in `contributors/README.md`. (The first draft of this
    standards repo over-weighted these later conventions over the original
    AgOpenGPS-Nexus; the alignment document records the corrections.)
- **`FortneyManufacturingLLC/CM5-AIO-V1`**:
  - The 2026-12-24 `docs/srs.md` (proposed AgOpenNexus Universal Field Controller SRS)
    informed the hardware/embedded addendum and compact profile: provisional vocabulary,
    pin/interface contract expectations, independent hardware safety, sourcing snapshots
    and scaling gates.
- **`FortneyManufacturingLLC/governance`**:
  - The public Open Source, Community Stewardship & Intellectual Property Policy supplies
    the licensing/contribution facts summarised in `contributors/README.md`.

## What this repo changes or adds

The reusable family/model resolver, subject-scoped evidence checks and catalog-locked
coverage engine were extracted from first-party UFC development. Shared tests and the
four-channel consumer example use invented fixtures. UFC requirements, model selections,
catalog datasets, evidence artifacts and project presentation remain consumer-owned.

- One canonical org entry point instead of templates scattered across branches/repos.
- Upstream-aligned templates and rules (03–05 verbatim; 00–02 structural adaptations).
- Two explicit profiles: compact single-file SRS (org extension) and full SRS workspace
  (AgOpenGPS-Nexus standard).
- A dependency-free validator (`scripts/validate_srs.py`) and reusable GitHub workflow that
  codify the upstream template and report drift.
- A hardware/embedded addendum separating proposed targets from validated limits.
- Consolidated org contributor facts (roles, `L0`–`L4` review levels, licensing summary,
  evidence, AI/agent rules), the upstream-derived `AGENTS.md` template, and the imported
  contributor profile format.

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

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Added AgOpenGPS-Nexus as canonical upstream and recorded the first-draft alignment correction; kept contributor-profile lineage and org additions. | Jon Fortney | |
| 2026-12-24 | Initial provenance and source list. | Jon Fortney | |
