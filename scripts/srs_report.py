#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Generate SRS reports from canonical requirement tables.

Outputs (all deterministic; suitable for --check in CI):
  --manifest-out   machine-readable JSON manifest of requirements/sections/ADRs/options
  --health-out     Markdown SRS health report (counts, coverage, gaps)
  --evidence-out   Markdown verification evidence & waiver register (preserves existing rows)
  --index-out      Markdown section/requirement index
  --impact-out     Markdown change-impact report vs --base-ref (git ref)

Usage:
  python scripts/srs_report.py --profile compact docs/srs.md docs/srs-wake-power.md \
      --manifest-out docs/srs-manifest.json --health-out docs/srs-health.md \
      --evidence-out docs/srs-evidence.md --index-out docs/srs-index.md
  python scripts/srs_report.py --profile compact docs/srs.md docs/srs-wake-power.md \
      --impact-out docs/srs-impact.md --base-ref HEAD~1
  python scripts/srs_report.py --profile compact docs/srs.md docs/srs-wake-power.md \
      --manifest-out docs/srs-manifest.json --health-out docs/srs-health.md \
      --evidence-out docs/srs-evidence.md --index-out docs/srs-index.md --check
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from validate_srs import (
    CANON_REQ_HEADER,
    OPTION_NAME_RE,
    REQ_ID_RE,
    STATUS_RES,
    compute_fence_mask,
    file_should_skip,
    is_requirement_like,
    parse_tables,
    strip_req_id,
)


@dataclass
class Requirement:
    id: str
    priority: str
    category: str
    summary: str
    source: str
    verification: str
    section: str
    file: str
    line: int


@dataclass
class Artifact:
    id: str
    title: str
    status: str
    file: str


def read_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("\ufeff"):
        text = text.lstrip("\ufeff")
    return text


def first_h1(lines: Sequence[str], mask: Sequence[bool]) -> Optional[str]:
    for idx, line in enumerate(lines):
        if mask[idx]:
            continue
        if line.startswith("# "):
            return line[2:].strip()
    return None


def nearest_h2(lines: Sequence[str], mask: Sequence[bool], before_line: int) -> Optional[str]:
    found = None
    for idx in range(0, min(before_line - 1, len(lines))):
        if mask[idx]:
            continue
        if lines[idx].startswith("### "):
            found = lines[idx][4:].strip()
        elif lines[idx].startswith("## "):
            found = lines[idx][3:].strip()
    return found


def parse_requirements(
    text: str, file_label: str, profile: str, prefer_h1: bool = False
) -> List[Requirement]:
    lines = text.splitlines()
    mask = compute_fence_mask(lines)
    tables = parse_tables(lines, mask)
    h1 = first_h1(lines, mask)
    reqs: List[Requirement] = []
    for table in tables:
        if not is_requirement_like(table.header):
            continue
        if tuple(table.header) != CANON_REQ_HEADER:
            continue
        if prefer_h1 and h1:
            section = h1
        else:
            section = nearest_h2(lines, mask, table.start_line) or h1 or file_label
        for line_no, row in table.rows:
            if len(row) != len(table.header):
                continue
            rid = strip_req_id(row[0])
            if not REQ_ID_RE.match(rid):
                continue
            reqs.append(
                Requirement(
                    id=rid,
                    priority=re.sub(r"\s+", " ", row[1].strip().strip("`").strip("*").upper()),
                    category=row[2].strip().strip("`"),
                    summary=row[3].strip().strip("`"),
                    source=row[4].strip().strip("`"),
                    verification=row[5].strip().strip("`"),
                    section=section,
                    file=file_label,
                    line=line_no,
                )
            )
    return reqs


def parse_artifacts(root: Path, profile: str) -> Tuple[List[Artifact], List[Artifact]]:
    adrs: List[Artifact] = []
    options: List[Artifact] = []
    if profile != "full" or not root.is_dir():
        return adrs, options
    for path in sorted(root.rglob("*.md")):
        if file_should_skip(path, root):
            continue
        try:
            parts = path.relative_to(root).parts
        except ValueError:
            continue
        if not parts or parts[0] != "sections":
            continue
        text = read_text(path)
        lines = text.splitlines()
        mask = compute_fence_mask(lines)
        title = first_h1(lines, mask) or path.stem
        status = ""
        for pattern in STATUS_RES:
            match = pattern.search(text)
            if match and match.group(1).strip():
                status = match.group(1).strip()
                break
        rel = str(path.relative_to(root)).replace("\\", "/")
        if re.search(r"ADR-", path.name, re.IGNORECASE):
            m = re.search(r"(\d+-ADR-\d+)", path.name, re.IGNORECASE)
            aid = m.group(1) if m else path.stem
            adrs.append(Artifact(id=aid, title=title, status=status, file=rel))
        elif OPTION_NAME_RE.search(path.stem):
            m = re.search(r"(\d+-O\d+)", path.stem, re.IGNORECASE)
            oid = m.group(1) if m else path.stem
            options.append(Artifact(id=oid, title=title, status=status, file=rel))
    return adrs, options


def load_existing_evidence(path: Optional[Path]) -> Dict[str, Dict[str, str]]:
    """Read an existing evidence register so manual evidence/status/waiver survive regeneration."""
    if path is None or not path.is_file():
        return {}
    text = read_text(path)
    lines = text.splitlines()
    mask = compute_fence_mask(lines)
    tables = parse_tables(lines, mask)
    result: Dict[str, Dict[str, str]] = {}
    for table in tables:
        h = table.header
        if "requirement id" not in h or "evidence" not in h or "status" not in h:
            continue
        idx = {name: h.index(name) for name in ("requirement id", "evidence", "status", "waiver") if name in h}
        for _, row in table.rows:
            if len(row) != len(h):
                continue
            rid = strip_req_id(row[idx["requirement id"]])
            if not REQ_ID_RE.match(rid):
                continue
            result[rid] = {
                "evidence": row[idx["evidence"]].strip(),
                "status": row[idx["status"]].strip().strip("`").lower(),
                "waiver": row[idx["waiver"]].strip() if "waiver" in idx else "—",
            }
    return result


def rel_link(from_path: Path, to_path: Path) -> str:
    rel = os.path.relpath(to_path, from_path.parent)
    return rel.replace("\\", "/")


def md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def build_manifest(
    profile: str,
    source_label: str,
    reqs: Sequence[Requirement],
    adrs: Sequence[Artifact],
    options: Sequence[Artifact],
    evidence: Dict[str, Dict[str, str]],
) -> Dict:
    by_priority = Counter(r.priority for r in reqs)
    by_category = Counter(r.category for r in reqs)
    by_status = Counter(evidence.get(r.id, {}).get("status", "planned") for r in reqs)
    sections: "OrderedDict[Tuple[str, str], List[str]]" = OrderedDict()
    for r in reqs:
        sections.setdefault((r.file, r.section), []).append(r.id)
    return {
        "schema": "fortney-srs-manifest/v1",
        "generated_by": "engineering-standards/scripts/srs_report.py",
        "profile": profile,
        "source": source_label.replace("\\", "/"),
        "summary": {
            "total_requirements": len(reqs),
            "by_priority": dict(sorted(by_priority.items())),
            "by_category": dict(sorted(by_category.items())),
            "by_status": dict(sorted(by_status.items())),
        },
        "sections": [
            {
                "file": file,
                "title": title,
                "requirement_count": len(ids),
                "requirement_ids": ids,
            }
            for (file, title), ids in sections.items()
        ],
        "requirements": [
            {
                **asdict(r),
                "evidence_status": evidence.get(r.id, {}).get("status", "planned"),
                "evidence": evidence.get(r.id, {}).get("evidence", "TBD"),
                "waiver": evidence.get(r.id, {}).get("waiver", "—"),
            }
            for r in reqs
        ],
        "adrs": [asdict(a) for a in adrs],
        "options": [asdict(o) for o in options],
    }


def build_health(
    profile: str,
    source_label: str,
    reqs: Sequence[Requirement],
    adrs: Sequence[Artifact],
    options: Sequence[Artifact],
    evidence: Dict[str, Dict[str, str]],
    out_path: Path,
    evidence_path: Optional[Path],
    manifest_path: Optional[Path],
    index_path: Optional[Path],
) -> str:
    by_priority = Counter(r.priority for r in reqs)
    by_status = Counter(evidence.get(r.id, {}).get("status", "planned") for r in reqs)
    sections: "OrderedDict[Tuple[str, str], List[Requirement]]" = OrderedDict()
    for r in reqs:
        sections.setdefault((r.file, r.section), []).append(r)
    tbd_ids = [
        r.id
        for r in reqs
        if "TBD" in (r.summary + " " + r.source + " " + r.verification).upper()
    ]
    lines: List[str] = []
    lines.append("# SRS Health Report")
    lines.append("")
    lines.append("<!-- GENERATED FILE - do not edit by hand. Regenerate with scripts/srs_report.py. -->")
    lines.append("")
    lines.append(f"**Source:** `{source_label}` ({profile} profile)")
    lines.append("")
    lines.append("## At a glance")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|---|---|")
    lines.append(f"| Requirements | {len(reqs)} |")
    lines.append(f"| Sections | {len(sections)} |")
    lines.append(f"| ADRs | {len(adrs)} |")
    lines.append(f"| Options | {len(options)} |")
    lines.append(f"| Verified | {by_status.get('verified', 0)} |")
    lines.append(f"| Planned | {by_status.get('planned', 0)} |")
    lines.append(f"| Failed | {by_status.get('failed', 0)} |")
    lines.append(f"| Waived | {by_status.get('waived', 0)} |")
    lines.append(f"| Requirements mentioning TBD | {len(tbd_ids)} |")
    lines.append("")
    lines.append("## Requirements by priority")
    lines.append("")
    lines.append("| Priority | Count |")
    lines.append("|---|---|")
    for key in ("MUST", "MUST NOT", "SHOULD", "SHOULD NOT", "MAY"):
        if by_priority.get(key):
            lines.append(f"| {key} | {by_priority[key]} |")
    lines.append("")
    lines.append("## Requirements by section")
    lines.append("")
    lines.append("| Document | Section | Total | MUST | SHOULD | MAY | Planned | Verified | Failed | Waived |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for (file, title), items in sections.items():
        p = Counter(r.priority for r in items)
        s = Counter(evidence.get(r.id, {}).get("status", "planned") for r in items)
        lines.append(
            f"| {md_escape(file)} | {md_escape(title)} | {len(items)} | {p.get('MUST', 0) + p.get('MUST NOT', 0)} | "
            f"{p.get('SHOULD', 0) + p.get('SHOULD NOT', 0)} | {p.get('MAY', 0)} | "
            f"{s.get('planned', 0)} | {s.get('verified', 0)} | {s.get('failed', 0)} | {s.get('waived', 0)} |"
        )
    lines.append("")
    lines.append("## Verification and evidence")
    lines.append("")
    lines.append(
        "Evidence status is tracked in the evidence register. A requirement is only `verified` "
        "when concrete evidence is linked; `planned`/`TBD` rows are open work."
    )
    lines.append("")
    if evidence_path is not None:
        lines.append(f"- [Verification evidence & waiver register]({rel_link(out_path, evidence_path)})")
    if manifest_path is not None:
        lines.append(f"- [Machine-readable manifest]({rel_link(out_path, manifest_path)})")
    if index_path is not None:
        lines.append(f"- [Section index]({rel_link(out_path, index_path)})")
    lines.append("")
    if tbd_ids:
        lines.append("### Requirements mentioning TBD")
        lines.append("")
        lines.append(", ".join(f"`{rid}`" for rid in tbd_ids))
        lines.append("")
    if adrs or options:
        lines.append("## Decisions and options")
        lines.append("")
        if adrs:
            lines.append("| ADR | Status | Title |")
            lines.append("|---|---|---|")
            for a in adrs:
                lines.append(f"| {a.id} | {md_escape(a.status or '—')} | {md_escape(a.title)} |")
            lines.append("")
        if options:
            lines.append("| Option | Status | Title |")
            lines.append("|---|---|---|")
            for o in options:
                lines.append(f"| {o.id} | {md_escape(o.status or '—')} | {md_escape(o.title)} |")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_evidence(
    reqs: Sequence[Requirement],
    evidence: Dict[str, Dict[str, str]],
    source_label: str,
) -> str:
    lines = [
        "# SRS Verification Evidence & Waivers",
        "",
        "<!-- GENERATED FILE - do not edit by hand. Regenerate with scripts/srs_report.py. -->",
        "",
        f"**Source:** `{source_label}`",
        "",
        "> **Rule:** A requirement is `verified` only when concrete evidence is linked. "
        "`planned`/`TBD` rows are open work; `waived` rows need a reason and approver.",
        "",
        "| Requirement ID | Priority | Verification | Evidence | Status | Waiver |",
        "|---|---|---|---|---|---|",
    ]
    for r in reqs:
        ev = evidence.get(r.id, {})
        status = ev.get("status", "planned") or "planned"
        lines.append(
            f"| `{r.id}` | {r.priority} | {md_escape(r.verification)} | "
            f"{md_escape(ev.get('evidence', 'TBD'))} | {status} | {md_escape(ev.get('waiver', '—'))} |"
        )
    return "\n".join(lines) + "\n"


def build_index(
    reqs: Sequence[Requirement],
    adrs: Sequence[Artifact],
    options: Sequence[Artifact],
    source_label: str,
) -> str:
    sections: "OrderedDict[Tuple[str, str], List[str]]" = OrderedDict()
    for r in reqs:
        sections.setdefault((r.file, r.section), []).append(r.id)
    lines = [
        "# SRS Index",
        "",
        "<!-- GENERATED FILE - do not edit by hand. Regenerate with scripts/srs_report.py. -->",
        "",
        f"**Source:** `{source_label}`",
        "",
        "## Sections",
        "",
        "| Document | Section | Requirements | Requirement IDs |",
        "|---|---|---:|---|",
    ]
    for (file, title), ids in sections.items():
        lines.append(
            f"| {md_escape(file)} | {md_escape(title)} | {len(ids)} | "
            f"{', '.join(f'`{i}`' for i in ids)} |"
        )
    lines.append("")
    if adrs:
        lines += ["## ADRs", "", "| ADR | Status | Title |", "|---|---|---|"]
        for a in adrs:
            lines.append(f"| {a.id} | {md_escape(a.status or '—')} | {md_escape(a.title)} |")
        lines.append("")
    if options:
        lines += ["## Options", "", "| Option | Status | Title |", "|---|---|---|"]
        for o in options:
            lines.append(f"| {o.id} | {md_escape(o.status or '—')} | {md_escape(o.title)} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_impact(
    base_ref: str,
    source_label: str,
    base_reqs: Sequence[Requirement],
    cur_reqs: Sequence[Requirement],
) -> str:
    base = {r.id: r for r in base_reqs}
    cur = {r.id: r for r in cur_reqs}
    added = [cur[i] for i in cur if i not in base]
    removed = [base[i] for i in base if i not in cur]
    changed: List[Tuple[Requirement, Requirement, List[str]]] = []
    for rid in sorted(set(base) & set(cur)):
        b, c = base[rid], cur[rid]
        fields = []
        for field in ("priority", "category", "summary", "source", "verification", "section"):
            if getattr(b, field) != getattr(c, field):
                fields.append(field)
        if fields:
            changed.append((b, c, fields))
    lines = [
        "# SRS Change Impact Report",
        "",
        "<!-- GENERATED FILE - do not edit by hand. Regenerate with scripts/srs_report.py. -->",
        "",
        f"**Source:** `{source_label}`  ",
        f"**Base:** `{base_ref}`",
        "",
        "## Summary",
        "",
        "| Change | Count |",
        "|---|---:|",
        f"| Added | {len(added)} |",
        f"| Changed | {len(changed)} |",
        f"| Removed | {len(removed)} |",
        f"| Unchanged | {len(set(base) & set(cur)) - len(changed)} |",
        "",
    ]
    if added:
        lines += ["## Added requirements", "", "| ID | Priority | Section | Summary |", "|---|---|---|---|"]
        for r in added:
            lines.append(f"| `{r.id}` | {r.priority} | {md_escape(r.section)} | {md_escape(r.summary)} |")
        lines.append("")
    if changed:
        lines += ["## Changed requirements", "", "| ID | Fields changed | Before → After |", "|---|---|---|"]
        for b, c, fields in changed:
            diffs = []
            for f in fields:
                diffs.append(f"{f}: `{getattr(b, f)}` → `{getattr(c, f)}`")
            lines.append(f"| `{c.id}` | {', '.join(fields)} | {'<br>'.join(md_escape(d) for d in diffs)} |")
        lines.append("")
    if removed:
        lines += ["## Removed requirements", "", "| ID | Priority | Section | Summary |", "|---|---|---|---|"]
        for r in removed:
            lines.append(f"| `{r.id}` | {r.priority} | {md_escape(r.section)} | {md_escape(r.summary)} |")
        lines.append("")
    lines += [
        "## Review checklist",
        "",
        "- [ ] Update verification/evidence for added or changed requirements.",
        "- [ ] Update affected ADRs/options/interfaces.",
        "- [ ] Update the change log and traceability.",
        "- [ ] Re-run the SRS validator and report checks.",
        "",
    ]
    return "\n".join(lines)


def git_show(repo_dir: Path, ref: str, rel_path: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo_dir), "show", f"{ref}:{rel_path}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git show {ref}:{rel_path} failed")
    return result.stdout


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "paths",
        nargs="+",
        help="compact SRS file(s) or full SRS workspace directory(ies)",
    )
    parser.add_argument("--profile", choices=("compact", "full"), default=None)
    parser.add_argument("--manifest-out")
    parser.add_argument("--health-out")
    parser.add_argument("--evidence-out")
    parser.add_argument("--index-out")
    parser.add_argument("--impact-out")
    parser.add_argument("--base-ref", help="git ref to compare against for --impact-out")
    parser.add_argument("--check", action="store_true", help="verify outputs are up to date instead of writing")
    args = parser.parse_args(argv)

    targets = [Path(p) for p in args.paths]
    for target in targets:
        if not target.exists():
            print(f"ERROR: path does not exist: {target}", file=sys.stderr)
            return 1
    profile = args.profile or ("compact" if all(t.is_file() for t in targets) else "full")
    source_label = " + ".join(str(t).replace("\\", "/") for t in targets)

    reqs: List[Requirement] = []
    adrs: List[Artifact] = []
    options: List[Artifact] = []
    if profile == "compact":
        for target in targets:
            if target.is_dir():
                files = [p for p in sorted(target.rglob("*.md")) if not file_should_skip(p, target)]
            else:
                files = [target]
            for f in files:
                reqs.extend(parse_requirements(read_text(f), str(f).replace("\\", "/"), profile))
    else:
        for target in targets:
            if not target.is_dir():
                print("ERROR: full profile expects workspace directories", file=sys.stderr)
                return 1
            for f in sorted(target.rglob("*.md")):
                if file_should_skip(f, target):
                    continue
                rel = str(f.relative_to(target)).replace("\\", "/")
                prefer_h1 = rel.startswith("sections/")
                reqs.extend(parse_requirements(read_text(f), rel, profile, prefer_h1=prefer_h1))
            a, o = parse_artifacts(target, profile)
            adrs.extend(a)
            options.extend(o)

    evidence_path = Path(args.evidence_out) if args.evidence_out else None
    existing_evidence = load_existing_evidence(evidence_path)
    outputs: List[Tuple[Path, str]] = []

    if args.manifest_out:
        manifest = build_manifest(profile, source_label, reqs, adrs, options, existing_evidence)
        outputs.append((Path(args.manifest_out), json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"))
    if args.health_out:
        out = Path(args.health_out)
        outputs.append(
            (
                out,
                build_health(
                    profile,
                    source_label,
                    reqs,
                    adrs,
                    options,
                    existing_evidence,
                    out,
                    evidence_path,
                    Path(args.manifest_out) if args.manifest_out else None,
                    Path(args.index_out) if args.index_out else None,
                ),
            )
        )
    if args.evidence_out:
        outputs.append((Path(args.evidence_out), build_evidence(reqs, existing_evidence, source_label)))
    if args.index_out:
        outputs.append((Path(args.index_out), build_index(reqs, adrs, options, source_label)))
    if args.impact_out:
        if not args.base_ref:
            print("ERROR: --impact-out requires --base-ref", file=sys.stderr)
            return 1
        first = targets[0]
        repo_dir = first.parent if first.is_file() else first
        try:
            top = subprocess.run(
                ["git", "-C", str(repo_dir), "rev-parse", "--show-toplevel"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            ).stdout.strip()
            repo_root = Path(top)
        except Exception as exc:  # noqa: BLE001
            print(f"ERROR: cannot locate git repo: {exc}", file=sys.stderr)
            return 1
        base_reqs: List[Requirement] = []
        for target in targets:
            rel = os.path.relpath(target.resolve(), repo_root.resolve()).replace("\\", "/")
            try:
                base_text = git_show(repo_root, args.base_ref, rel)
            except RuntimeError:
                # A newly added SRS document has no base version; treat as empty.
                base_text = ""
            if base_text:
                base_reqs.extend(parse_requirements(base_text, source_label, profile))
        outputs.append((Path(args.impact_out), build_impact(args.base_ref, source_label, base_reqs, reqs)))

    if not outputs:
        print(f"Requirements: {len(reqs)}; ADRs: {len(adrs)}; Options: {len(options)}")
        return 0

    failures = 0
    for out_path, content in outputs:
        if args.check:
            if not out_path.is_file():
                print(f"[error] missing generated file: {out_path}")
                failures += 1
            elif out_path.read_text(encoding="utf-8") != content:
                print(f"[error] generated file is stale: {out_path}")
                failures += 1
            else:
                print(f"[ok] {out_path} is up to date")
        else:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(content, encoding="utf-8", newline="\n")
            print(f"wrote {out_path}")
    if args.check and failures:
        print(f"\nFAILED - {failures} generated file(s) missing or stale; rerun srs_report.py")
        return 1
    if args.check:
        print("\nPASS - generated SRS reports are up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
