# SPDX-License-Identifier: GPL-3.0-only
"""Generate a candidate model coverage study from exact public catalog commits."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys

from family_model import digest, project_path, string_references, unique_index

UNIT_SCALE = {"A": ("current", 1), "mA": ("current", 0.001),
              "V": ("voltage", 1), "mV": ("voltage", 0.001)}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def locked_json(checkout, lock, filename):
    checkout = Path(checkout)
    commit = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    if commit != lock["commit"]:
        raise ValueError(f"Catalog checkout differs from locked commit for {lock['repository']}")
    subprocess.run(["git", "-C", str(checkout), "diff", "--exit-code", "HEAD", "--", filename], check=True, capture_output=True)
    content = subprocess.check_output(["git", "-C", str(checkout), "show", f"{commit}:{filename}"])
    if hashlib.sha256(content).hexdigest() != lock["files"][filename]:
        raise ValueError(f"Catalog hash differs for {lock['repository']} / {filename}")
    return json.loads(content)


def validate_scenario(scenario, cases, channels):
    used = set()
    for allocation in scenario["allocations"]:
        case = cases[allocation["case_id"]]
        selected = allocation["channels"]
        if len(selected) != case["channels_per_instance"] or len(set(selected)) != len(selected):
            raise ValueError(f"Incomplete resource group in {scenario['id']} / {case['id']}")
        if not set(selected) <= set(case["candidate_channels"]) or not set(selected) <= channels:
            raise ValueError(f"Allocation outside candidate channels in {scenario['id']}")
        if used.intersection(selected):
            raise ValueError(f"Conflicting channel use in {scenario['id']}")
        used.update(selected)
    return sorted(used)


def numeric_comparison(parameter, model_parameter, relation):
    if relation not in ("at-most", "inside", "model-options-in-range"):
        raise ValueError(f"Unknown coverage comparison relation {relation}")
    value = parameter["value"]
    target = model_parameter["value"]
    for label, quantity in (("source", value), ("model", target)):
        if quantity is None:
            continue
        values = quantity if isinstance(quantity, list) else [quantity]
        if not values or any(type(item) not in (int, float) or not math.isfinite(item) for item in values):
            raise ValueError(f"Coverage {label} quantity needs finite numeric values")
        if isinstance(quantity, list) and len(quantity) == 2 and quantity[0] > quantity[1]:
            if label == "source" or relation == "inside":
                raise ValueError(f"Coverage {label} range must be ordered")
    if relation == "at-most" and isinstance(target, list):
        raise ValueError("At-most comparison needs a scalar model limit")
    if relation == "inside" and target is not None and (not isinstance(target, list) or len(target) != 2):
        raise ValueError("Inside comparison needs a two-value model range")
    if relation == "model-options-in-range":
        if value is not None and (not isinstance(value, list) or len(value) != 2):
            raise ValueError("Model-options comparison needs a two-value source range")
        if target is not None and not isinstance(target, list):
            raise ValueError("Model-options comparison needs a list of model choices")
    if value is None or target is None or "unknown" in parameter["kind"]:
        return dict(status="unresolved", reason="Source quantity or model value remains unresolved.")
    source_unit = UNIT_SCALE.get(parameter["unit"])
    model_unit = UNIT_SCALE.get(model_parameter["unit"])
    if source_unit is None or model_unit is None or source_unit[0] != model_unit[0]:
        raise ValueError("Coverage comparison requires explicitly compatible units")
    scale = source_unit[1] / model_unit[1]
    values = [item * scale for item in value] if isinstance(value, list) else [value * scale]
    if relation == "at-most":
        fits = max(values) <= target
        if fits and "minimum" in parameter["kind"]:
            return dict(status="unresolved", reason="A published minimum provides no upper demand bound for this model limit.")
    elif relation == "inside":
        fits = min(values) >= target[0] and max(values) <= target[1]
    elif relation == "model-options-in-range":
        allowed = [item for item in target if values[0] <= item <= values[1]]
        excluded = [item for item in target if item not in allowed]
        status = "within-target-value" if not excluded else "partial-target-envelope" if allowed else "target-gap"
        return dict(status=status, reason=f"Nominal model choices within source range {allowed}, outside {excluded}. Excitation implementation remains a separate binding.")
    return dict(status="within-target-value" if fits else "target-gap",
                reason="Comparison of the published quantity with the proposed model value. Source semantics and pending qualification remain attached.")


def build_report(plan, model, pinout, boards, equipment, registry):
    if plan["schema_version"] != 1 or plan["model"] != model["id"]:
        raise ValueError("Coverage plan model/schema mismatch")
    if pinout.get("subject") != model["identity"]:
        raise ValueError("Coverage pinout subject differs from the model identity")
    board_records = unique_index(boards["records"], "id", "source board")
    equipment_records = unique_index(equipment["records"], "id", "source equipment")
    capability_ids = set(unique_index(registry["capabilities"], "id", "source capability"))
    channel_ids = list(unique_index(plan["channels"], "id", "coverage channel"))
    expected_count = model["parameters"]["field_channel_count"]["value"]
    if type(expected_count) is not int or expected_count < 1 or len(channel_ids) != expected_count:
        raise ValueError("Coverage channel count differs from the model target")
    expected = []
    for group in unique_index(pinout["groups"], "id", "coverage pinout group").values():
        if type(group["channel_count"]) is not int or group["channel_count"] < 1:
            raise ValueError(f"Coverage pinout group needs a positive channel count: {group['id']}")
        expected.extend([group["id"]] * group["channel_count"])
    if [channel["group"] for channel in plan["channels"]] != expected:
        raise ValueError("Coverage group membership differs from the existing logical-group target")
    cases = unique_index(plan["cases"], "id", "coverage case")
    unique_index(plan["scenarios"], "id", "coverage scenario")
    report = copy.deepcopy(plan)
    report["model_identity"] = model["identity"]
    report["model_parameters"] = model["parameters"]
    report["model_pinout_status"] = pinout["status"]
    report["model_context_sha256"] = digest(dict(board=model, pinout=pinout))
    report["source_counts"] = dict(boards=len(board_records), equipment=len(equipment_records))
    for channel in report["channels"]:
        if not set(channel["case_ids"]) <= set(cases):
            raise ValueError("Unknown channel coverage case")
        expected_cases = {identifier for identifier, case in cases.items() if channel["id"] in case["candidate_channels"]}
        if set(channel["case_ids"]) != expected_cases or len(channel["case_ids"]) != len(expected_cases):
            raise ValueError("Channel and case candidate mappings differ")
        selected = {entry["id"] for entry in model["capabilities"] if entry["selected"]}
        if not set(channel["baseline_profiles"]) <= selected:
            raise ValueError("Channel baseline names an unselected model profile")
        channel["candidate_capabilities"] = sorted({capability for identifier in channel["case_ids"] for capability in cases[identifier]["capability_ids"]})
    for case in report["cases"]:
        for field in ("capability_ids", "candidate_channels", "equipment_ids", "board_ids"):
            string_references(case[field], f"case {case['id']} {field}")
        if type(case["channels_per_instance"]) is not int or case["channels_per_instance"] < 0:
            raise ValueError(f"Coverage case needs a nonnegative resource count: {case['id']}")
        if not set(case["capability_ids"]) <= capability_ids:
            raise ValueError(f"Unknown shared capability in {case['id']}")
        if not set(case["candidate_channels"]) <= set(channel_ids):
            raise ValueError(f"Unknown channel in {case['id']}")
        case["equipment_evidence"] = []
        for identifier in case["equipment_ids"]:
            record = equipment_records[identifier]
            case["equipment_evidence"].append({key: record[key] for key in ["id", "title", "variant", "requirements", "sources", "unknowns"]})
        case["board_evidence"] = []
        for identifier in case["board_ids"]:
            record = board_records[identifier]
            case["board_evidence"].append({key: record[key] for key in ["id", "title", "scope", "sources"]})
        case["board_contact_evidence"] = []
        for reference in case.get("board_contact_refs", []):
            if reference["board_id"] not in case["board_ids"]:
                raise ValueError("Source contact belongs to an unrelated board case")
            record = board_records[reference["board_id"]]
            connectors = {connector["id"]: connector for connector in [record["connector"], *record.get("auxiliary_connectors", [])]}
            connector = connectors[reference["connector"]]
            pins = {pin["pin"]: pin for pin in connector["pins"]}
            for number in reference["pins"]:
                if number not in pins:
                    raise ValueError("Unknown source connector contact")
                case["board_contact_evidence"].append(dict(board_id=record["id"], endpoint=f"{connector['id']}.{number}", **pins[number]))
        case["comparison_results"] = []
        for check in case["numeric_checks"]:
            if check["equipment"] not in case["equipment_ids"]:
                raise ValueError(f"Numeric evidence belongs to unrelated equipment in {case['id']}")
            record = equipment_records[check["equipment"]]
            parameters = [(requirement["role"], parameter) for requirement in record["requirements"] for parameter in requirement["parameters"] if parameter["name"] == check["parameter"]]
            if not parameters:
                raise ValueError(f"Missing source parameter {check}")
            model_parameter = model["parameters"][check["model_parameter"]]
            for role, parameter in parameters:
                result = numeric_comparison(parameter, model_parameter, check["relation"])
                result.update(equipment_id=record["id"], role=role, source_parameter=parameter,
                              model_parameter_name=check["model_parameter"], model_parameter=model_parameter,
                              scope=check.get("scope", "selected-role"))
                case["comparison_results"].append(result)
        statuses = {result["status"] for result in case["comparison_results"] if result["scope"] == "selected-role"}
        conditional_gap = any(result["status"] == "target-gap" and result["scope"] != "selected-role" for result in case["comparison_results"])
        if "target-gap" in statuses:
            case["numeric_status"] = "target-gap"
        elif "partial-target-envelope" in statuses:
            case["numeric_status"] = "partial-target-envelope"
        elif conditional_gap:
            case["numeric_status"] = "conditional-target-gap"
        elif statuses == {"within-target-value"}:
            case["numeric_status"] = "within-target-value"
        else:
            case["numeric_status"] = "unresolved"
    for scenario in report["scenarios"]:
        scenario["used_channels"] = validate_scenario(scenario, cases, set(channel_ids))
    return report


def markdown_report(report):
    lines = ["# " + report.get("presentation", {}).get("title", "Candidate pin-capability coverage"), "", report["channel_basis"], "",
             f"Model `{report['model']}`, PCB revision `{report['model_identity']['pcb_revision']}`. Physical allocation status `{report['model_pinout_status']}`.", "",
             "Numeric comparisons use proposed model targets. Hardware, concurrent loading and full equipment qualification remain open.", "",
             "## Logical channel proposals", "", "| Channel | Group | Proposed baseline | Candidate roles | Physical contact |", "| --- | --- | --- | --- | --- |"]
    cases = {case["id"]: case for case in report["cases"]}
    for channel in report["channels"]:
        labels = "; ".join(cases[identifier]["label"] for identifier in channel["case_ids"])
        lines.append(f"| {channel['id']} | {channel['group']} | {', '.join(channel['baseline_profiles'])} | {labels} | TBD |")
    lines += ["", "## Case evidence and numeric targets", ""]
    for case in report["cases"]:
        lines += [f"### {case['label']}", "", f"Application `{case['application']}`, state `{case['qualification']}`, numeric comparison `{case['numeric_status']}`.", "",
                  "Capabilities " + ", ".join(f"`{value}`" for value in case["capability_ids"]) + ".", ""]
        lines.extend("- " + value for value in case["companion_resources"])
        lines.append("")
        for result in case["comparison_results"]:
            value = result["source_parameter"]
            target = result["model_parameter"]
            lines += [f"- `{result['equipment_id']}` / `{value['name']}` {value['value']} {value['unit']} ({value['kind']}) against `{result['model_parameter_name']}` {target['value']} {target['unit']} ({target['status']}) gives `{result['status']}` under `{result['scope']}`. {value['conditions']}", ""]
    lines += ["## Source locks", ""]
    for source in report["catalogs"].values():
        lines += [f"- [{source['repository']}](https://github.com/{source['repository']}/tree/{source['commit']}) at `{source['commit']}`.", ""]
    lines += ["## Allocation review", ""] + ["- " + note for note in report["allocation_notes"]]
    lines += ["", "---", "", "<sub>" + report.get("presentation", {}).get("support", "Engineering Standards") + "</sub>", ""]
    return "\n".join(lines)


def main(argv=None, *, root=None, plan_path="docs/coverage/plan.json"):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["generate", "check"])
    parser.add_argument("--root", type=Path, default=Path(root) if root is not None else Path.cwd())
    parser.add_argument("--plan", default=plan_path)
    parser.add_argument("--board-index", type=Path, default=None)
    parser.add_argument("--equipment-index", type=Path, default=None)
    args = parser.parse_args(argv)
    try:
        root = args.root.resolve()
        plan = read_json(project_path(root, args.plan))
        board_index = args.board_index or root / ".board-index"
        equipment_index = args.equipment_index or root / ".equipment-index"
        destination = plan["output_prefix"]
        project_path(root, destination)
        board_lock = plan["catalogs"]["boards"]
        equipment_lock = plan["catalogs"]["equipment"]
        report = build_report(plan, read_json(project_path(root, plan["model_path"])), read_json(project_path(root, plan["pinout_path"])),
                              locked_json(board_index, board_lock, "data/boards.json"),
                              locked_json(equipment_index, equipment_lock, "data/equipment.json"),
                              locked_json(board_index, board_lock, "data/capabilities.json"))
        payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        template = (Path(__file__).resolve().parents[1] / "templates/reports/coverage.html").read_text(encoding="utf-8")
        outputs = {destination + ".json": payload, destination + ".md": markdown_report(report),
                   destination + ".html": template.replace("__COVERAGE_DATA__", payload.replace("<", "\\u003c"))}
        for name, content in outputs.items():
            path = project_path(root, name)
            if args.command == "check":
                if not path.is_file() or path.read_text(encoding="utf-8") != content:
                    raise ValueError(f"Missing or stale coverage output {name}")
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
        print(f"{args.command}: {len(report['channels'])} logical channels, {len(report['cases'])} coverage cases, {len(report['scenarios'])} candidate scenarios")
        return 0
    except (ValueError, KeyError, OSError, TypeError, subprocess.CalledProcessError) as error:
        print(f"Coverage error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
