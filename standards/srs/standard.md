---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: SRS Standard
version: 0.2.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Normative rules for SRS workspaces, aligned with the upstream AgOpenGPS-Nexus templates and conventions.
---

# SRS Standard

This document defines the rules for Fortney Manufacturing SRS artifacts. It is closely
modelled on the **FortneyMFG/AgOpenGPS-Nexus** SRS workspace
(`docs/development/SRS/`, reviewed at commit `4ff3d5429f5d68cb213b952ff1def5b2e0d42e76`).
Templates `03_SRS_Section_Template.md`, `04_Option_Template.md` and
`05_ADR_Template.md` are copied from upstream; `00_ReadMe`, `01_Project_Charter` and
`02_System_Slices` templates mirror the upstream documents' structure. Every deliberate
addition or deviation is listed in
[`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](../../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md).

Read [`README.md`](README.md) first for the model and workflow. Capitalised **MUST**,
**MUST NOT**, **SHOULD** and **MAY** in this standard describe required practice for the
SRS itself. The validator in [`scripts/validate_srs.py`](../../scripts/validate_srs.py)
checks the machine-checkable subset; passing it does not prove requirements are good.

## Quick reference

| You need to… | Rule |
|---|---|
| Identify a document | Inline metadata header from the upstream template — **no YAML** in SRS docs |
| Lay out a workspace | `00_ReadMe.md` … `05_ADR_Template.md`, `sections/<NX_Domain>/` (options & ADRs beside sections) |
| Number a requirement | `R-<SECTION/DOMAIN>-<NNN>` (three digits); never reuse IDs |
| Write the requirement table | `ID \| Priority \| Category \| Summary \| Source / C-IDs \| Key Metrics / Verification` |
| Show traceability | Every requirement section includes `[X.16] Traceability` covering all its requirements |
| Record a change | `Date \| Summary \| Author \| PR / Issue` (Charter keeps its versioned table) |
| Check it | `python scripts/validate_srs.py --profile full docs/development/SRS` |

---

## 1. Metadata and document headers

SRS documents use **inline metadata headers**, as in the upstream AgOpenGPS-Nexus
templates.

> **No YAML in SRS docs.** Front matter is not required, and should not be added just for
> tooling. General docs outside the SRS may use the optional four-field block in §1
> (*General documentation*).

### SRS section header (from `03_SRS_Section_Template.md`)

```markdown
# [Section Number] - [Section Title]
*(Status: [drafting/review/final])*

**Section ID:** [X]
**Version:** 0.1.0
**Editors:** @owner, @reviewer
**Last Updated:** 2025-10-20
**Related Sections:** [IDs or links]
**Upstream Dependencies:** [IDs]
**Downstream Impacts:** [IDs]
```

### Option header (from `04_Option_Template.md`)

`Option ID`, `Section ID`, `Version`, `Authors`, `Reviewers`, `Created`, `Last Updated`,
`Related SRS`, `Related ADRs`, plus a status line
`*(Status: Proposed | Favored | In Review | Approved | Deprecated)*`.

### ADR header (from `05_ADR_Template.md`)

`ADR ID`, `Section`, `Authors`, `Reviewers`, `Created`, `Last Updated`, `Supersedes`,
`Superseded by`, `Related SRS`, `Related Options`, plus a status line
`*(Status: Proposed | Accepted | Superseded | Deprecated | Rejected)*`. Newer upstream
ADRs sometimes use `- **Status:** Accepted`; both styles are accepted.

### Project overview / charter / slices

`00_ReadMe.md`, `01_Project_Charter.md` and `02_System_Slices.md` use the inline header
fields shown in their templates (status line, authors/team, last updated, version/document
control where applicable). Do not replace those headers with YAML.

### General documentation (outside the SRS workspace)

General docs may omit front matter or use the minimal upstream front-matter convention:

```yaml
---
owner: <team-or-role>
status: <active|reference-notes|...>
last_reviewed: YYYY-MM-DD
related_tickets: []
---
```

This is the four-field convention checked by upstream's
`tools/scripts/lint-doc-front-matter.sh` (`owner`, `status`, `last_reviewed`,
`related_tickets`). SRS documents themselves use inline headers, not this block.

### Change logs

- Every section, option and ADR MUST end with a change-log heading and table. Canonical
  headings include `## Section Change Log`, `## Change Log`, `## Appendix A - Change Log`;
  numbered variants (for example `## 10.7 Change Log`) are allowed.
- For section, option and ADR change-log tables the canonical columns are:

  | Date | Summary | Author | PR / Issue |
  |---|---|---|---|

  `Date`, `Summary` and `Author` are required; `PR / Issue` is expected (optional in
  practice, but include the column). Project Charter change logs follow upstream's
  versioned table (`Version | Date | Changes | Author | PR / Issue`).
- Every non-trivial edit adds a change-log row and updates the header's version/last-updated
  fields where present. Missing change logs are a compliance error for new work.

## 2. Workspace layout and naming

The full profile mirrors AgOpenGPS-Nexus:

```text
docs/development/SRS/
├── 00_ReadMe.md                  # overview, indexes, workflow, status flows, traceability roll-up
├── 01_Project_Charter.md         # scope, vision, non-goals, governance, risks
├── 02_System_Slices.md           # domain → section map and sequencing hints
├── 03_SRS_Section_Template.md    # copy/template (ignored by validator)
├── 04_Option_Template.md         # copy/template (ignored by validator)
├── 05_ADR_Template.md            # copy/template (ignored by validator)
├── NOTES.md                      # optional working notes / redirects
├── sections/
│   └── <NX_Domain>/              # e.g. 1X_Platform_Foundations, 5X_Hardware_IO_Device_Layer
│       ├── <NN>_<Title>.md       # SRS section (underscore convention)
│       ├── <NN>-ADR-### - <Title>.md
│       └── <NN>-O# - <Title>.md
├── references/                   # canonical facts, schemas, baselines
└── appendices/                   # schemas, registries, samples
```

Rules:

- A full workspace MUST contain `00_ReadMe.md`, `02_System_Slices.md` and a `sections/`
  directory. `01_Project_Charter.md` and the upstream templates are expected as part of
  the workspace; templates are copied from `engineering-standards` and ignored by the
  validator.
- Keep ADRs and options **alongside the section documents** under `sections/<NX_Domain>/`,
  as upstream does — not in separate `adr/` or `options/` folders.
- Use the upstream filename conventions: section `NN_Title.md`, option
  `NN-O# - Title.md`, ADR `NN-ADR-### - Title.md`. Existing files with spaces/`%20` links
  are accepted; URL-encode spaces in Markdown links. Avoid introducing non-ASCII filename
  characters; preserve existing names when migrating so links do not break.
- `references/` holds canonical external/internal facts, schemas or baselines. They MUST
  NOT contain hidden normative requirements; if a reference imposes a requirement, state
  it in a section and cite the reference as its source.
- Templates are not normative requirements. Files named `*_Template.md` are ignored by the
  validator.

## 3. Identifiers

IDs are permanent and MUST NOT be reused. Use the upstream forms:

| Artifact | Pattern | Examples |
|---|---|---|
| Requirement | `R-<SECTION/DOMAIN>-<NNN>` (three digits) | `R-OS-000`, `R-HW-IO-001`, `R-10-000` |
| Option | `<section>-O#` | `10-O1`, `O-HW-5` |
| ADR | `<section>-ADR-<nnn>` | `10-ADR-001`, `11-ADR-001` |
| Open question | `Q-<SECTION/DOMAIN>-<NNN>` | `Q-OS-001` |
| Risk / issue | `RISK-...`, `ISSUE-...` | `RISK-10-1`, `ISSUE-10-1` |
| Design consideration / constraint | `C1`, `C2`, … | `C1` (referenced by `Source / C-IDs`) |

- Sections use the numeric or short-code prefix (`10`, `OS`, `HW-IO`); options and ADRs
  use the section ID as their prefix (`10-O1`, `10-ADR-001`).
- Legacy forms in upstream docs (`R-31000`, `R-BLOCK-01`) are historical; do not create new
  IDs in those forms and never renumber existing IDs during adoption. New requirements use
  the three-digit `R-<...>-<NNN>` form.
- Keep superseded IDs visible in history/traceability so references never dangle.

## 4. Requirement tables

The canonical requirement table is the upstream template:

| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |
|---|---|---|---|---|---|
| R-OS-000 | MUST | Compatibility | Provide at least one desktop-class operating system build capable of running both Core and UI processes (Full-Stack mode). | Legacy baseline, C1 | Installer or package launches; UI renders; smoke tests pass. |

Rules:

- **ID** MUST match `R-<SECTION/DOMAIN>-<NNN>` and be unique across the workspace. IDs may
  be bold or backtick-wrapped in tables; the validator strips formatting.
- **Priority** MUST be `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT` or `MAY`. It is
  authoritative; avoid repeating the modal verb in **Summary**.
- **Category** is one concise class (Capability, Performance, Compatibility, Safety,
  Interface, Security, Reliability, Observability, Portability, Maintainability,
  Compliance, Sourcing/Manufacturing, etc.). Use categories consistently within a section.
- **Summary** states one observable behaviour, constraint or property with a clear actor and
  condition; include measurable thresholds/conditions for performance claims. Avoid weak
  words without measurable criteria (*fast, robust, adequate, appropriate, user-friendly,
  flexible, handle, support, efficient, minimal, etc.*). Split compound statements unless
  inseparable.
- **Source / C-IDs** states where the requirement came from and why, referencing design
  considerations `C#` or issue/discussion/standard/evidence. `TBD` is allowed only with a
  matching open question while collecting proposals.
- **Key Metrics / Verification** names how compliance will be shown and the pass threshold.
  Verification method codes are a recommended org addition (not required by the upstream
  template): `I` inspection/review, `A` analysis/calculation, `T` test/measurement,
  `D` demonstration, `E` evaluation/study. A bare "test" or "review" is insufficient.
- Do not prescribe implementation in a requirement unless it is a genuine constraint
  (mandated interface, component, standard or compatibility target). Put solution choices
  in options/ADRs.
- Requirements MUST NOT claim a capability is validated, certified or guaranteed unless the
  claim is linked to evidence. Use proposed/target/TBD for unverified limits.

Supporting tables from the upstream section template (use as applicable):

- **Requirement Sources & Rationale**: `Req ID | Source (issue/discussion/standard) | Rationale (one line)`.
- **Requirement-to-Verification Map**: `Req ID | Verification Type | Artifact / Location | Pass/Fail Threshold`.

## 5. Verification, traceability and conformance

- **Verification** proves the requirement was met; **validation** proves the requirement
  describes the right outcome. Both belong in review records when relevant.
- Mechanical presence (code merged, schematic drawn) is not verification evidence.
- Every section that defines requirements MUST include the template's
  `[X.16] Traceability` table with the canonical columns:

  | Requirement ID | Related Option(s) | ADR(s) | Verification Artifact | Implementation Reference |
  |---|---|---|---|---|

  Every requirement defined in that section's requirement table(s) MUST appear in its
  traceability table. Link real artifacts (test result, benchmark, analysis, review record)
  or mark `TBD`/planned with an issue; never record unrun checks as evidence. `00_ReadMe.md`
  may carry a repository-level traceability roll-up as upstream does; a separate
  `TRACEABILITY_MATRIX.md` is optional (inherited from the AgOpenNexus/AgOpenNext lineage)
  and not required by the validator.
- Use the **Conformance** block from the template: an implementation conforms when all MUST
  requirements are satisfied and verified, all SHOULD requirements are satisfied or
  explicitly waived with justification, and no MUST NOT requirement is violated.
- Waivers SHALL name the requirement/decision, reason and approver.

## 6. Sections, options and ADRs

### SRS section

Use the full `03_SRS_Section_Template.md`: purpose & scope; context; legacy comparison;
definitions; requirements; acceptance criteria & verification; constraints; risks & open
issues; design considerations; option overview; comparison matrix; decision matrix
(weighting, 1–5 scoring scale, evidence, weighted table, decision summary); evaluation &
verification; implementation policy; community sentiment; traceability; conformance;
standards context; section change log. Remove/replace placeholder rows with project
content; keep the structure decision-neutral until an ADR is accepted. Standards context
aligns with ISO/IEC/IEEE 29148:2018 and IEEE 1016:2017 as upstream states.

### Option / evaluation

Use `04_Option_Template.md`: summary; problem/goals/non-goals; architecture overview;
interfaces & contracts; dependencies & constraints; security, privacy & compliance;
performance & sizing targets; operability; packaging & distribution; migration, rollout &
backout; risks & failure modes; alternatives considered; validation plan; effort &
complexity; community/ecosystem impact; references; change log; review checklist. Options
are informative and do not become binding until an accepted ADR adopts them. Keep scoring
evidence (dates, benchmarks, assumptions) with the option/decision matrix.

### ADR

Use `05_ADR_Template.md`: context; decision; consequences; rationale; alternatives
considered; implementation & governance; risks & mitigations; legacy notes; governance
updates; references; change log. ADR status values are `Proposed`, `Accepted`, `Superseded`,
`Deprecated`, `Rejected`. Once accepted, an ADR is not silently rewritten to change its
meaning: supersede it with a new ADR and cross-link both. Follow-up actions belong in linked
issues/tasks. The validator checks structure/change log/link mechanics; reviewers enforce
the content.

## 7. Change control and review

Default org review levels (`L0`–`L4`) and required evidence are in
[`contributors/README.md`](../../contributors/README.md); the upstream project-level
ticket/ownership/quality-gate workflow is adapted as
[`templates/contributor/AGENTS.md`](../../templates/contributor/AGENTS.md). For SRS
artifacts:

- `L0`: typo/formatting only; no requirement meaning or IDs change.
- `L1`: wording clarification that does not change intent, or template/navigation fixes;
  one non-author reviewer.
- `L2`: adding/refining requirements within one domain or changing a section's content
  without crossing domains; one non-author reviewer plus the section owner/lead.
- `L3`: cross-domain requirements, public contract/interface changes, new section, or
  requirement deletion/supersession; at least two reviewers, linked options/evaluation and
  a draft/updated ADR where a decision is involved.
- `L4`: architectural direction, safety concept, governance/licensing or breaking platform
  change; owner/coordinator approval plus at least one non-author systems engineer or
  maintainer, with ADR/RFC and validation plan.

Every PR that changes an SRS MUST state: what changed, why, the requirement/ADR IDs
affected, verification/evidence status, and any unsupported requirements or unresolved
risks. Do not merge a requirement change that leaves the traceability table or change log
stale. Upstream's project workflow maps every change to one task ticket (`NX-###` style),
references it in commit/PR text, and tracks human verification; adopt that pattern where
the project uses `tasks.md` and `AGENTS.md` (see the AGENTS template).

## 8. Validator

Run:

```bash
python scripts/validate_srs.py --profile compact docs/SRS.md
python scripts/validate_srs.py --profile full docs/development/SRS
```

The validator implements the rules above for the full profile (AgOpenGPS-Nexus workspace):

- expects `00_ReadMe.md`, `02_System_Slices.md` and `sections/`; checks relative Markdown
  links and table column consistency across all active Markdown files;
- validates section/option/ADR inline status lines and change logs (`Date`, `Summary`,
  `Author`; `PR / Issue` recommended);
- requires canonical requirement-table columns, valid/unique `R-...` IDs, allowed priorities
  and non-empty fields; warns on weak words and mixed modal levels in a Summary;
- requires a canonical traceability table for every section that defines requirements and
  verifies every requirement in that section appears in it;
- skips `*_Template.md` files, dot-directories, `node_modules/` and sample/schema asset
  directories under `appendices/`.

For the compact profile it expects a file (or directory of files) with the same canonical
requirement tables, IDs, links, table shapes and a change log with `Date`/`Summary`/`Author`.

The validator is intentionally strict about the upstream *template* rather than the current
drifted state of existing docs; running it against AgOpenGPS-Nexus is an audit tool, not a
claim that every legacy doc already complies (see the Alignment document for the current
upstream drift snapshot). It is dependency-free (Python 3 standard library only).

## 9. Compact profile and graduation

The compact profile is an org extension for small repositories; see
[`templates/srs/compact/SRS.md`](../../templates/srs/compact/SRS.md). It uses:

- the same inline metadata style and canonical requirement columns/IDs;
- requirement sources & rationale, acceptance/verification, constraints/risks and an
  options/decisions section;
- a `Date | Summary | Author | PR / Issue` change log;
- no requirement for a separate traceability table (the verification table is inline).

When graduating compact → full:

1. Keep requirement IDs unchanged; create `00_ReadMe.md`, `01_Project_Charter.md`,
   `02_System_Slices.md` and `sections/<NX_Domain>/…` per upstream layout.
2. Move requirements into section tables without renumbering; add the
   `[X.16] Traceability` table and verification map.
3. Turn substantive decisions into ADRs alongside the sections and link them from affected
   requirements.
4. Preserve the compact file's history in the overview/change log; archive or redirect the
   old file so links do not break.
5. Add a project `AGENTS.md` from the template if the repo uses task tickets/human QA.
6. Re-run the validator in `full` mode.

## 10. Reports, evidence and quality tooling

`scripts/srs_report.py` generates deterministic companion artifacts from the canonical
requirement tables (compact or full profile):

| Output | What it gives you |
|---|---|
| `--manifest-out` | Machine-readable JSON manifest of requirements, sections, ADRs, options and evidence status |
| `--health-out` | SRS health report: counts by priority/section, verification coverage, TBDs, decision index |
| `--evidence-out` | Verification evidence & waiver register (`Requirement ID \| Priority \| Verification \| Evidence \| Status \| Waiver`); preserves existing evidence/status/waiver rows on regeneration |
| `--index-out` | Generated section/requirement index (replaces hand-maintained catalogs) |
| `--impact-out --base-ref <ref>` | Change-impact report vs a git ref: added/changed/removed requirements and review checklist |
| `--check` | Fails if generated files are missing or stale (use in CI) |

Rules:

- Generated files carry a `GENERATED FILE - do not edit by hand` notice; edit the SRS or
  evidence register and regenerate. Commit generated reports alongside the SRS so readers
  see them on GitHub.
- **Evidence:** a requirement is `verified` only when concrete evidence is linked;
  `planned`/`TBD` rows are open work; `waived` rows name reason and approver. Never mark a
  requirement verified without an artifact.
- **Hazard trace** (`templates/srs/HAZARD_TRACE.md`) links hazards/failure modes to
  requirements, mitigations and verification evidence. It is a trace aid, not a
  certification.
- **Interfaces / cross-repo index** (`templates/srs/INTERFACES.md`) links external systems,
  repos and contracts so interface requirements cannot drift apart silently.
- **Decision card** (`templates/srs/ADR_DECISION_CARD.md`) is an optional org extension to
  prepend to new ADRs; upstream `05_ADR_Template.md` stays verbatim.
- **Agent playbook** (`templates/contributor/AGENT_PLAYBOOK.md`) gives agents safe commands
  and rules: never invent requirements/evidence, never auto-mark verified, never renumber
  IDs, never hand-edit generated files.
- **Multiple SRS documents:** pass multiple paths to `srs_report.py` (for example a main
  board SRS plus a wake/power SRS) to aggregate them into one manifest/health/evidence/index
  set. Keep each document focused on one scope; link related SRS documents from their
  headers and `srs-interfaces.md`.
- **Capability badges / pinout:** `scripts/render_pinout.py` combines a capability registry,
  a pin allocation manifest and the generated SRS manifest to render SVG/HTML pinouts. A
  badge appears only when the capability's MUST requirements are verified and SHOULD
  requirements are verified or waived; badges link to the capability SRS. See
  [`standards/pinout/README.md`](../../standards/pinout/README.md).
- **Fitness functions:** where practical, encode important decisions as automated checks
  (schema/contract tests, performance budgets, pin/interface matrix checks) and reference
  the requirement IDs in test/report names so coverage is computable.

## 11. Requirement quality examples

| Weak | Better |
|---|---|
| Output is fast. | Output reaches steady state within 10 ms of enable at 25 °C. |
| Support CAN. | The controller provides one CAN FD interface on pins 29/30 at 1 Mbit/s. |
| Handle faults safely. | Outputs enter the safe state within 10 ms of hardware inhibit assertion. |
| The board is automotive compatible. | The board operates from a nominal 12 V automotive supply (8–36 V continuous, subject to validation). |
| Uses appropriate protection. | Inputs survive reverse polarity and load-dump transients per the validated protection analysis. |

Keep one observable behaviour per row; split compound requirements where practical. Mixed
modal levels in one Summary (e.g. MUST and MAY) trigger a validator warning.

## 12. Markdown styling

See [`docs/MARKDOWN_STYLE.md`](../../docs/MARKDOWN_STYLE.md) for the readability conventions:
at-a-glance cards, portable callout vocabulary, small tables, good/weak examples, diagrams,
decision cards, generated content notices, typography and link hygiene.

## 13. Capability decomposition and document responsibilities

Subsequent capability requirements are split across documents by responsibility:

| Document | Responsibility |
|---|---|
| Functional SRS | Required capabilities, behavior, performance and logical resource requirements. |
| Hardware SRS | Electrical capabilities and constraints necessary to satisfy functional requirements. |
| ADR | Implementation methodology, component selection, circuit topology and engineering trade-offs. |
| Pin allocation | Physical pin assignments, quantities and resource conflicts. |
| Verification specification | Test procedures and acceptance criteria demonstrating requirements compliance. |

**Example:** a section-control requirement might specify switching a 24 V inductive load at
1 A using one external GPIO. The GPIO-M hardware requirements inherit that capability, while
the ADR determines the driver IC, protection circuitry and implementation.

Requirements should constrain the design only as much as necessary to achieve the intended
functionality. Keep each capability document simple and specific; link related SRS documents
rather than merging scopes. Use the resource requirements table (`Resource | Quantity`) for
logical resources, external connector pins and physical MCU pins (physical pins determined by
ADR).

## 14. Capability section convention

For each capability, where applicable, structure the document/section as:

| Section | Content |
|---|---|
| Purpose | Why the capability exists |
| Functional requirements | What the system shall or should accomplish |
| Performance requirements | Measurable electrical or operational requirements |
| Resource requirements | Logical resources and external pins required per instance |
| Implementation Option 1 | V5 Reference Board implementation |
| Implementation Option 2+ | Alternative or improved implementations |
| ADR scope | Decisions requiring engineering evaluation |
| Open requirements | Unresolved functional or performance requirements |

Keep each capability document simple and specific. Implementation options are informative
until an ADR adopts one; unresolved items belong in Open requirements rather than being
silently omitted.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.3.3 | 2026-12-24 | Added capability section convention (Purpose, Functional/Performance/Resource requirements, Implementation Options, ADR scope, Open requirements) and Open requirements template section. | Jon Fortney | |
| 0.3.2 | 2026-12-24 | Added capability decomposition/document-responsibility convention and resource-requirements table guidance. | Jon Fortney | |
| 0.3.0 | 2026-12-24 | Added reports/evidence/quality tooling section, requirement quality examples, Markdown style guide, new templates (evidence register, hazard trace, interfaces, ADR decision card, agent playbook) and mixed-modal validator warning. | Jon Fortney | |
| 0.2.0 | 2026-12-24 | Re-based standard on AgOpenGPS-Nexus upstream: inline metadata (no mandatory YAML in SRS docs), upstream workspace layout/filenames, canonical requirement/source/verification/traceability/change-log columns, section traceability instead of mandatory global matrix, upstream template alignment; compact profile and validator retained as org extensions. | Jon Fortney | |
| 0.1.0 | 2026-12-24 | Initial SRS standard: metadata, profiles, IDs, requirement tables, verification, traceability, sections/options/ADRs, review levels and validator rules. | Jon Fortney | |
