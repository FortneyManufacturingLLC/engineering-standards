<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Contributing to Engineering Standards

Thanks for helping improve the shared standards.

- Normal contributions are pull requests; no contributor agreement or sign-off paperwork is
  needed.
- Read [`contributors/README.md`](contributors/README.md) for roles, review levels, evidence
  expectations, licensing facts and how changes to standards are proposed.
- Read [`docs/ADOPTION.md`](docs/ADOPTION.md) before changing a template or validator rule:
  existing project repos may depend on the current behaviour.
- The SRS standard and templates are based on
  [`FortneyMFG/AgOpenGPS-Nexus`](https://github.com/FortneyMFG/AgOpenGPS-Nexus). Before
  changing an SRS rule or template, update
  [`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) in the
  same PR: state whether the change is upstream-derived verbatim, upstream-derived adapted,
  or an org extension/deviation (and why).
- Keep changes scoped. When you change a rule, update the matching template, example and
  validator together.
- Keep Markdown readable: short sections, descriptive headings, tables for comparisons,
  blockquotes for key rules, fenced blocks for commands and examples. Never restyle or edit
  the verbatim upstream templates (`03`–`05`) without updating the manifest/alignment doc.
- Run the local checks before opening a PR:

  ```bash
  python scripts/validate_srs.py --profile compact examples/compact/SRS.md
  python scripts/validate_srs.py --profile full examples/full
  ```

- For significant changes to the standard, open an issue/discussion first, describe the
  problem and proposed rule, and link the affected templates/examples.
- Security and safety concerns: report privately rather than in a public issue.
- You keep your copyright. By contributing, you agree your contribution may be distributed
  under the license of the area you are changing (CC-BY-SA-4.0 for docs/templates/examples,
  GPL-3.0-only for scripts/workflows).
