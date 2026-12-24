# ADR-001 - Adopt AgOpenGPS-Nexus as the canonical SRS baseline

*(Status: Accepted)*

**Authors:** Jon Fortney
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Related:** [alignment](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md), [provenance](../docs/PROVENANCE.md)

## 1) Context

The first draft of this standards repository was written before locating the original
AgOpenGPS-Nexus SRS workspace. It invented new conventions (YAML front matter, renamed
requirement columns, separate `adr/`/`options/` folders, a required global traceability
matrix, simplified templates). Those differed from the actual upstream work: 120 SRS docs,
42 section documents, 56 ADRs alongside sections, and a detailed section/option/ADR template
refined over many hours.

## 2) Decision

Adopt **FortneyMFG/AgOpenGPS-Nexus** (`docs/development/SRS/`, reviewed at commit
`4ff3d5429f5d68cb213b952ff1def5b2e0d42e76`) as the canonical baseline for the org SRS
standard and templates.

- `03_SRS_Section_Template.md`, `04_Option_Template.md` and `05_ADR_Template.md` are copied
  verbatim from upstream (tracked by hash in `docs/upstream-templates.json`).
- `00_ReadMe.md`, `01_Project_Charter.md` and `02_System_Slices.md` templates mirror the
  upstream documents' structure.
- The upstream workspace layout, IDs, inline metadata headers, requirement/verification/
  traceability tables, status vocabularies and change-log formats are the defaults.
- The AgOpenNexus/AgOpenNext lineage and org governance remain sources for org-level
  additions (contributor facts, review levels, profiles), not replacements for upstream SRS
  conventions.

## 3) Consequences

- Project repos adopting the standard follow the same conventions as AgOpenGPS-Nexus and can
  move content between them without translation.
- Changes to upstream templates or conventions require updating the alignment document and
  copied templates/hashes.
- Org extensions must be labelled as additions in
  [`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md).

## 4) Alternatives considered

- Keep the first-draft conventions (rejected: unnecessary divergence and migration churn for
  AgOpenGPS-Nexus).
- Fork a new "improved" template without upstream alignment (rejected: loses the source
  work and creates competing standards).

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Accepted: adopt AgOpenGPS-Nexus as canonical SRS baseline and template source. | Jon Fortney | |
