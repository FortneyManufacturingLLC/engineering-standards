# ADR-004 - Org extensions to the upstream SRS standard

*(Status: Accepted)*

**Authors:** Jon Fortney
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Related:** [alignment](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md), [templates](../templates/)

## 1) Context

AgOpenGPS-Nexus is a software/platform SRS. Fortney's broader portfolio includes hardware
boards, small libraries, firmware components and multiple communities, and has additional
contributor/licensing/governance needs. Some material from the later AgOpenNexus/AgOpenNext
lineage is also worth keeping, but not at the cost of replacing the original conventions.

## 2) Decision

The following are explicit **org extensions**; they must use upstream conventions and be
listed in the alignment document:

1. **Compact SRS profile** (`templates/srs/compact/SRS.md`) — one document with the same
   inline metadata, canonical columns, IDs, verification and change log for small repos.
2. **Hardware / embedded addendum** — requirements for provisional vs validated limits,
   bench/analysis evidence, pin/interface contracts, independent hardware safety, dated
   sourcing snapshots, baseline audits and scaling gates.
3. **Contributor facts** — org-level roles/responsibility, `L0`–`L4` review levels, evidence,
   licensing/copyright summary, security and AI/agent contribution rules; derived from
   org governance and the AgOpenNexus/AgOpenNext lineage.
4. **Contributor profiles** — the `docs/team` profile format imported from
   AgOpenNexus/AgOpenNext history (`contributors/profiles/`), including the starter profile.
5. **`AGENTS.md` template** — adapted from AgOpenGPS-Nexus `AGENTS.md`, generic placeholders.
6. **Generic document template** — uses the optional four-field upstream front matter.
7. **Validator + reusable workflow + upstream hash manifest** — tooling to protect the
   standards; does not change SRS conventions.

## 3) Consequences

- Project repos can adopt only the pieces they need (e.g. compact + hardware addendum for a
  board repo; full workspace + AGENTS for a platform repo).
- Additions must stay compatible with upstream syntax so content can move between repos.
- Any new extension requires an update to the alignment document and (if material) a new
  ADR here.

## 4) Alternatives considered

- Only mirror upstream exactly with no org extensions (rejected: hardware projects and small
  repos would invent ad-hoc formats again).
- Fold all later AgOpenNexus/AgOpenNext governance into the SRS standard (rejected: that was
  the first-draft mistake; it diluted the original template).

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Accepted: list compact profile, hardware addendum, contributor facts/profiles, AGENTS template, generic doc template and tooling as org extensions. | Jon Fortney | |
