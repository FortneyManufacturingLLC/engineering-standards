---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Markdown Style Guide
version: 0.1.1
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-26
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Readability and styling conventions for Fortney engineering docs and SRS artifacts.
---

# Markdown Style Guide

Readable docs are part of the engineering, not decoration. These conventions apply to
Fortney docs and SRS artifacts; the verbatim upstream templates (`03`–`05`) keep their
upstream formatting.

## 1. Front-load the document

- Start with a short purpose and the information needed to use or review the document.
  Add a status summary, table or navigation only when it helps the reader act.
- For docs over ~150 lines, add a short **On this page** list or rely on generated indexes
  (`srs-index.md`). Prefer generated indexes so headings and links cannot drift.
- Link related material where the reader needs it. Avoid duplicating surrounding headings,
  counts or labels as decorative summaries.

## 2. Callout vocabulary

Use plain blockquotes with a bold label so they render everywhere (GitHub alerts are
GitHub-only):

```markdown
> **Rule:** ...
> **Why:** ...
> **Example:** ...
> **Anti-pattern:** ...
> **Decision:** ...
> **Note:** ...
```

Use callouts for the one thing a reader must not miss; don't turn every paragraph into a
callout.

## 3. Tables

- Prefer several small tables over one giant table: keep to ~4–6 columns and short cells.
- Put long rationale/evidence below the table or link to an artifact.
- Use consistent column order and header casing; escape literal pipes with `\|`.
- Use tables for comparisons, status matrices and good/weak examples; use bullets for
  sequential steps.

## 4. Show, don't just tell

Pair rules with a **weak → better** example:

| Weak | Better |
|---|---|
| Output is fast. | Output reaches steady state within 10 ms of enable at 25 °C. |
| Support CAN. | The controller provides one CAN FD interface on pins 29/30 at 1 Mbit/s. |

## 5. Diagrams and collapsibles

- Use small Mermaid diagrams where relationships are the message (requirement → option →
  ADR → evidence; status flow; hardware blocks). Add a one-line text summary below.
- Use `<details><summary>…</summary>` for long appendices/audit logs on GitHub. Never hide
  normative requirements or safety rules inside a collapsible.

## 6. Decision cards

For new ADRs (optional org extension; upstream `05_ADR_Template.md` stays verbatim), prepend
a compact card so readers get the decision in seconds:

| Status | Date | Owner | Supersedes | Affected requirements | Review trigger |
|---|---|---|---|---|---|
| Accepted | YYYY-MM-DD | [owner] | — | `R-…` | [trigger] |

## 7. Typography and links

- Sentence-case headings; one H1; H2 for major sections; avoid deep heading nesting.
- Use code spans for IDs, paths, commands and filenames (`R-OS-000`, `docs/srs.md`).
- Use `→` for flows, `—` sparingly; keep units and number formatting consistent.
- Use descriptive link text (not "here"); link-check in CI.
- Prefer portable Markdown over raw HTML except targeted collapsibles; check GitHub
  light/dark rendering.
- Keep line wrapping consistent (~90–100 chars) for readable diffs.

## 8. Generated content

Generated reports identify their authoritative source and regeneration workflow. Keep
commands in the report or an adjacent linked workflow. CI checks generated artifacts for
drift. Edit the source SRS, model, evidence or coverage plan, then regenerate. Machine-readable
formats retain their schema and source identities without prose fields added for decoration.

## 9. Checklists

Use `- [ ]` task lists for author pre-flight and reviewer checklists; split "author" and
"reviewer" sections so each reader knows what to do.

## 10. Avoid

- Walls of text with no headings or tables.
- Decorative emoji/icon noise in normative docs; use clear labels instead.
- Hand-maintained indexes that drift from the files.
- Hiding normative content in collapsibles or external links.
- Restyling verbatim upstream templates without updating the manifest/alignment doc.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-26 | Tightened reader-focused summaries and aligned generated-content guidance with source-driven report workflows. | Codex for Fortney Manufacturing | |
| 2026-12-24 | Initial Markdown style guide: at-a-glance, callouts, tables, examples, diagrams, decision cards, typography, generated content. | Jon Fortney | |
