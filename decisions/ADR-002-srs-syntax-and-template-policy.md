# ADR-002 - SRS syntax and template policy

*(Status: Accepted)*

**Authors:** Jon Fortney
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Related:** [standard](../standards/srs/standard.md), [alignment](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md)

## 1) Context

AgOpenGPS-Nexus defines the section/option/ADR templates and conventions, but its live docs
show drift and two overlapping status vocabularies. New repos need a clear canonical rule;
existing repos need a migration path that preserves IDs and content.

## 2) Decision

The SRS standard uses the upstream template as written, with these explicit resolutions:

- **Metadata:** SRS docs use the inline metadata headers from the upstream templates. YAML
  front matter is not required for SRS docs. General docs may use the optional four-field
  upstream front matter (`owner`, `status`, `last_reviewed`, `related_tickets`).
- **Workspace layout:** `00_ReadMe.md`, `01_Project_Charter.md`, `02_System_Slices.md`,
  `03_SRS_Section_Template.md`, `04_Option_Template.md`, `05_ADR_Template.md`, `sections/
  <NX_Domain>/` with section docs `NN_Title.md` and ADRs/options alongside (`NN-ADR-### -
  Title.md`, `NN-O# - Title.md`), `references/`, `appendices/`.
- **Requirement IDs:** `R-<SECTION/DOMAIN>-<NNN>` (three-digit suffix) for new requirements
  (e.g. `R-OS-000`, `R-10-000`). Legacy forms (`R-31000`, `R-BLOCK-01`) are preserved and
  mapped; never mass-renumber or recycle IDs.
- **Requirement table:** canonical columns `ID | Priority | Category | Summary |
  Source / C-IDs | Key Metrics / Verification`. Priority is the authoritative RFC-2119 level
  (`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`); the Summary column holds one
  observable, verifiable statement. Upstream's Requirement Sources & Rationale and
  Requirement-to-Verification Map tables are used as applicable.
- **Statuses:** Section flow follows `00_ReadMe.md` (Collecting proposals → Under review →
  Ready for ADR → Decided); the copied `03` template's older `drafting/review/final`
  placeholder and legacy `Proposed`/`Accepted`/`Revised` labels are accepted during
  transition and normalized when a section is touched. Option statuses follow the `04`
  template (`Proposed`, `Favored`, `In Review`, `Approved`, `Deprecated`) with the
  `00_ReadMe` flow describing transitions. ADR statuses follow `05`
  (`Proposed`, `Accepted`, `Superseded`, `Deprecated`, `Rejected`).
- **Change logs:** Section/option/ADR change logs use `Date | Summary | Author | PR / Issue`;
  the Project Charter keeps the upstream `Version | Date | Changes | Author | PR / Issue`
  table. Every non-trivial update adds a row.
- **Traceability:** Sections that define requirements include the `[X.16] Traceability` table
  (`Requirement ID | Related Option(s) | ADR(s) | Verification Artifact | Implementation
  Reference`) covering every requirement in that section. The `00_ReadMe.md` roll-up is
  encouraged; a separate global matrix is optional and not required.
- **Review/approval:** Org review levels (`L0`–`L4`) and evidence rules apply on top of the
  upstream workflow; see `contributors/README.md`.

## 3) Consequences

- The optional validator can enforce this syntax mechanically.
- Legacy docs can be migrated mechanically without changing meaning or IDs.
- Upstream inconsistencies are documented (alignment §4) rather than hidden.

## 4) Alternatives considered

- Accept every variant seen in upstream drift as canonical (rejected: would make the
  template unenforceable and multiply formats).
- Force a big-bang rewrite of all legacy docs (rejected: high risk, mixes formatting and
  semantic changes, loses history).

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Accepted: codify canonical SRS syntax, IDs, tables, status handling, change logs and traceability. | Jon Fortney | |
