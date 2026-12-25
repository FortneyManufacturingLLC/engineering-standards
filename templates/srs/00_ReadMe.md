# [Project Name] SRS

*(Status: Drafting)*

**Authors:** [Authors / Team]
**Last Updated:** YYYY-MM-DD

---

Welcome to the Software Requirements Specification (SRS) workspace for [Project Name].

## What lives here

- **Software Requirements Specification (SRS)** — The living catalogue of _what_ the [Project Name] platform must do. It captures scope, constraints, and success criteria before code is written.
- **Architecture Decision Records (ADRs)** — Lightweight memos that explain _why_ we chose a solution once the community agrees on a direction. Every ADR links back to the requirements and options that shaped the choice.
- **Options, decision matrices, and references** — Supporting material that keeps trade-off discussions grounded in data and traceable from requirement → option → decision.

Think of the SRS as the map and the ADRs as the signposts we install along the route. Reading them together helps newcomers understand the current plan and gives maintainers the context needed to revisit earlier choices.

### Quick start for new readers

1. Skim the [Project charter & vision guardrails](01_Project_Charter.md) to understand the product direction and deliberate omissions.
2. Jump to the [System slices](02_System_Slices.md) index and find the area that matches your question.
3. Open the corresponding section under [`sections/`](sections/) to see requirements (`R-` IDs), open questions (`Q-` IDs), and option stubs (`O-` IDs).
4. Follow links into ADRs when you need the final decision, implementation guardrails, or rollout notes.

Returning contributors can skip straight to sections flagged "Under review" or "Ready for ADR" to catch the latest work-in-progress discussions.

## At a glance

| Item | Summary |
|---|---|
| Status | [Drafting / Under review / Decided] |
| Sections | [N] active sections across [domains] |
| ADRs | [N] accepted / [N] proposed |
| Open items | [Link to open questions/risks or "none"] |
| Generated reports | [health](srs-health.md) · [evidence](srs-evidence.md) · [index](srs-index.md) |

## Revision log

| Date | Summary | Key slices |
|------|---------|------------|
| YYYY-MM-DD | Initial SRS workspace created. | [1X] |

## How this SRS is organized

- **Project charter & vision guardrails** capture what the next release aspires to solve and what is intentionally out-of-scope.
- **System slices** map every focus area (platform, architecture, data, comms, hardware I/O, etc.) to an individual section document under [`sections/`](sections/).
- **Sections** collect requirements and enumerate options. They are intentionally decision-neutral — decisions live in Architecture Decision Records (ADRs).
- **Options** can be expanded in dedicated files using the [`04_Option_Template.md`](04_Option_Template.md) structure when deeper analysis is needed.
- **References** house canonical specs (e.g., protocol baselines, schemas) that new options must remain compatible with unless an ADR says otherwise.
- **ADRs** document finalized decisions. Each ADR references the section(s) and options involved so we preserve traceability.

## Document index

### Core overview

- [Project charter & vision guardrails](01_Project_Charter.md)
- [System slices](02_System_Slices.md)
- [Working notes](NOTES.md)

### Section catalog

#### 1X - [Domain name]

- [[NN] - [Section Title]](sections/1X_[Domain]/[NN]_[Section_Title].md)

#### 2X - [Domain name]

- [[NN] - [Section Title]](sections/2X_[Domain]/[NN]_[Section_Title].md)

#### 3X - [Domain name]

- [[NN] - [Section Title]](sections/3X_[Domain]/[NN]_[Section_Title].md)

#### 4X - [Domain name]

- [[NN] - [Section Title]](sections/4X_[Domain]/[NN]_[Section_Title].md)

#### 5X - [Domain name]

- [[NN] - [Section Title]](sections/5X_[Domain]/[NN]_[Section_Title].md)

#### 6X - [Domain name]

- [[NN] - [Section Title]](sections/6X_[Domain]/[NN]_[Section_Title].md)

#### 7X - [Domain name]

- [[NN] - [Section Title]](sections/7X_[Domain]/[NN]_[Section_Title].md)

#### 8X - [Domain name]

- [[NN] - [Section Title]](sections/8X_[Domain]/[NN]_[Section_Title].md)

#### 9X - [Domain name]

- [[NN] - [Section Title]](sections/9X_[Domain]/[NN]_[Section_Title].md)

### Reference library

- [Reference library overview](references/README.md)

### Option catalog

#### 1X - [Domain name]

- [O-ID — Option title](sections/1X_[Domain]/[NN]-O[#] - [Option Title].md)

### Appendices

- [[Appendix title]](appendices/[Appendix].md)

### References

- [[Reference title]](references/[Reference].md)

### ADR index

- [[NN]-ADR-001 — [Decision Title]](sections/1X_[Domain]/[NN]-ADR-001 - [Decision Title].md)

## Workflow expectations

1. Start discussion in the matching GitHub Discussion for the section.
2. Open PRs to add or refine requirements (R-IDs) and options (O-IDs).
3. Maintainers review for clarity and formatting; contributors stay neutral until an ADR is published.
4. Cluster options into **decision families** (exclusive vs. composable) inside each section before deep evaluation. Document any sequencing (e.g., "pick platform target before UI shell").
5. When a family needs structured comparison, spin up a decision-matrix doc, capture scoring data, and link it from the section. This keeps the section readable while preserving analysis artifacts.
6. Once the community agrees, capture the outcome in an ADR that links back to the relevant section table.

## Status transitions

### Section status flow

- **Collecting proposals**: The default state. Entry criteria: a problem statement exists and at least one requirement is documented. Exit criteria: requirements cover baseline success metrics and open questions are narrowed to decision-ready prompts.
- **Under review**: Maintainers believe the requirement set is complete enough to evaluate options. Exit criteria: decision matrix (if needed) linked, traceability row completed, and blocking dependencies (see system slice index) addressed.
- **Ready for ADR**: Consensus has formed around a preferred option family and draft acceptance criteria exist. Exit criteria: ADR author identified and rollout/validation requirements captured.
- **Decided**: ADR merged. Ongoing tweaks require explicit ADR updates or follow-on requirements.

### Option status flow

- **Draft**: Option is being fleshed out; dependencies and readiness gates may be incomplete.
- **Under comparison**: Option participates in a decision matrix or structured evaluation; entry requires dependency prerequisites to be listed.
- **Candidate decision**: Option is the favored approach pending ADR write-up and validation/rollout checklists.
- **Retired**: Option remains in history but is no longer recommended; note the superseding ADR.

## Conventions

- **IDs**: `R-` for requirements, `O-` for options, `Q-` for open questions, and `ADR-` for decisions.
- **Status labels** in headings track whether a section is collecting proposals, under review, or decided.
- **Borrowables** highlight concrete code or assets from other projects that we can reuse.
- **Linting**: unique IDs, table formatting and link validation can be automated in CI (see the org validator).

## Traceability matrix

_This matrix links every requirement (R-) to the options, references, and eventual ADR homes that will satisfy it. "TBD" ADRs signal where future decisions will land once validation gates are met._

### Section [NN] - [Section Title]

| Requirement | Options / Workstreams | References & tooling | ADR placeholder |
|-------------|----------------------|----------------------|-----------------|
| R-[DOMAIN]-000 | O-[DOMAIN]-0 | [Reference link] | ADR-[DOMAIN]-001 (TBD) |

## Change Log

| Date | Summary | Author | PR / Issue |
|------|---------|--------|------------|
| YYYY-MM-DD | Initial SRS workspace overview. | [Author] | |
