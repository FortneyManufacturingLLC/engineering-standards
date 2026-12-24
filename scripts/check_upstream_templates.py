#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Check copied upstream SRS templates against docs/upstream-templates.json.

Usage:
    python scripts/check_upstream_templates.py [--manifest docs/upstream-templates.json]

Verifies that templates/srs/<name> exists and its SHA-256 matches the pinned upstream
copy. Updating an upstream template requires updating both the file and the manifest
(re-synced from a named upstream commit) plus docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--manifest",
        default="docs/upstream-templates.json",
        help="path to the upstream template manifest (default: docs/upstream-templates.json)",
    )
    args = parser.parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent
    manifest_path = Path(args.manifest)
    if not manifest_path.is_absolute():
        manifest_path = repo_root / manifest_path
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read manifest {manifest_path}: {exc}", file=sys.stderr)
        return 1
    files = manifest.get("files")
    if not isinstance(files, dict) or not files:
        print(f"ERROR: manifest {manifest_path} has no files mapping", file=sys.stderr)
        return 1
    print(
        f"Upstream template check: {manifest.get('upstream_repository')} "
        f"@ {manifest.get('upstream_commit')}"
    )
    errors = 0
    for name, expected in sorted(files.items()):
        template = repo_root / "templates" / "srs" / name
        if not template.is_file():
            print(f"[error] missing copied template: templates/srs/{name}")
            errors += 1
            continue
        actual = sha256(template)
        if actual != expected:
            print(
                f"[error] templates/srs/{name}: hash mismatch\n"
                f"        expected {expected}\n        actual   {actual}"
            )
            errors += 1
        else:
            print(f"[ok] templates/srs/{name} matches pinned upstream")
    if errors:
        print(
            "\nFAILED - update the manifest from a named upstream commit and update "
            "docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md when re-syncing templates."
        )
        return 1
    print("\nPASS - copied templates match the pinned upstream manifest")
    return 0


if __name__ == "__main__":
    sys.exit(main())
