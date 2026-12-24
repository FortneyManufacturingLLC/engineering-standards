#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Validate Fortney Manufacturing SRS artifacts.

Usage:
    python validate_srs.py --profile compact docs/SRS.md
    python validate_srs.py --profile full docs/development/SRS

The validator is intentionally dependency-free (Python 3.9+ standard library only).
It checks the mechanical rules from standards/srs/standard.md. Passing this validator
does not prove requirements are well written, testable or satisfied; humans still review.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import re
import sys
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


REQ_ID_RE = re.compile(r"^R-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{3}$")
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
CHANGE_RE = re.compile(
    r"^#{2,6}\s+(?:(?:Appendix|Section):?\s+)?(?:[0-9]+(?:\.[0-9]+)*\s+)?Change\s*Log\b",
    re.IGNORECASE,
)
WEAK_WORDS_RE = re.compile(
    r"\b(fast|robust|user[- ]friendly|adequate|appropriate|flexible|efficient|minimal|etc\.?)\b",
    re.IGNORECASE,
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")

REQUIRED_FM = (
    "title",
    "version",
    "status",
    "owner",
    "authors",
    "created",
    "last_reviewed",
    "review_cycle",
    "license",
)
ALLOWED_STATUSES = {
    "draft",
    "proposed",
    "in-review",
    "approved",
    "accepted",
    "favored",
    "superseded",
    "deprecated",
    "rejected",
    "retired",
    "archived",
}
PRIORITIES = {"MUST", "MUST NOT", "SHOULD", "SHOULD NOT", "MAY"}
TRACE_STATUSES = {"planned", "verified", "failed", "waived"}
SKIP_DIR_NAMES = {"templates", "node_modules", "__pycache__", ".git", ".venv", "venv"}


@dataclass
class Issue:
    path: Path
    line: int
    message: str
    severity: str = "error"


@dataclass
class Table:
    start_line: int
    raw_header: List[str]
    header: List[str]
    rows: List[Tuple[int, List[str]]] = field(default_factory=list)


@dataclass
class Requirement:
    rid: str
    path: Path
    line: int


def normalize_header(cell: str) -> str:
    text = cell.strip().strip("`").strip("*").strip()
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def split_row(line: str) -> List[str]:
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", text)]


def compute_fence_mask(lines: Sequence[str]) -> List[bool]:
    mask: List[bool] = []
    in_fence = False
    for line in lines:
        if FENCE_RE.match(line):
            mask.append(True)
            in_fence = not in_fence
        else:
            mask.append(in_fence)
    return mask


def parse_front_matter(text: str) -> Tuple[Optional[Dict[str, str]], int]:
    """Return (front-matter dict, index of first body line).

    The dict only keeps scalar values; a list value is represented by '<list>' so
    required fields can be checked for non-empty presence.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        return None, 0
    data: Dict[str, str] = {}
    current: Optional[str] = None
    for line in lines[1:end]:
        if re.match(r"^\s*-\s+", line):
            if current is not None and not data.get(current):
                data[current] = "<list>"
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            key = match.group(1).strip()
            value = match.group(2).strip()
            if (value.startswith('"') and value.endswith('"')) or (
                value.startswith("'") and value.endswith("'")
            ):
                value = value[1:-1]
            data[key] = value
            current = key
        elif line.strip():
            # A wrapped scalar continuation; keep the key present.
            if current is not None and not data.get(current):
                data[current] = "<value>"
    return data, end + 1


def parse_tables(lines: Sequence[str], mask: Sequence[bool]) -> List[Table]:
    tables: List[Table] = []
    i = 0
    count = len(lines)
    while i < count - 1:
        if mask[i] or mask[i + 1] or "|" not in lines[i]:
            i += 1
            continue
        if not SEP_RE.match(lines[i + 1]):
            i += 1
            continue
        raw_header = split_row(lines[i])
        header = [normalize_header(cell) for cell in raw_header]
        rows: List[Tuple[int, List[str]]] = []
        j = i + 2
        while j < count and not mask[j] and lines[j].strip().startswith("|"):
            rows.append((j + 1, split_row(lines[j])))
            j += 1
        tables.append(Table(start_line=i + 1, raw_header=raw_header, header=header, rows=rows))
        i = j
    return tables


def discover_files(target: Path) -> List[Path]:
    if target.is_file():
        return [target]
    files: List[Path] = []
    for path in sorted(target.rglob("*.md")):
        rel_parts = path.relative_to(target).parts
        if any(
            part in SKIP_DIR_NAMES or part.startswith(".")
            for part in rel_parts[:-1]
        ):
            continue
        files.append(path)
    return files


def is_valid_date(value: str) -> bool:
    if not DATE_RE.match(value):
        return False
    try:
        _dt.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def is_requirement_table(header: Sequence[str]) -> bool:
    return (
        bool(header)
        and header[0] == "id"
        and "requirement" in header
        and ("priority" in header or "level" in header)
    )


def column_index(header: Sequence[str], aliases: Iterable[str], startswith: bool = False) -> Optional[int]:
    for idx, cell in enumerate(header):
        for alias in aliases:
            if cell == alias or (startswith and cell.startswith(alias)):
                return idx
    return None


def traceability_columns(header: Sequence[str]) -> Optional[Dict[str, int]]:
    if not header:
        return None
    id_idx = column_index(header, ("requirement id", "req id"))
    if id_idx is None:
        return None
    ver_idx = column_index(header, ("verification",), startswith=True)
    if ver_idx is None:
        return None
    section_idx = column_index(header, ("section",))
    evidence_idx = column_index(header, ("evidence",), startswith=True)
    status_idx = column_index(header, ("status",))
    adr_idx = column_index(header, ("adr", "adr s"), startswith=True)
    if None in (section_idx, evidence_idx, status_idx, adr_idx):
        return None
    return {
        "id": id_idx,
        "section": int(section_idx),
        "verification": ver_idx,
        "evidence": int(evidence_idx),
        "status": int(status_idx),
        "adr": int(adr_idx),
    }


class Validator:
    def __init__(self, target: Path, profile: str) -> None:
        self.target = target
        self.profile = profile
        self.base = target if target.is_dir() else target.parent
        self.issues: List[Issue] = []
        self.requirements: Dict[str, Requirement] = {}
        self.trace_rows: Dict[str, Tuple[Path, int]] = {}
        self.files: List[Path] = []

    def rel(self, path: Path) -> str:
        try:
            return str(path.resolve().relative_to(self.base.resolve()))
        except ValueError:
            return str(path)

    def add(self, path: Path, line: int, message: str, severity: str = "error") -> None:
        self.issues.append(Issue(path=path, line=line, message=message, severity=severity))

    @property
    def errors(self) -> List[Issue]:
        return [i for i in self.issues if i.severity == "error"]

    @property
    def warnings(self) -> List[Issue]:
        return [i for i in self.issues if i.severity == "warning"]

    def validate(self) -> None:
        if not self.target.exists():
            self.add(self.target, 0, f"path does not exist: {self.target}")
            return
        if self.profile == "full" and self.target.is_file():
            self.add(self.target, 0, "full profile expects an SRS workspace directory, not a single file")
            return
        self.files = discover_files(self.target)
        if not self.files:
            self.add(self.target, 0, "no Markdown files found under path")
            return

        trace_path = self.find_traceability_matrix() if self.profile == "full" else None
        if self.profile == "full" and trace_path is None:
            self.add(
                self.target,
                0,
                "full profile requires TRACEABILITY_MATRIX.md in the SRS workspace",
            )

        for path in self.files:
            self.validate_file(path)

        if self.profile == "full" and trace_path is not None and trace_path.exists():
            self.validate_traceability(trace_path)

    def find_traceability_matrix(self) -> Optional[Path]:
        if not self.target.is_dir():
            return None
        candidates = [
            p for p in self.target.rglob("TRACEABILITY_MATRIX.md") if p.is_file()
        ]
        if len(candidates) > 1:
            self.add(
                self.target,
                0,
                "multiple TRACEABILITY_MATRIX.md files found: "
                + ", ".join(self.rel(p) for p in candidates),
            )
        return candidates[0] if candidates else None

    def validate_file(self, path: Path) -> None:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            self.add(path, 0, f"file is not valid UTF-8: {exc}")
            return
        if text.startswith("\ufeff"):
            text = text.lstrip("\ufeff")
        lines = text.splitlines()
        mask = compute_fence_mask(lines)

        fm, body_start = parse_front_matter(text)
        body_start_line = body_start + 1  # 1-based first body line
        if fm is None:
            self.add(path, 1, "missing or malformed YAML front matter (expected --- ... ---)")
        else:
            self.validate_front_matter(path, fm)

        tables = parse_tables(lines, mask)
        self.validate_table_shapes(path, tables)
        self.validate_changelog(path, lines, mask, tables, body_start)
        self.validate_requirement_tables(path, tables)
        self.validate_links(path, lines, mask, body_start_line)

    def validate_front_matter(self, path: Path, fm: Dict[str, str]) -> None:
        for key in REQUIRED_FM:
            value = fm.get(key, "").strip()
            if not value:
                self.add(path, 1, f"front matter missing required field: {key}")
        version = fm.get("version", "").strip()
        if version and not VERSION_RE.match(version):
            self.add(path, 1, f"front matter version '{version}' is not MAJOR.MINOR.PATCH")
        status = fm.get("status", "").strip().lower()
        if status and status not in ALLOWED_STATUSES:
            self.add(path, 1, f"front matter status '{status}' is not an allowed status")
        for key in ("created", "last_reviewed"):
            value = fm.get(key, "").strip()
            if value and not is_valid_date(value):
                self.add(path, 1, f"front matter {key} '{value}' is not YYYY-MM-DD")

    def validate_table_shapes(self, path: Path, tables: Sequence[Table]) -> None:
        for table in tables:
            expected = len(table.raw_header)
            for line_no, row in table.rows:
                if len(row) != expected:
                    self.add(
                        path,
                        line_no,
                        f"table row has {len(row)} columns; header has {expected}",
                    )

    def validate_changelog(
        self,
        path: Path,
        lines: Sequence[str],
        mask: Sequence[bool],
        tables: Sequence[Table],
        body_start: int,
    ) -> None:
        heading_line = None
        for idx in range(max(body_start - 1, 0), len(lines)):
            if mask[idx]:
                continue
            if CHANGE_RE.match(lines[idx].strip()):
                heading_line = idx + 1
                break
        if heading_line is None:
            self.add(path, 1, "missing Change Log heading (## Change Log or ## Appendix: Change Log)")
            return
        for table in tables:
            if table.start_line <= heading_line:
                continue
            has_version = any(cell == "version" for cell in table.header)
            has_date = any(cell == "date" for cell in table.header)
            if has_version and has_date:
                if not table.rows:
                    self.add(path, table.start_line, "change-log table has no entries")
                return
        self.add(path, heading_line, "missing change-log table with Version and Date columns")

    def validate_requirement_tables(self, path: Path, tables: Sequence[Table]) -> None:
        for table in tables:
            if not is_requirement_table(table.header):
                continue
            header = table.header
            id_idx = column_index(header, ("id",))
            pri_idx = column_index(header, ("priority", "level"))
            cat_idx = column_index(header, ("category",))
            req_idx = column_index(header, ("requirement",))
            src_idx = column_index(header, ("source rationale", "source"))
            ver_idx = column_index(header, ("verification",), startswith=True)
            if src_idx is None:
                src_idx = column_index(header, ("source",), startswith=True)
            missing: List[str] = []
            if id_idx is None:
                missing.append("ID")
            if pri_idx is None:
                missing.append("Priority")
            if cat_idx is None:
                missing.append("Category")
            if req_idx is None:
                missing.append("Requirement")
            if src_idx is None:
                missing.append("Source / Rationale")
            if ver_idx is None:
                missing.append("Verification")
            if missing:
                self.add(
                    path,
                    table.start_line,
                    "requirement table missing required column(s): " + ", ".join(missing),
                )
                continue
            assert id_idx is not None and pri_idx is not None and cat_idx is not None
            assert req_idx is not None and src_idx is not None and ver_idx is not None
            for line_no, row in table.rows:
                if len(row) != len(header):
                    continue
                rid = row[id_idx].strip().strip("`")
                if not REQ_ID_RE.match(rid):
                    self.add(
                        path,
                        line_no,
                        f"requirement ID '{rid}' does not match R-<NS>-<NNN>",
                    )
                    continue
                if rid in self.requirements:
                    previous = self.requirements[rid]
                    self.add(
                        path,
                        line_no,
                        f"duplicate requirement ID {rid} (first defined at "
                        f"{self.rel(previous.path)}:{previous.line})",
                    )
                else:
                    self.requirements[rid] = Requirement(rid=rid, path=path, line=line_no)
                priority = row[pri_idx].strip().strip("*").strip("`").upper()
                priority = re.sub(r"\s+", " ", priority)
                if priority not in PRIORITIES:
                    self.add(
                        path,
                        line_no,
                        f"{rid}: priority '{row[pri_idx]}' must be one of "
                        + ", ".join(sorted(PRIORITIES)),
                    )
                for label, idx in (
                    ("Category", cat_idx),
                    ("Requirement", req_idx),
                    ("Source / Rationale", src_idx),
                    ("Verification", ver_idx),
                ):
                    if not row[idx].strip().strip("`"):
                        self.add(path, line_no, f"{rid}: {label} must not be empty")
                req_text = row[req_idx].strip().strip("`")
                if req_text:
                    weak = WEAK_WORDS_RE.search(req_text)
                    if weak:
                        self.add(
                            path,
                            line_no,
                            f"{rid}: weak word '{weak.group(0)}' — quantify or define it",
                            severity="warning",
                        )
                    for modal in ("MUST", "SHOULD", "MAY"):
                        if re.search(rf"\b{modal}\b", req_text):
                            self.add(
                                path,
                                line_no,
                                f"{rid}: modal word '{modal}' appears in Requirement text; "
                                "put priority in the Priority column only",
                                severity="warning",
                            )

    def validate_links(
        self,
        path: Path,
        lines: Sequence[str],
        mask: Sequence[bool],
        body_start: int,
    ) -> None:
        for idx in range(max(body_start - 1, 0), len(lines)):
            if mask[idx]:
                continue
            line = re.sub(r"`[^`]*`", "", lines[idx])
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if not target or target.startswith("#"):
                    continue
                lower = target.lower()
                if lower.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                    continue
                if target.startswith("/"):
                    # Root-relative links depend on the repo root; skip here.
                    continue
                if any(token in target for token in ("<", ">", "{", "}")):
                    self.add(
                        path,
                        idx + 1,
                        f"link target looks like an unresolved placeholder: {target}",
                        severity="warning",
                    )
                    continue
                clean = target.strip("<>")
                clean = clean.split("#", 1)[0]
                if not clean:
                    continue
                clean = urllib.parse.unquote(clean)
                resolved = (path.parent / clean).resolve()
                if not resolved.exists():
                    self.add(path, idx + 1, f"relative link target not found: {target}")

    def validate_traceability(self, path: Path) -> None:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            self.add(path, 0, f"file is not valid UTF-8: {exc}")
            return
        if text.startswith("\ufeff"):
            text = text.lstrip("\ufeff")
        lines = text.splitlines()
        mask = compute_fence_mask(lines)
        tables = parse_tables(lines, mask)
        trace_table = None
        columns: Optional[Dict[str, int]] = None
        for table in tables:
            candidate = traceability_columns(table.header)
            if candidate is not None:
                trace_table = table
                columns = candidate
                break
        if trace_table is None or columns is None:
            self.add(
                path,
                1,
                "traceability matrix must contain a table with columns: Requirement ID, "
                "Section, Verification, Evidence, Status, ADR",
            )
            return
        for line_no, row in trace_table.rows:
            if len(row) != len(trace_table.header):
                continue
            rid = row[columns["id"]].strip().strip("`")
            if not REQ_ID_RE.match(rid):
                self.add(
                    path,
                    line_no,
                    f"traceability row requirement ID '{rid}' does not match R-<NS>-<NNN>",
                )
                continue
            if rid in self.trace_rows:
                previous_path, previous_line = self.trace_rows[rid]
                self.add(
                    path,
                    line_no,
                    f"duplicate traceability row for {rid} (first at "
                    f"{self.rel(previous_path)}:{previous_line})",
                )
            else:
                self.trace_rows[rid] = (path, line_no)
            if rid not in self.requirements:
                self.add(
                    path,
                    line_no,
                    f"traceability row references unknown requirement ID {rid}",
                )
            status = row[columns["status"]].strip().strip("`").lower()
            if status not in TRACE_STATUSES:
                self.add(
                    path,
                    line_no,
                    f"{rid}: traceability status '{row[columns['status']]}' must be one of "
                    + ", ".join(sorted(TRACE_STATUSES)),
                )
            evidence = row[columns["evidence"]].strip().strip("`")
            if status == "verified" and evidence.lower() in (
                "",
                "-",
                "—",
                "tbd",
                "n/a",
                "na",
            ):
                self.add(
                    path,
                    line_no,
                    f"{rid}: status 'verified' requires concrete non-TBD Evidence",
                )
            for label, key in (
                ("Section", "section"),
                ("Verification", "verification"),
                ("Evidence", "evidence"),
            ):
                if key != "evidence" and not row[columns[key]].strip().strip("`"):
                    self.add(path, line_no, f"{rid}: {label} must not be empty")

        missing = sorted(set(self.requirements) - set(self.trace_rows))
        if missing:
            preview = ", ".join(missing[:10])
            more = f" (+{len(missing) - 10} more)" if len(missing) > 10 else ""
            self.add(
                path,
                1,
                f"traceability matrix is missing {len(missing)} requirement(s): {preview}{more}",
            )



def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate a compact or full SRS artifact against the Fortney Manufacturing SRS standard."
    )
    parser.add_argument(
        "path",
        help="compact: path to SRS.md; full: path to the SRS workspace directory",
    )
    parser.add_argument(
        "--profile",
        choices=("compact", "full"),
        default=None,
        help="validation profile (default: compact for a file, full for a directory)",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    target = Path(args.path)
    profile = args.profile or ("compact" if target.is_file() else "full")
    validator = Validator(target, profile)
    validator.validate()

    print(f"SRS validation - profile: {profile}")
    print(f"Path: {target}")
    print(f"Files checked: {len(validator.files)}")
    print(f"Requirements found: {len(validator.requirements)}")
    if profile == "full":
        print(f"Traceability rows: {len(validator.trace_rows)}")
    print()

    ordered = sorted(
        validator.issues,
        key=lambda issue: (issue.severity != "error", validator.rel(issue.path), issue.line),
    )
    for issue in ordered:
        location = validator.rel(issue.path)
        if issue.line:
            location += f":{issue.line}"
        print(f"[{issue.severity}] {location}: {issue.message}")

    errors = len(validator.errors)
    warnings = len(validator.warnings)
    if errors:
        print(f"\nFAILED - {errors} error(s), {warnings} warning(s)")
        return 1
    print(f"\nPASS - 0 errors, {warnings} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
