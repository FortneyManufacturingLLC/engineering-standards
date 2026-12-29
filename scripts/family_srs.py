# SPDX-License-Identifier: GPL-3.0-only
"""Inventory-driven family requirements and subject-scoped model reports."""
from __future__ import annotations
import argparse
from dataclasses import asdict
import html
import json
import os
from pathlib import Path
import re
import sys
from family_model import digest, project_path, read_json, resolve_board, unique_index
import srs_report
import validate_srs

def json_text(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"

def load_definitions(root: Path, inventory: dict, reports, validator_module):
    if inventory.get("schema") not in ("engineering-srs-inventory/v1", "ufc-srs-inventory/v1"):
        raise ValueError("Unsupported SRS inventory schema")
    for field in ("artifacts", "boards", "previews"):
        if not isinstance(inventory.get(field), list) or any(not isinstance(item, str) for item in inventory[field]):
            raise ValueError(f"Inventory {field} must be a list of paths")
        for name in inventory[field]:
            project_path(root, name)
    unique_index(inventory["documents"], "path", "inventory document")
    srs_root = project_path(root, inventory.get("srs_root", "docs/SRS"))
    validator = validator_module.Validator(srs_root, "compact")
    requirements = []
    definitions = []
    document_ids = {}
    known_paths = set()
    for document in inventory["documents"]:
        path = project_path(root, document["path"])
        known_paths.add(path)
        text = path.read_text(encoding="utf-8")
        validator.validate_file(path)
        match = re.search(r"\*\*Document ID:\*\*\s*`([^`]+)`", text)
        if match:
            if match[1] in document_ids:
                raise ValueError(f"Duplicate document identity: {match[1]}")
            document_ids[match[1]] = document["path"]
        label = path.relative_to(srs_root).as_posix()
        rows = reports.parse_requirements(text, label, "full", prefer_h1=True)
        requirements.extend(rows)
        definitions.extend({**asdict(row), "document": document["path"], "scope": document["scope"]} for row in rows)
    for path in sorted((srs_root).rglob("*.md")):
        if "templates" in path.parts or path.resolve() in known_paths:
            continue
        if reports.parse_requirements(path.read_text(encoding="utf-8"), str(path), "full"):
            raise ValueError(f"Requirement document missing from inventory: {path.relative_to(root)}")
        if ("ADR-" in path.name or reports.OPTION_NAME_RE.search(path.stem)) and path.relative_to(root).as_posix() not in inventory["artifacts"]:
            raise ValueError(f"Decision/option missing from inventory: {path.relative_to(root)}")
    adrs, options = [], []
    if len(inventory["artifacts"]) != len(set(inventory["artifacts"])):
        raise ValueError("Duplicate decision/option inventory path")
    for name in inventory["artifacts"]:
        path = project_path(root, name)
        text = path.read_text(encoding="utf-8")
        validator.validate_file(path)
        lines = text.splitlines()
        title = reports.first_h1(lines, reports.compute_fence_mask(lines)) or path.stem
        status = next((match[1] for pattern in reports.STATUS_RES if (match := pattern.search(text))), "")
        match = re.search(r"(\d+-ADR-\d+|\d+-O\d+)", path.stem)
        artifact = reports.Artifact(id=match[1] if match else path.stem, title=title, status=status,
                                    file=path.relative_to(srs_root).as_posix())
        (adrs if "ADR-" in path.name else options).append(artifact)
    unique_index([asdict(item) for item in adrs + options], "id", "decision/option")
    for path in sorted(root.rglob("*.md")):
        if any(part in (".git", ".engineering-standards", "templates", *inventory.get("dependency_directories", [])) for part in path.relative_to(root).parts):
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        validator.validate_links(path, lines, validator_module.compute_fence_mask(lines))
    if validator.errors:
        messages = [f"{issue.path.relative_to(root)}:{issue.line} {issue.message}" for issue in validator.errors]
        raise ValueError("SRS validation failed\n" + "\n".join(messages))
    unique_index(definitions, "id", "requirement")
    print(f"Validated {len(requirements)} requirements, {len(adrs)} ADRs, {len(options)} options ({len(validator.warnings)} wording warnings)")
    return requirements, definitions, adrs, options

def semantic_row(row: dict) -> dict:
    fields = ("id", "priority", "category", "summary", "source", "verification")
    return {key: re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", row[key]) for key in fields}

def reviewed_editorials(root: Path, baseline: dict, definitions: list[dict], path: str | None) -> dict:
    """Check explicit summary-only edits against an immutable historical baseline."""
    if path is None:
        return {}
    journal = read_json(project_path(root, path))
    if journal.get("schema") != "engineering-requirement-editorials/v1" or journal.get("baseline_commit") != baseline["baseline_commit"]:
        raise ValueError("Editorial journal schema or baseline mismatch")
    originals = unique_index(baseline["requirements"], "id", "baseline requirement")
    current = unique_index(definitions, "id", "requirement")
    changes = unique_index(journal.get("changes"), "id", "editorial change")
    for identifier, change in changes.items():
        if identifier not in originals or identifier not in current:
            raise ValueError(f"Editorial change names an unknown baseline requirement: {identifier}")
        for field in ("reason", "reviewer", "after_summary"):
            if not isinstance(change.get(field), str) or not change[field].strip():
                raise ValueError(f"Editorial change needs {field}: {identifier}")
        before = change.get("before")
        actual = semantic_row(current[identifier])
        if not isinstance(before, dict) or set(before) != set(actual) or before.get("id") != identifier:
            raise ValueError(f"Editorial change needs the complete original semantic row: {identifier}")
        if digest(before) != originals[identifier]["semantic_sha256"]:
            raise ValueError(f"Editorial original differs from the baseline: {identifier}")
        after = {**before, "summary": change["after_summary"]}
        if after == before or actual != after:
            raise ValueError(f"Editorial change must match the current summary-only edit: {identifier}")
    return changes


def migration_report(root: Path, definitions: list[dict], *, baseline_path="docs/SRS/migration-baseline.json", title="Requirement migration crosswalk", command="family_srs.py generate", editorial_changes_path=None) -> str:
    baseline = read_json(project_path(root, baseline_path))
    current = unique_index(definitions, "id", "requirement")
    editorials = reviewed_editorials(root, baseline, definitions, editorial_changes_path)
    lines = [f"# {title}", "", f"Generated by `{command}`.", "",
             f"Baseline `{baseline['baseline_commit']}`.", "",
             "| Original document | Current document | Requirements preserved | Scope |", "|---|---|---:|---|"]
    groups = {}
    for original in baseline["requirements"]:
        row = current.get(original["id"])
        if row is None or (digest(semantic_row(row)) != original["semantic_sha256"] and original["id"] not in editorials):
            raise ValueError(f"Original requirement changed or disappeared: {original['id']}")
        key = (original["file"], row["file"], row["scope"])
        groups[key] = groups.get(key, 0) + 1
    for (old, new, scope), count in sorted(groups.items()):
        lines.append(f"| `{old}` | `{new}` | {count} | {scope} |")
    added = sorted(set(current) - {row["id"] for row in baseline["requirements"]})
    preservation = f"Preserved {len(baseline['requirements'])} original requirements."
    if editorials:
        preservation = f"Retained {len(baseline['requirements'])} baseline requirement identities with reviewed wording clarifications."
    lines.extend(["", preservation, "",
                  "Added model requirements " + ", ".join(f"`{key}`" for key in added) + ".", ""])
    if editorials:
        lines.extend(["## Reviewed wording clarifications", "",
            f"{len(editorials)} baseline summaries have explicit editorial records in `{editorial_changes_path}`.", "",
            "IDs, priorities, categories, sources and verification fields retain their baseline values.", "",
            "| Requirement | Rationale | Reviewer |", "|---|---|---|"])
        for identifier, change in editorials.items():
            reason = change["reason"].replace("|", "\\|").replace("\n", " ")
            reviewer = change["reviewer"].replace("|", "\\|").replace("\n", " ")
            lines.append(f"| `{identifier}` | {reason} | {reviewer} |")
        lines.append("")
    return "\n".join(lines)

def model_markdown(model: dict) -> str:
    identity = model["subject"]
    lines = [f"# {identity['model']} conformance", "", "Generated from the selected model and subject-scoped evidence.", "",
             f"PCB `{identity['pcb_revision']}`, assembly `{identity['assembly_revision']}`, variant `{identity['assembly_variant']}`.", "",
             f"Context fingerprint `{model['context_sha256']}`.", "", "## Capability selection", "",
             "| Capability | Selected | Status | Requirements |", "|---|---|---|---:|"]
    for capability in model["capabilities"]:
        lines.append(f"| {capability['id']} | {capability['selected']} | {capability['status']} | {len(capability['requirements'])} |")
    lines.extend(["", "## Requirement evidence", "", "| Requirement | Priority | Status | Evidence |", "|---|---|---|---|"])
    for row in model["requirements"]:
        evidence = row["evidence"]
        lines.append(f"| `{row['id']}` | {row['priority']} | {row['evidence_status']} | {evidence} |")
    if model.get("operating_policies"):
        lines.extend(["", "## Operating policies", "",
            "Policy status is scoped to the selected model and application.", "",
            "| Policy | Application | Status | Controlled source |", "|---|---|---|---|"])
        for policy in model["operating_policies"]:
            cells = [str(policy[key]).replace("|", "\\|").replace("\n", " ")
                     for key in ("id", "application", "status", "source_path")]
            lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"

def parameter_markdown(model: dict) -> str:
    lines = [f"# {model['subject']['model']} electrical parameters", "", "Generated from `board.json`. Target values require hardware validation.", "",
             "| Parameter | Value | Unit | Status | Conditions |", "|---|---|---|---|---|"]
    for name, parameter in model["parameters"].items():
        value = "TBD" if parameter["value"] is None else json.dumps(parameter["value"])
        conditions = parameter["conditions"].replace("|", "\\|").replace("\n", " ")
        lines.append(f"| `{name}` | {value} | {parameter['unit']} | {parameter['status']} | {conditions} |")
    return "\n".join(lines) + "\n"

def model_preview(model: dict) -> str:
    escape = html.escape
    title = escape(model["subject"]["model"])
    cards = "".join(f"<section><h2>{escape(group['id'])}</h2><p>{group['channel_count']} logical channels</p>"
                    f"<p>Physical contacts {escape(', '.join(group['pins']) or 'TBD')}</p></section>"
                    for group in model["pinout"]["groups"])
    rows = "".join(f"<tr><td>{escape(capability['id'])}</td><td>{escape(capability['status'])}</td></tr>"
                   for capability in model["capabilities"])
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} allocation preview</title>
<style>body{{font:16px 'Segoe UI',sans-serif;color:#17252d;background:#f3f5f4;margin:0}}main{{max-width:1050px;margin:auto;padding:32px}}h1{{font-size:30px}}.groups{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}}section{{background:white;padding:16px;border:1px solid #cbd5d1;border-radius:6px}}table{{border-collapse:collapse;width:100%;background:white}}td,th{{text-align:left;padding:10px;border-bottom:1px solid #d6dedb}}a{{color:#075b47}}code{{overflow-wrap:anywhere}}</style>
<main><h1>{title} allocation preview</h1>
<p>Proposed model. Connector contact assignment and hardware ratings await engineering validation.</p>
<p><a href="parameters.md">Electrical parameters</a> · <a href="conformance.md">Conformance</a> · <a href="manifest.json">Resolved model</a></p>
<div class="groups">{cards}</div><h2>Selected capability contracts</h2>
<table><thead><tr><th>Capability</th><th>Conformance status</th></tr></thead><tbody>{rows}</tbody></table>
<p>Model context <code>{model['context_sha256']}</code></p></main></html>
"""

def write_outputs(root: Path, outputs: dict[str, str], check: bool, *, label="family") -> None:
    stale = []
    for name, content in outputs.items():
        path = project_path(root, name)
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        raise ValueError("Missing or stale generated files\n" + "\n".join(stale))
    print(f"{'Checked' if check else 'Generated'} {len(outputs)} {label} report files")


def build_outputs(root: Path, inventory: dict, reports=srs_report, validator_module=validate_srs, *, config=None):
    """Resolve one inventory and render family/model artifacts using consumer presentation data."""
    config = config or {}
    requirements, definitions, adrs, options = load_definitions(root, inventory, reports, validator_module)
    label = config.get("source_label", "docs/SRS inventory")
    manifest = reports.build_manifest("full", label, requirements, adrs, options, {})
    manifest["scope"] = "requirement-definitions"
    evidence_title = config.get("evidence_title", "Family evidence scopes")
    outputs = {
        "docs/srs-manifest.json": json_text(manifest),
        "docs/srs-health.md": reports.build_health("full", label, requirements, adrs, options, {},
            Path("docs/srs-health.md"), Path("docs/srs-evidence.md"), Path("docs/srs-manifest.json"), Path("docs/srs-index.md")),
        "docs/srs-index.md": reports.build_index(requirements, adrs, options, label),
        "docs/srs-evidence.md": f"# {evidence_title}\n\nThe family manifest indexes requirement definitions. Board conformance is generated from subject-scoped evidence.\n\n",
    }
    if config.get("baseline_path"):
        baseline = read_json(project_path(root, config["baseline_path"]))
        original_ids = {row["id"] for row in baseline["requirements"]}
        added_ids = sorted({row["id"] for row in definitions} - original_ids)
        migration_output = config.get("migration_output", "docs/SRS/MIGRATION.md")
        outputs[migration_output] = migration_report(root, definitions, baseline_path=config["baseline_path"],
            title=config.get("migration_title", "Requirement migration crosswalk"),
            command=config.get("migration_command", "family_srs.py generate"),
            editorial_changes_path=config.get("editorial_changes_path"))
        editorials = reviewed_editorials(root, baseline, definitions, config.get("editorial_changes_path"))
        preservation = f"Preserved {len(original_ids)} original requirements with their canonical content."
        if editorials:
            preservation = f"Retained {len(original_ids)} baseline requirement identities with {len(editorials)} reviewed summary-only clarifications."
        outputs["docs/srs-impact.md"] = "# " + config.get("impact_title", "Family migration impact") + "\n\nGenerated from the migration baseline and current inventory.\n\n" \
            + f"Baseline `{baseline['baseline_commit']}`.\n\n" \
            + preservation + "\n\n" \
            + "Added " + ", ".join(f"`{identity}`" for identity in added_ids) + ".\n\n" \
            + config.get("impact_crosswalk_text", "The migration crosswalk records document ownership and paths.") + "\n"
    model_ids = set()
    for board_path in inventory["boards"]:
        board = read_json(project_path(root, board_path))
        if board["id"] in model_ids:
            raise ValueError(f"Duplicate model identity: {board['id']}")
        model_ids.add(board["id"])
        model = resolve_board(root, board, inventory["documents"], definitions)
        destination = config.get("model_output_directory", "docs/reports/boards") + "/" + board["id"]
        outputs[destination + "/manifest.json"] = json_text(model)
        outputs[destination + "/conformance.md"] = model_markdown(model)
        outputs[destination + "/parameters.md"] = parameter_markdown(model)
        outputs[destination + "/pinout.html"] = model_preview(model)
        conformance_path = project_path(root, destination + "/conformance.md")
        evidence_link = Path(os.path.relpath(conformance_path, root / "docs")).as_posix()
        outputs["docs/srs-evidence.md"] += f"- [{board['id']}]({evidence_link})\n"
    if any(document["scope"] not in model_ids | {"shared"} for document in inventory["documents"]):
        raise ValueError("Inventory contains an unknown model scope")
    return outputs, model_ids


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["validate", "generate", "check"])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--inventory", default="docs/SRS/inventory.json")
    parser.add_argument("--config", help="Optional consumer presentation and migration configuration")
    args = parser.parse_args(argv)
    try:
        root = args.root.resolve()
        inventory = read_json(project_path(root, args.inventory))
        config = read_json(project_path(root, args.config)) if args.config else {}
        outputs, models = build_outputs(root, inventory, config=config)
        if args.command != "validate":
            write_outputs(root, outputs, args.command == "check")
        print(f"Resolved {len(models)} model(s) with independent evidence scope")
        return 0
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Family error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
