---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: What an SRS Is and How It Works
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Orientation to the SRS model, lifecycle and document graph.
---

# What an SRS Is and How It Works

> **One sentence:** A Software/System Requirements Specification (SRS) is the project's
> durable, evidence-backed record of **what must be true**, **how we will know**, and
> **which decisions and evidence justify it**.

The SRS is not a design document, a task list, or a sales pitch. It is the shared contract
that lets hardware, firmware, software, test, documentation and future contributors work on
the same system without relying on memory, chat history or one person's understanding.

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

An SRS workspace has five linked document types. Each has one job.

```mermaid
flowchart LR
  CH[Charter<br/>scope, vision, non-goals] --> SL[System slices<br/>domain map]
  SL --> SEC[Sections<br/>requirements R-]
  SEC --> OPT[Options<br/>O-, evaluations]
  SEC --> REF[References<br/>canonical facts & schemas]
  OPT --> ADR[ADRs<br/>decisions & consequences]
  SEC --> ADR
  SEC --> TRACE[Traceability matrix<br/>requirement → verification → evidence]
  ADR --> TRACE
```

| Document | Question it answers | Normative? | Lives in (full profile) |
|---|---|---|---|
| **Project Charter** | Why does this project exist, for whom, and what is deliberately out of scope? | Guiding; constraints | Project root or `docs/` |
| **SRS Overview** | What is this workspace, how do I navigate it, and where are the indexes? | Informative | `SRS/README.md` |
| **System Slices** | Which domains exist and which section owns each one? | Informative index | `SRS/SYSTEM_SLICES.md` |
| **Section** | What must the system do in this domain, and how is it verified? | **Normative requirements** (`R-` IDs) | `SRS/sections/<section>.md` |
| **Option / evaluation** | What are the credible ways to satisfy the requirements, and what do the trade-offs look like? | Informative until an ADR adopts it | `SRS/options/<section>-O#-<slug>.md` |
| **ADR** | What did we decide, why, what are the consequences, and what does it affect? | Binding decision | `SRS/adr/<section>-ADR-###-<slug>.md` |
| **Reference** | What canonical external/internal facts, schemas or baselines must requirements respect? | Informative/constraint source | `SRS/references/` |
| **Traceability Matrix** | Which requirement is verified how, by what evidence, and under which decision? | Tracking; updated with evidence | `SRS/TRACEABILITY_MATRIX.md` |

A **compact SRS** collapses this into one document: scope/context, requirement tables with
verification, decisions or links, and a change log. See
[Profiles](#two-profiles-one-standard) below.

## Normative vs informative

This distinction is not optional. Readers and tools must be able to tell what is binding.

- **Normative** content states what the system must do or be. In the full profile it lives
  in the requirement tables of each section. Each requirement has an ID, a priority
  (`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`), a category, a source/rationale and a
  verification method.
- **Informative** content explains, motivates, compares or links. Context, legacy
  comparisons, diagrams, option analyses, examples and rationale are informative unless a
  requirement table explicitly makes part of them normative.
- Only an **accepted ADR** changes a decision. An option, a discussion comment, a merged
  implementation PR or a verbal agreement does not silently rewrite requirements. If the
  requirement changes, update the requirement and its change log; if the decision changes,
  write or supersede an ADR.

## How the work flows

1. **Frame it.** Update the Charter or the relevant System Slice if the scope, domain or
   non-goals change. If it is a new domain, add a section stub first.
2. **Collect requirements.** Write the problem statement, context, assumptions and draft
   requirements in the section. Each requirement is small, measurable and has a source or
   rationale. This is the default state: *Collecting proposals*.
3. **Review the requirement set.** Once baseline success metrics exist and open questions
   are narrowed to decision-ready prompts, move the section to *Under review*.
4. **Evaluate options.** List credible alternatives, compare them against the requirements
   with evidence (tests, benchmarks, datasheets, trade-off analysis), and record open
   questions. Do not hide an option because it is inconvenient.
5. **Decide.** When a preferred option and acceptance criteria exist, move to *Ready for
   ADR*, write an ADR, review it, and accept it. The section becomes *Decided*. Record the
   winning option, rejected alternatives and consequences.
6. **Trace and verify.** Update the Traceability Matrix with the verification method,
   evidence location and status. A requirement is not *verified* because code was merged or
   a schematic was drawn; it is verified when linked evidence meets the stated method.
7. **Change safely.** Requirements and accepted ADRs are not rewritten silently. New
   evidence can produce a revised requirement (bump version, change log, re-verify) or a new
   ADR that supersedes the old one. Keep retired IDs and decisions in history. Do not reuse
   IDs.

### Status flows

| Artifact | Flow | Meaning |
|---|---|---|
| **SRS Section** | Collecting proposals → Under review → Ready for ADR → Decided | *Decided* means an ADR is merged; later changes need a new/revised ADR. |
| **Option** | Proposed → Favored → In review → Approved → Retired/Deprecated | Options are exploration; approval only counts through the linked ADR. |
| **ADR** | Proposed → Accepted (or Rejected) → Superseded / Deprecated | Accepted decisions are binding until superseded by another ADR. |
| **Requirement verification** | Planned → Verified / Failed / Waived | Tracked in the Traceability Matrix; a waiver needs a reason and owner. |
| **Controlled document** | Draft → In review → Approved → Superseded / Deprecated / Archived | Front-matter `status`; every non-trivial update bumps `version` and adds a change-log row. |

## Two profiles, one standard

Use the smallest profile that is honest for the project. Start compact if the scope is one
board, subsystem or library; use full when multiple domains, owners or decisions need a
shared graph.

| | **Compact** | **Full workspace** |
|---|---|---|
| Shape | One `SRS.md` (or `docs/SRS.md`) | `docs/development/SRS/` with overview, slices, sections, options, ADRs, references and traceability |
| Best for | A board, firmware module, library, single subsystem, early project | Platform, multi-domain product, safety-related system, long-lived program |
| Requirements | One or more canonical requirement tables | One requirement table per section linked from system slices |
| Verification | `Verification` column in the requirement table | Matrix with evidence and status per requirement; section acceptance notes |
| Decisions | Short decision log/ADR links in the same doc, or separate files if needed | ADRs in `adr/`, one file each |
| Options | Short alternatives table or separate option docs if needed | Option files/evaluations linked from sections |
| Traceability | Built into the requirement table | Dedicated `TRACEABILITY_MATRIX.md`; every requirement must appear |
| Front matter + change log | Required | Required on every controlled document |

A compact SRS can graduate to full later. Keep IDs stable and do not renumber during
graduation.

## Working rules

1. **Requirements before solutions.** Capture what must be true before debating how to build
   it. If a constraint forces a solution (a mandated component, interface or standard), say
   so explicitly in the requirement or its source.
2. **One requirement, one verifiable idea.** One behavior, actor, condition and metric.
   Split compound requirements where practical.
3. **Measure it or it is not a requirement.** Replace "fast", "robust", "adequate",
   "support", "handle" and "user-friendly" with measurable thresholds, conditions and
   tolerances. If a number is not known yet, mark it TBD and record an open question instead
   of inventing one.
4. **Trace it or it is not complete.** Every requirement names a verification method. In the
   full profile it also appears in the Traceability Matrix.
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
measurements and sourcing snapshots. See the
[Hardware Addendum](hardware-addendum.md) for requirements on validation vocabulary,
ratings, protection, safety independence, sourcing claims and baseline audits.

## Review and change control

- The [Review Checklist](review-checklist.md) is the minimum review pass for any SRS section
  or ADR.
- Default review levels (`L0`–`L4`) and evidence expectations live in
  [`contributors/README.md`](../../contributors/README.md).
- The [validator](../../scripts/validate_srs.py) checks the mechanical rules (front matter,
  IDs, table shape, unique IDs, traceability, relative links, change log). It cannot check
  whether a requirement is wise or testable; humans do that.
- Use the [templates](../../templates/srs/) as the starting point, not as a reason to keep
  empty sections. Remove subsections that do not apply and say why in the change log if
  material was intentionally excluded.

## Next reading

- [SRS Standard — rules and schemas](standard.md)
- [Hardware Addendum](hardware-addendum.md)
- [Review Checklist](review-checklist.md)
- [Templates](../../templates/srs/)
- [Adoption Guide](../../docs/ADOPTION.md)
- [Provenance](../../docs/PROVENANCE.md)
