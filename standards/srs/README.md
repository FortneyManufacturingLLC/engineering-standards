---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: What an SRS Is and How It Works
version: 0.2.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Orientation to the SRS model, lifecycle and document graph; aligned to AgOpenGPS-Nexus.
---

# What an SRS Is and How It Works

> **One sentence:** A Software/System Requirements Specification (SRS) is the project's
> durable, evidence-backed record of **what must be true**, **how we will know**, and
> **which decisions and evidence justify it**.

This standard is distilled from the original **FortneyMFG/AgOpenGPS-Nexus** SRS work
(`docs/development/SRS/`, reviewed at commit `4ff3d5429f5d68cb213b952ff1def5b2e0d42e76`). The
templates for sections, options and ADRs are taken from that repository; see
[`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](../../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) for
the source mapping and the complete list of org additions/deviations.

The SRS is not a design document, a task list, or a sales pitch. It is the shared contract
that lets hardware, firmware, software, test, documentation and future contributors work on
the same system without relying on memory, chat history or one person's understanding.

> **At a glance**
> - **Sections are normative** (requirement tables only); context, options and rationale
>   are informative.
> - **Options explore; ADRs decide.** An option never becomes binding until an accepted
>   ADR adopts it.
> - **Every requirement is traceable** to verification and a decision.
> - **Keep history:** change logs, supersession and versioned docs; never reuse IDs.

## What an SRS is — and is not

| An SRS is | An SRS is not |
|---|---|
| A living, versioned set of requirements and links | A one-time document frozen before coding |
| Implementation-neutral about *what* must be true | A design or architecture document (that belongs in options and ADRs) |
| Testable: each requirement has a verification method | A wish list with words like "fast", "robust" or "user-friendly" |
| A graph: requirements → options → decisions → evidence | A pile of unrelated sections |
| Honest about status: proposed, accepted, verified, superseded | A marketing claim that everything is already validated |
| A record of deliberate exclusions and compromises | A silent collection of only the easy requirements |

## The SRS graph

An SRS workspace has linked document types. Each has one job.

```mermaid
flowchart LR
  CH[01 Project Charter<br/>scope, vision, non-goals] --> SL[02 System Slices<br/>domain map]
  SL --> SEC[Sections<br/>requirements R-]
  SEC --> OPT[Options<br/>O-, evaluations & decision matrix]
  SEC --> REF[References<br/>canonical facts & schemas]
  OPT --> ADR[ADRs<br/>decisions & consequences]
  SEC --> ADR
  SEC --> TRACE[Section traceability<br/>requirement → option/ADR/artifact]
  ADR --> TRACE
```

| Document | Question it answers | Normative? | Upstream path (full profile) |
|---|---|---|---|
| **Project Charter** | Why does this project exist, for whom, and what is deliberately out of scope? | Guiding; constraints | `docs/development/SRS/01_Project_Charter.md` |
| **SRS Overview** | What is this workspace, how do I navigate it, and where are the indexes? | Informative | `docs/development/SRS/00_ReadMe.md` |
| **System Slices** | Which domains exist and which section owns each one? | Informative index | `docs/development/SRS/02_System_Slices.md` |
| **Section** | What must the system do in this domain, and how is it verified? | **Normative requirements** (`R-` IDs) | `docs/development/SRS/sections/<NX_Domain>/<NN>_<Title>.md` |
| **Option / evaluation** | What are the credible ways to satisfy the requirements, and what do the trade-offs look like? | Informative until an ADR adopts it | `sections/<NX_Domain>/<NN>-O# - <Title>.md` |
| **ADR** | What did we decide, why, what are the consequences, and what does it affect? | Binding decision | `sections/<NX_Domain>/<NN>-ADR-### - <Title>.md` |
| **Reference** | What canonical external/internal facts, schemas or baselines must requirements respect? | Informative/constraint source | `docs/development/SRS/references/` |
| **Appendices** | Supporting schemas, registries, samples and catalogs | Informative | `docs/development/SRS/appendices/` |
| **Traceability** | Which requirement maps to which options, ADRs, verification artifact and implementation? | Tracking; updated with evidence | Section `[X.16] Traceability` table + `00_ReadMe.md` roll-up |

A **compact SRS** is an org extension for small repos (a board, module, library or single
subsystem): one document with the same inline metadata, requirement table, source/rationale,
verification, option/decision and change-log conventions. See
[Profiles](#profiles) below.

## Normative vs informative

This distinction is not optional. Readers and tools must be able to tell what is binding.

- **Normative** content states what the system must do or be. In the full profile it lives
  in the requirement tables of each section. Each requirement has an ID, a priority
  (`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`), a category, a summary, a source
  (`Source / C-IDs`) and a verification method/metric (`Key Metrics / Verification`).
- **Informative** content explains, motivates, compares or links. Context, legacy
  comparison, diagrams, option analyses, examples and rationale are informative unless a
  requirement table explicitly makes part of them normative.
- Only an **accepted ADR** changes a decision. An option, a discussion comment, a merged
  implementation PR or a verbal agreement does not silently rewrite requirements. If the
  requirement changes, update the requirement, its version/change log and traceability; if
  the decision changes, write or supersede an ADR.

## How the work flows

1. **Frame it.** Update the Charter or the relevant System Slice if the scope, domain or
   non-goals change. If it is a new domain, add a section stub first.
2. **Collect requirements.** Write the problem statement, context, legacy comparison,
   definitions, assumptions and draft requirements in the section. Each requirement is
   small, measurable and has a source/rationale. Default section state: *Collecting
   proposals*.
3. **Review the requirement set.** Once baseline success metrics exist and open questions
   are narrowed to decision-ready prompts, move the section to *Under review*.
4. **Evaluate options.** List credible alternatives, compare them against the requirements
   with evidence (tests, benchmarks, datasheets, trade-off analysis), and record open
   questions. Use the option template and decision matrix where structured comparison is
   needed. Do not hide an option because it is inconvenient.
5. **Decide.** When a preferred option and acceptance criteria exist, move to *Ready for
   ADR*, write an ADR, review it, and accept it. The section becomes *Decided*. Record the
   winning option, rejected alternatives and consequences.
6. **Trace and verify.** Update the section `[X.16] Traceability` table and the
   requirement-to-verification map with verification artifacts and evidence location. A
   requirement is not *verified* because code was merged or a schematic was drawn; it is
   verified when linked evidence meets the stated criteria.
7. **Change safely.** Requirements and accepted ADRs are not rewritten silently. New
   evidence can produce a revised requirement (version/change-log update) or a new ADR that
   supersedes the old one. Keep retired IDs and decisions in history. Do not reuse IDs.

### Status vocabulary

The upstream repo contains both the Status-transition flows in `00_ReadMe.md` and status
labels in the templates. The standard follows them as written rather than inventing a new
scheme:

| Artifact | Template status / lifecycle |
|---|---|
| **SRS Section** | `Collecting proposals` → `Under review` → `Ready for ADR` → `Decided` (README flow); section header status examples in the template are `drafting` / `review` / `final`; existing sections also use `Proposed` / `Accepted` / `Revised`. |
| **Option** | Header: `Proposed \| Favored \| In Review \| Approved \| Deprecated`; README flow: Draft → Under comparison → Candidate decision → Retired. |
| **ADR** | `Proposed \| Accepted \| Superseded \| Deprecated \| Rejected`. |
| **Requirement verification** | Tracked in the section verification map / traceability (`planned`, verified, failed, waived). |
| **General docs (`docs/development/`, etc.)** | Optional minimal front matter from upstream: `owner`, `status`, `last_reviewed`, `related_tickets` (e.g. `status: active`, `status: reference-notes`). |

See the [Alignment document](../../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) for the upstream
inconsistencies this surfaces and how the standard treats them during cleanup.

## Profiles

| | **Full (AgOpenGPS-Nexus standard)** | **Compact (org extension)** |
|---|---|---|
| Shape | Upstream workspace: `00_ReadMe.md`, `01_Project_Charter.md`, `02_System_Slices.md`, `sections/<NX_Domain>/…`, `references/`, `appendices/` | One `SRS.md` with inline metadata and requirement/verification/decision sections |
| Best for | Platform/multi-domain product, long-lived program, safety-relevant system | A board, firmware module, library, single subsystem or early project |
| Metadata | Inline header block per upstream templates (no YAML in SRS docs) | Same inline style |
| Requirement tables | Canonical upstream columns | Same canonical upstream columns |
| Traceability | Section `[X.16] Traceability` (+ optional `00_ReadMe` roll-up) | Inline traceability/conformance summary |
| Decisions | ADR files alongside sections | Short option/decision section or linked ADRs |
| Change log | Section/option/ADR `Date \| Summary \| Author \| PR / Issue` | Same |

A compact SRS can graduate to full later. Keep IDs stable and do not renumber during
graduation.

## Working rules

1. **Requirements before solutions.** Capture what must be true before debating how to build
   it. If a constraint forces a solution (a mandated component, interface or standard), say
   so explicitly in the requirement or its source.
2. **One requirement, one verifiable idea.** One behavior, actor, condition and metric.
   Split compound requirements where practical (upstream template clarity checklist).
3. **Measure it or it is not a requirement.** Replace "fast", "robust", "adequate",
   "support", "handle" and "user-friendly" with measurable thresholds, conditions and
   tolerances. If a number is not known yet, mark it TBD and record an open question instead
   of inventing one.
4. **Trace it or it is not complete.** Every requirement names verification/metrics and
   links to evidence. In the full profile it appears in the section's traceability table.
5. **Evidence over assertion.** "Verified" means the named evidence exists and meets the
   threshold. "Implemented" is not "verified"; "tested" is not "passed"; "per the datasheet"
   is not "measured on hardware".
6. **Decisions belong in ADRs.** Record why a direction was chosen, alternatives rejected,
   consequences and follow-up actions. Do not bury decisions in chat, commit messages or PR
   discussion.
7. **Say what is not supported.** Unsupported requirements, compromises, cost overruns and
   unresolved risks are recorded explicitly. Never silently omit a requirement or represent
   a proposed capability as verified.
8. **Keep history.** IDs, decisions and versions are append-only in spirit: supersede,
   deprecate or waive; never recycle an ID or quietly delete a requirement.
9. **Respect the baseline.** When changing an existing board, product or protocol, audit
   what exists and explicitly classify functions as preserve, replace or remove before
   deleting anything.
10. **Write for the next contributor.** Define terms, link references, include rationale
    and make the document navigable without needing the author in the room.

## Hardware and embedded systems

Software SRS habits still apply, but hardware brings irreversible costs, safety obligations,
measurements and sourcing snapshots. The [Hardware Addendum](hardware-addendum.md) is an org
extension for boards, electronics, embedded firmware and manufacturing requirements; it uses
the same upstream template conventions.

## Review and change control

- The [Review Checklist](review-checklist.md) is the minimum review pass for any SRS section
  or ADR.
- Default org review levels (`L0`–`L4`) and evidence expectations live in
  [`contributors/README.md`](../../contributors/README.md); upstream's project-specific
  task/quality-gate workflow is adapted as [`templates/contributor/AGENTS.md`](../../templates/contributor/AGENTS.md).
- The [validator](../../scripts/validate_srs.py) checks the mechanical rules (requirement
  tables/IDs, unique IDs, traceability, change logs, relative links, table shapes). It
  cannot check whether a requirement is wise or testable; humans do that.
- Use the [templates](../../templates/srs/) as the starting point. They are the upstream
  templates; remove sections that do not apply and say why in the change log if material was
  intentionally excluded.

## Next reading

- [SRS Standard — rules and schemas](standard.md)
- [Hardware Addendum](hardware-addendum.md)
- [Review Checklist](review-checklist.md)
- [Alignment with AgOpenGPS-Nexus](../../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md)
- [Templates](../../templates/srs/)
- [Adoption Guide](../../docs/ADOPTION.md)
- [Provenance](../../docs/PROVENANCE.md)
