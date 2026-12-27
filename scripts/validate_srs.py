#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Validate Fortney Manufacturing SRS artifacts.

Aligned to the upstream FortneyMFG/AgOpenGPS-Nexus SRS workspace conventions
(docs/development/SRS at commit 4ff3d5429f5d68cb213b952ff1def5b2e0d42e76).

Usage:
    python validate_srs.py --profile compact docs/SRS.md
    python validate_srs.py --profile full docs/development/SRS

The validator is intentionally dependency-free (Python 3.9+ standard library only).
It codifies the upstream template as written, not the current drifted state of any
particular repository. Passing the validator does not prove requirements are well written.
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple


REQ_ID_RE = re.compile(r"^R-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{3}$")
SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^#{1,6}\s+")
CHANGE_HEADING_RE = re.compile(r"^#{1,6}\s+.*Change\s*Log\b", re.IGNORECASE)
STATUS_RES = (
    re.compile(r"\*\((?:Option |ADR |Section )?Status:\s*([^)]+)\)\*", re.IGNORECASE),
    re.compile(r"^\s*(?:[-*]\s*)?\*\*Status:\*\*\s*(\S.+)$", re.IGNORECASE | re.MULTILINE),
)
WEAK_WORDS_RE = re.compile(
    r"\b(fast|robust|user[- ]friendly|adequate|appropriate|flexible|efficient|minimal|etc\.?)\b",
    re.IGNORECASE,
)
LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)"
)
OPTION_NAME_RE = re.compile(r"(?:^|[-_ ])O[0-9]+(?:[-_ .]|$)", re.IGNORECASE)

CANON_REQ_HEADER = (
    "id",
    "priority",
    "category",
    "summary",
    "source c ids",
    "key metrics verification",
)
CANON_TRACE_HEADER = (
    "requirement id",
    "related option s",
    "adr s",
    "verification artifact",
    "implementation reference",
)
PRIORITIES = {"MUST", "MUST NOT", "SHOULD", "SHOULD NOT", "MAY"}
SKIP_DIR_NAMES = {"node_modules", "__pycache__", ".git", ".venv", "venv", "samples", "schemas"}
REQUIRED_FULL_FILES = ("00_ReadMe.md", "01_Project_Charter.md", "02_System_Slices.md")


@dataclass
class Issue:
    path: Path
    line: int
    message: str
    severity: str = "error"


@dataclass
class Table:
    start_line: int
    sep_line: int
    raw_header: List[str]
    header: List[str]
    sep_count: int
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
        sep_count = len(split_row(lines[i + 1]))
        rows: List[Tuple[int, List[str]]] = []
        j = i + 2
        while j < count and not mask[j] and lines[j].strip().startswith("|"):
            rows.append((j + 1, split_row(lines[j])))
            j += 1
        tables.append(
            Table(
                start_line=i + 1,
                sep_line=i + 2,
                raw_header=raw_header,
                header=header,
                sep_count=sep_count,
                rows=rows,
            )
        )
        i = j
    return tables


def is_requirement_like(header: Sequence[str]) -> bool:
    return (
        bool(header)
        and header[0] == "id"
        and "priority" in header
        and ("summary" in header or "requirement" in header)
    )


def is_traceability_like(header: Sequence[str]) -> bool:
    if not header:
        return False
    return header[0] in ("requirement id", "req id") and (
        "related option s" in header
        or "verification artifact" in header
        or "implementation reference" in header
    )


def is_change_log_table(header: Sequence[str]) -> bool:
    return "date" in header and "summary" in header and "author" in header


def strip_req_id(cell: str) -> str:
    return cell.strip().strip("`").strip("*").strip().strip("`").strip()


def file_should_skip(path: Path, root: Path) -> bool:
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        parts = path.parts
    for part in parts[:-1]:
        if part in SKIP_DIR_NAMES or part.startswith("."):
            return True
    lower = path.name.lower()
    if lower.endswith("template.md"):
        return True
    if "template" in lower and lower.endswith(".md"):
        return True
    return False


class Validator:
    def __init__(self, target: Path, profile: str) -> None:
        self.target = target
        self.profile = profile
        self.base = target if target.is_dir() else target.parent
        self.issues: List[Issue] = []
        self.requirements: Dict[str, Requirement] = {}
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
        if self.profile == "full":
            if not self.target.is_dir():
                self.add(
                    self.target,
                    0,
                    "full profile expects an SRS workspace directory (docs/development/SRS), not a file",
                )
                return
            for required in REQUIRED_FULL_FILES:
                if not (self.target / required).is_file():
                    self.add(
                        self.target,
                        0,
                        f"full profile requires {required} in the SRS workspace root",
                    )
            if not (self.target / "sections").is_dir():
                self.add(self.target, 0, "full profile requires a sections/ directory")
        self.files = self.discover_files()
        if not self.files:
            self.add(self.target, 0, "no active Markdown files found under path")
            return
        for path in self.files:
            self.validate_file(path)

    def discover_files(self) -> List[Path]:
        if self.target.is_file():
            return [] if file_should_skip(self.target, self.target.parent) else [self.target]
        result: List[Path] = []
        for path in sorted(self.target.rglob("*.md")):
            if file_should_skip(path, self.target):
                continue
            result.append(path)
        return result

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
        tables = parse_tables(lines, mask)
        self.validate_table_shapes(path, tables)
        self.validate_links(path, lines, mask)

        requirement_tables = [t for t in tables if is_requirement_like(t.header)]
        defined_here = self.validate_requirement_tables(path, requirement_tables)
        self.validate_traceability_tables(path, tables, requirement_tables, defined_here)

        doc_kind = self.classify_document(path)
        if doc_kind in ("section", "adr", "option", "compact"):
            self.validate_status(path, text)
            self.validate_changelog(path, lines, mask, tables)

    def classify_document(self, path: Path) -> str:
        if self.profile == "compact":
            return "compact"
        try:
            parts = path.relative_to(self.target).parts
        except ValueError:
            return "other"
        if not parts or parts[0] != "sections":
            return "other"
        name = path.name
        if re.search(r"ADR-", name, re.IGNORECASE):
            return "adr"
        if OPTION_NAME_RE.search(path.stem):
            return "option"
        return "section"

    def validate_status(self, path: Path, text: str) -> None:
        found = False
        for pattern in STATUS_RES:
            match = pattern.search(text)
            if match and match.group(1).strip():
                found = True
                break
        if not found:
            self.add(path, 1, "missing inline Status line (e.g. *(Status: Proposed)* or - **Status:** Accepted)")

    def validate_changelog(
        self,
        path: Path,
        lines: Sequence[str],
        mask: Sequence[bool],
        tables: Sequence[Table],
    ) -> None:
        heading_idx = None
        for idx, line in enumerate(lines):
            if mask[idx]:
                continue
            if CHANGE_HEADING_RE.match(line.strip()):
                heading_idx = idx + 1  # 1-based line number
                break
        if heading_idx is None:
            self.add(
                path,
                1,
                "missing change-log heading (e.g. ## Section Change Log or ## Change Log)",
            )
            return
        # Find the first table after the heading before the next heading.
        next_heading: Optional[int] = None
        for idx in range(heading_idx + 1, len(lines)):
            if mask[idx]:
                continue
            if HEADING_RE.match(lines[idx].strip()):
                next_heading = idx + 1
                break
        candidates = [
            t
            for t in tables
            if t.start_line > heading_idx
            and (next_heading is None or t.start_line < next_heading)
        ]
        if not candidates:
            self.add(path, heading_idx, "change-log heading has no table beneath it")
            return
        table = candidates[0]
        if not is_change_log_table(table.header):
            self.add(
                path,
                table.start_line,
                "change-log table must include Date, Summary and Author columns "
                "(e.g. | Date | Summary | Author | PR / Issue |)",
            )
            return
        if "pr issue" not in table.header:
            self.add(
                path,
                table.start_line,
                "change-log table is missing the PR / Issue column",
                severity="warning",
            )
        if not table.rows:
            self.add(path, table.start_line, "change-log table has no rows")

    def validate_table_shapes(self, path: Path, tables: Sequence[Table]) -> None:
        for table in tables:
            expected = len(table.raw_header)
            if table.sep_count != expected:
                self.add(
                    path,
                    table.sep_line,
                    f"table separator has {table.sep_count} columns; header has {expected}",
                )
            for line_no, row in table.rows:
                if len(row) != expected:
                    self.add(
                        path,
                        line_no,
                        f"table row has {len(row)} columns; header has {expected}",
                    )

    def validate_requirement_tables(self, path: Path, tables: Sequence[Table]) -> Set[str]:
        defined: Set[str] = set()
        for table in tables:
            header = table.header
            if tuple(header) != CANON_REQ_HEADER:
                self.add(
                    path,
                    table.start_line,
                    "requirement table header does not match the canonical SRS template: "
                    "expected ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification",
                )
            canonical = tuple(header) == CANON_REQ_HEADER
            for line_no, row in table.rows:
                if not row:
                    continue
                rid = strip_req_id(row[0])
                if not rid or rid.startswith("[") or "<" in rid:
                    continue
                if not REQ_ID_RE.match(rid):
                    self.add(
                        path,
                        line_no,
                        f"requirement ID '{rid}' does not match R-<SECTION/DOMAIN>-<NNN> (three digits)",
                    )
                    continue
                defined.add(rid)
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
                if not canonical or len(row) != len(header):
                    continue
                priority = re.sub(r"\s+", " ", row[1].strip().strip("`").strip("*").upper())
                if priority not in PRIORITIES:
                    self.add(
                        path,
                        line_no,
                        f"{rid}: priority '{row[1]}' must be one of "
                        + ", ".join(sorted(PRIORITIES)),
                    )
                for label, idx in (
                    ("Category", 2),
                    ("Summary", 3),
                    ("Source / C-IDs", 4),
                    ("Key Metrics / Verification", 5),
                ):
                    if not row[idx].strip().strip("`"):
                        self.add(path, line_no, f"{rid}: {label} must not be empty")
                summary = row[3].strip().strip("`")
                weak = WEAK_WORDS_RE.search(summary)
                if weak:
                    self.add(
                        path,
                        line_no,
                        f"{rid}: weak word '{weak.group(0)}' in Summary — quantify or define it",
                        severity="warning",
                    )
                modal_types = set()
                for modal in re.finditer(
                    r"\b(MUST\s+NOT|SHALL\s+NOT|SHOULD\s+NOT|MUST|SHALL|SHOULD|MAY)\b",
                    summary,
                    re.IGNORECASE,
                ):
                    word = re.sub(r"\s+", " ", modal.group(1).upper())
                    if word in ("MUST NOT", "SHALL NOT"):
                        modal_types.add("MUST")
                    elif word == "SHOULD NOT":
                        modal_types.add("SHOULD")
                    elif word in ("MUST", "SHALL"):
                        modal_types.add("MUST")
                    elif word == "SHOULD":
                        modal_types.add("SHOULD")
                    else:
                        modal_types.add("MAY")
                if len(modal_types) > 1:
                    self.add(
                        path,
                        line_no,
                        f"{rid}: Summary mixes modal levels ({', '.join(sorted(modal_types))}) — "
                        "consider splitting the requirement or keeping one priority",
                        severity="warning",
                    )
        return defined

    def validate_traceability_tables(
        self,
        path: Path,
        tables: Sequence[Table],
        requirement_tables: Sequence[Table],
        defined_here: Set[str],
    ) -> None:
        trace_tables = [t for t in tables if is_traceability_like(t.header)]
        if self.profile == "full" and requirement_tables:
            if not trace_tables:
                self.add(
                    path,
                    requirement_tables[0].start_line,
                    "section defines requirements but has no [X.16] Traceability table "
                    "(Requirement ID | Related Option(s) | ADR(s) | Verification Artifact | Implementation Reference)",
                )
                return
            canonical_traces = [t for t in trace_tables if tuple(t.header) == CANON_TRACE_HEADER]
            if not canonical_traces:
                self.add(
                    path,
                    trace_tables[0].start_line,
                    "traceability table header does not match the canonical SRS template: "
                    "expected Requirement ID | Related Option(s) | ADR(s) | Verification Artifact | Implementation Reference",
                )
                return
            trace_ids: Set[str] = set()
            for table in canonical_traces:
                for line_no, row in table.rows:
                    if not row:
                        continue
                    rid = strip_req_id(row[0])
                    if REQ_ID_RE.match(rid):
                        trace_ids.add(rid)
            missing = sorted(defined_here - trace_ids)
            if missing:
                self.add(
                    path,
                    canonical_traces[0].start_line,
                    "traceability table is missing requirement(s) defined in this section: "
                    + ", ".join(missing),
                )
        elif self.profile == "compact":
            for table in trace_tables:
                if tuple(table.header) != CANON_TRACE_HEADER:
                    self.add(
                        path,
                        table.start_line,
                        "traceability table header does not match the canonical SRS template",
                    )

    def validate_links(self, path: Path, lines: Sequence[str], mask: Sequence[bool]) -> None:
        for idx, raw_line in enumerate(lines):
            if mask[idx]:
                continue
            line = re.sub(r"`[^`]*`", "", raw_line)
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1].strip()
                if not target or target.startswith("#"):
                    continue
                lower = target.lower()
                if lower.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                    continue
                if target.startswith("/"):
                    # Root-relative links depend on the repository root; skip here.
                    continue
                if any(token in target for token in ("<", ">", "{", "}")):
                    self.add(
                        path,
                        idx + 1,
                        f"link target looks like an unresolved placeholder: {target}",
                        severity="warning",
                    )
                    continue
                clean = target.split("#", 1)[0]
                if not clean:
                    continue
                clean = urllib.parse.unquote(clean)
                resolved = (path.parent / clean).resolve()
                if not resolved.exists():
                    self.add(path, idx + 1, f"relative link target not found: {target}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Validate a compact or full SRS artifact against the Fortney Manufacturing SRS "
            "standard (based on FortneyMFG/AgOpenGPS-Nexus)."
        )
    )
    parser.add_argument(
        "path",
        help="compact: path to SRS.md (or directory); full: path to the SRS workspace directory",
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
