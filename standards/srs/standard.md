---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: SRS Standard
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Normative rules for Fortney Manufacturing SRS workspaces and compact SRS documents.
---

# SRS Standard

This document defines the mechanical and editorial rules for Fortney Manufacturing SRS
artifacts. Read [`README.md`](README.md) first for the model and workflow. Where the word
**MUST**, **MUST NOT**, **SHOULD** or **MAY** is capitalised in this standard it describes
required, recommended or optional practice for the SRS itself, not a product requirement.

The validator in [`scripts/validate_srs.py`](../../scripts/validate_srs.py) implements the
machine-checkable subset of these rules. Passing the validator means the artifact is
structurally sound, not that its requirements are good.

## 1. Controlled documents and metadata

Every active Markdown document in an SRS workspace (and the compact SRS file itself) MUST
begin with YAML front matter. The minimum fields are:

```yaml
---
title: <document title>
version: 0.1.0
status: draft
owner: <role, team or person responsible>
authors:
  - <author name>
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: <one-line scope or lifecycle note>
---
```

Rules:

- `title`, `version`, `status`, `owner`, `authors`, `created`, `last_reviewed`,
  `review_cycle` and `license` MUST be present and non-empty.
- `version` MUST use `MAJOR.MINOR.PATCH` (SemVer-style). Start new documents at `0.1.0`.
- `status` MUST be one of: `draft`, `proposed`, `in-review`, `approved`, `accepted`,
  `favored`, `superseded`, `deprecated`, `rejected`, `retired`, `archived`. Use the status
  that matches the artifact type and lifecycle in [`README.md`](README.md); project repos
  may narrow this list, not widen it silently.
- `created` and `last_reviewed` MUST be `YYYY-MM-DD`.
- Every non-trivial edit MUST bump `version`, update `last_reviewed`, review `status`, and
  add a row to the document's **Change Log**.
- Every controlled document MUST end with a change-log heading (for example `## Change Log`
  or `## Appendix: Change Log`) followed by a Markdown table whose columns include
  `Version` and `Date`. The change-log table MUST have at least one row.

Recommended additional front-matter fields: `reviewers`, `approvers`, `related`, `notes`.

Paths and filenames:

- Use ASCII, lowercase kebab-case filenames and directories. Avoid spaces, `#`, `%` and
  non-ASCII characters in filenames so links remain portable.
- Section files: `sections/<section>-<slug>.md` (for example `sections/10-safety-fail-safe.md`).
  Optional domain folders under `sections/` are allowed; keep the section number in the
  filename.
- Options: `options/<section>-O<n>-<slug>.md`.
- ADRs: `adr/<section>-ADR-<nnn>-<slug>.md`.
- Overview/index: `README.md`; slice index: `SYSTEM_SLICES.md`; traceability:
  `TRACEABILITY_MATRIX.md`.
- Templates and explicitly inactive archives are ignored by the validator when they live
  under a directory named `templates/`. Do not leave placeholder templates mixed into active
  SRS folders.

## 2. Profiles and workspace layout

### Compact profile

Use one Markdown file (normally `docs/SRS.md`). It MUST contain:

1. front matter;
2. a purpose/scope section and a short context/constraints section;
3. one or more canonical requirement tables (see §4);
4. assumptions, open issues or risks where applicable;
5. a change log.

Decisions may be recorded as a short decision section or as ADR links. The validator does
not require a separate traceability matrix for compact documents.

### Full profile

Use a workspace directory (normally `docs/development/SRS/`). Recommended layout:

```text
docs/development/SRS/
├── README.md                  # overview, indexes, workflow expectations
├── SYSTEM_SLICES.md           # domains → sections map
├── TRACEABILITY_MATRIX.md     # every R- requirement mapped
├── sections/
│   └── 10-safety-fail-safe.md
├── options/
│   └── 10-O1-example-option.md
├── adr/
│   └── 10-ADR-001-example-decision.md
└── references/
    └── README.md
```

- The workspace MUST contain `TRACEABILITY_MATRIX.md`.
- Every active `*.md` under the workspace is a controlled document and MUST satisfy §1.
- Every requirement in a section MUST appear exactly once in the traceability matrix.
- References may hold canonical external facts, schemas or baselines. They MUST NOT contain
  hidden normative requirements; if a reference imposes a requirement, state it in a
  section and cite the reference as its source.
- Cross-domain dependencies MUST be explicit (link the related section/ADR).

## 3. Identifiers

Identifiers are permanent. An ID MUST NOT be reused for a different artifact after it is
superseded, retired or deleted.

| Artifact | Pattern | Example |
|---|---|---|
| Requirement | `R-<NS>-<NNN>` | `R-10-000`, `R-HW-IO-001` |
| Option | `<section>-O<n>` | `10-O1` |
| Open question | `Q-<NS>-<NNN>` | `Q-10-001` |
| Risk | `RISK-<NS>-<NNN>` | `RISK-10-001` |
| Issue | `ISSUE-<NS>-<NNN>` | `ISSUE-10-001` |
| Architecture decision record | `<section>-ADR-<nnn>` | `10-ADR-001` |

Where `<NS>` is a short uppercase section/namespace code made of letters, digits and
hyphens (for example `10`, `HW-IO`, `SEC`). `<NNN>` is a zero-padded three-digit sequence.
Section IDs are the numeric or short-code portion used as `<section>` (`10`, `HW-IO`).
Options use the section ID followed by `-O` and a sequence number without padding; ADR
numbers are zero-padded three digits.

Requirement IDs are the only IDs the validator counts globally. Other IDs SHOULD also be
globally unique per workspace. Keep a superseded requirement's row visible (for example in
the traceability matrix with a `waived`/superseded note or in a retired-requirements
section) so references never dangle.

## 4. Requirement tables

Every requirement MUST appear in a canonical table with these exact columns (case and
spacing insignificant for the validator, but use these labels):

| ID | Priority | Category | Requirement | Source / Rationale | Verification |
|---|---|---|---|---|---|
| `R-10-000` | MUST | Safety | Autosteer engages only when operator intent, system health and valid guidance are confirmed. | Charter §4; field incident review | Test: engage matrix rejects invalid states |

Rules:

- **ID** MUST match the requirement ID pattern in §3 and be unique across the workspace.
- **Priority** MUST be one of `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`. The
  priority column is authoritative; write the Requirement text as a plain declarative
  statement and do not repeat the modal verb inside it.
- **Category** MUST be one concise class. Recommended vocabulary: `Functional`,
  `Performance`, `Interface`, `Safety`, `Reliability`, `Security/Privacy`, `Usability`,
  `Operability`, `Portability`, `Maintainability`, `Compliance`, `Sourcing/Manufacturing`.
  Projects MAY add categories but must use them consistently in a section.
- **Requirement** MUST state one observable behavior, constraint or property: single
  actor/system, single condition and a measurable threshold/tolerance where performance is
  claimed. Split compound statements into separate rows unless they are inseparable.
- **Source / Rationale** MUST state where the requirement came from and why it exists
  (issue/discussion/standard/charter/field evidence/constraint). `TBD` is allowed only while
  the section is still collecting proposals, and must have a matching open question.
- **Verification** MUST name how compliance will be shown, using the methods in §5. A bare
  "test" or "review" without what is checked is insufficient. `TBD` is allowed only with an
  open question.
- Avoid weak words without measurable criteria: *fast, robust, adequate, appropriate,
  user-friendly, flexible, handle, support, efficient, minimal, etc.* When a word like
  "fast" is genuinely needed, qualify it with the metric and conditions.
- Do not prescribe an implementation in a requirement unless it is a real constraint (a
  mandated interface, component, standard or compatibility target). Put solution choices in
  options/ADRs.
- Requirements MUST NOT claim a capability is validated, certified or guaranteed unless the
  claim is itself linked to evidence. Use "target", "proposed" or "TBD" for unverified
  limits.

## 5. Verification methods and status

Use these method codes in the Verification column and matrix:

| Code | Method | What counts as evidence |
|---|---|---|
| `I` | Inspection / review | Signed review, checklist, drawing/schematic inspection record, or document trace |
| `A` | Analysis / calculation | Reproducible calculation, simulation, thermal/power/tolerance analysis with assumptions |
| `T` | Test / measurement | Test procedure + result on a named build/sample, with conditions and pass/fail against threshold |
| `D` | Demonstration | Recorded demonstration/field trial of the required behavior under stated conditions |
| `E` | Evaluation / study | Documented trade-off study or decision record closing the open question |

- A verification entry SHOULD combine the code with the concrete artifact or check, for
  example `A/T: transient clamp analysis then bench load-dump test` or
  `T: fault-injection matrix, safe state within 250 ms`.
- **Verification** proves the requirement was met; **validation** proves the requirement
  describes the right outcome. Both belong in review records when relevant.
- Mechanical presence (code merged, schematic drawn) is not verification evidence.

### Traceability matrix

In the full profile `TRACEABILITY_MATRIX.md` MUST contain a table with these columns:

| Requirement ID | Section | Verification | Evidence | Status | ADR |
|---|---|---|---|---|---|

Rules:

- Every requirement ID defined in an active section MUST appear exactly once.
- The matrix MUST NOT contain requirement IDs that are not defined in an active section.
- **Status** MUST be one of `planned`, `verified`, `failed`, `waived`.
- `verified` MUST have a concrete non-TBD **Evidence** entry (path, artifact ID, test
  report, measurement record or review record).
- `planned`, `failed` and `waived` MUST record the reason or next action in Evidence or in a
  linked issue; a waiver MUST name the owner/approver in the PR or issue.
- **ADR** contains the related ADR ID(s), or `TBD`/`-` when no decision is required yet.

## 6. Sections, options and ADRs

### SRS section

A section SHOULD include: section ID/title and status, purpose/scope, context and
dependencies, definitions where needed, normative requirements, acceptance/verification
notes, constraints, assumptions and risks/open issues, options/decision links, and change
log. Legacy comparison and long rationale belong in informative subsections or references.
A section's status line uses one of: `Collecting proposals`, `Under review`,
`Ready for ADR`, `Decided`.

### Option / evaluation

An option SHOULD include: option ID, summary, problem/goals/non-goals, how it satisfies or
conflicts with requirement IDs, architecture overview, interfaces/contracts, dependencies
and constraints, security/safety, performance/sizing targets, operability, packaging and
rollout/migration, risks, alternatives and validation plan. Options are informative;
they do not become binding until an accepted ADR adopts them. Keep scoring evidence
(dates, benchmarks, assumptions) with the option or decision matrix.

### ADR

An ADR records a decision. It MUST include: ADR ID and status, context/problem, the explicit
decision and scope, consequences (positive and negative/trade-offs), rationale,
alternatives considered and why not selected, risks/mitigations, affected requirements
(`R-` IDs), and references. Follow-up actions belong in linked issues/tasks. Once accepted,
an ADR is not silently edited to change its meaning: supersede it with a new ADR and
cross-link both. Status values: `Proposed`, `Accepted`, `Superseded`, `Deprecated`,
`Rejected`. The validator does not parse ADR prose; reviewers enforce this section.

## 7. Change control and review

Default review levels (`L0`–`L4`) and required evidence are in
[`contributors/README.md`](../../contributors/README.md). For SRS artifacts:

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
risks. Do not merge a requirement change that leaves the traceability matrix stale.

## 8. Validator

Run:

```bash
python scripts/validate_srs.py --profile compact docs/SRS.md
python scripts/validate_srs.py --profile full docs/development/SRS
```

The validator checks:

- YAML front matter, required fields, version and date shape, and allowed document status;
- a change-log heading and table in every controlled document;
- Markdown table column consistency;
- canonical requirement table headers, requirement ID format, allowed priority and non-empty
  fields;
- unique requirement IDs across the workspace;
- in full profile: traceability matrix presence, required columns, exact coverage of every
  requirement, allowed status and evidence for `verified` rows;
- relative Markdown links resolve to existing files.

It ignores files under a `templates/` directory, dot-directories, and `node_modules/`.
Template examples that intentionally contain placeholders MUST stay under `templates/` or
be filled in before validation. The validator is intentionally dependency-free (Python 3
standard library only).

## 9. Compact-to-full graduation

You MAY start compact and graduate later. When graduating:

1. Keep the existing requirement IDs unchanged and create the full folder layout.
2. Split requirements into sections without renumbering; move verification detail into the
   traceability matrix while keeping the Verification column meaningful.
3. Turn substantive decisions into ADRs and link them from the affected requirements.
4. Preserve the compact file's history in the new overview/change log; archive or redirect
   the old file so links do not break.
5. Move open questions and risks into the relevant sections; do not drop them.
6. Re-run the validator in `full` mode and update the traceability matrix.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial SRS standard: metadata, profiles, IDs, requirement tables, verification, traceability, sections/options/ADRs, review levels and validator rules. | Jon Fortney | |
