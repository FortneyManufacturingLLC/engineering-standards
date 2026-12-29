#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Resolve a family model and its evidence against shared requirement definitions."""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path


def digest(value: object) -> str:
    encoded = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def file_digest(path: Path) -> str:
    content = path.read_bytes()
    if path.suffix in (".md", ".json", ".txt", ".csv", ".yaml", ".yml", ".kicad_sch", ".kicad_pcb", ".kicad_pro"):
        content = content.replace(b"\r\n", b"\n")
    return hashlib.sha256(content).hexdigest()


def project_path(root: Path, name: str) -> Path:
    if not isinstance(name, str) or not name:
        raise ValueError("Expected a nonempty project-relative path")
    if Path(name).is_absolute():
        raise ValueError(f"Expected a project-relative path: {name}")
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path leaves the project directory: {name}")
    return path


def read_json(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object: {path}")
    return data


def unique_index(items: list[dict], key: str, label: str) -> dict[str, dict]:
    if not isinstance(items, list):
        raise ValueError(f"Expected a list of {label} records")
    result = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError(f"Expected an object for {label}")
        identity = item.get(key)
        if not isinstance(identity, str) or not identity:
            raise ValueError(f"Missing {label} identity")
        if identity in result:
            raise ValueError(f"Duplicate {label}: {identity}")
        result[identity] = item
    return result


def string_references(values: list[str], label: str) -> list[str]:
    if not isinstance(values, list) or any(not isinstance(value, str) or not value for value in values):
        raise ValueError(f"Expected a list of references: {label}")
    if len(values) != len(set(values)):
        raise ValueError(f"Duplicate reference: {label}")
    return values


def requirement_digest(requirement: dict) -> str:
    fields = ("id", "priority", "category", "summary", "source", "verification")
    return digest({key: requirement[key] for key in fields})


def validate_parameters(parameters: dict, requirement_ids: set[str]) -> None:
    if not isinstance(parameters, dict):
        raise ValueError("Parameters must be an object")
    for name, parameter in parameters.items():
        if not isinstance(parameter, dict):
            raise ValueError(f"Invalid parameter: {name}")
        if parameter.get("status") not in ("target", "unresolved", "validated"):
            raise ValueError(f"Invalid parameter status: {name}")
        if any(not isinstance(parameter.get(field), str) or not parameter[field].strip()
               for field in ("unit", "conditions")):
            raise ValueError(f"Parameter needs units and conditions: {name}")
        if "value" not in parameter:
            raise ValueError(f"Parameter needs a value or explicit null: {name}")
        if parameter["value"] is None and parameter["status"] != "unresolved":
            raise ValueError(f"Unresolved parameter must be marked unresolved: {name}")
        if parameter["value"] is not None and parameter["status"] == "unresolved":
            raise ValueError(f"Unresolved parameter needs a null value: {name}")
        kind = parameter.get("kind")
        if kind not in ("number", "integer", "range", "set"):
            raise ValueError(f"Invalid parameter kind: {name}")
        value = parameter["value"]
        if value is not None:
            values = value if kind in ("range", "set") else [value]
            if not isinstance(values, list) or not values:
                raise ValueError(f"Parameter needs numeric values: {name}")
            if any(type(item) not in (int, float) or not math.isfinite(item) for item in values):
                raise ValueError(f"Parameter needs finite numeric values: {name}")
            if kind == "integer" and type(value) is not int:
                raise ValueError(f"Parameter needs an integer: {name}")
            if kind == "range" and (len(values) != 2 or values[0] > values[1]):
                raise ValueError(f"Parameter needs an ordered two-value range: {name}")
            if kind == "set" and len(values) != len(set(values)):
                raise ValueError(f"Parameter set contains duplicates: {name}")
            for bound in ("minimum", "maximum"):
                if bound in parameter and (type(parameter[bound]) not in (int, float) or not math.isfinite(parameter[bound])):
                    raise ValueError(f"Invalid parameter bound: {name}/{bound}")
            if "minimum" in parameter and any(item < parameter["minimum"] for item in values):
                raise ValueError(f"Parameter below minimum: {name}")
            if "maximum" in parameter and any(item > parameter["maximum"] for item in values):
                raise ValueError(f"Parameter above maximum: {name}")
        sources = string_references(parameter.get("requirements", []), f"parameter {name} sources")
        if not sources or set(sources) - requirement_ids:
            raise ValueError(f"Parameter has missing/unknown source requirements: {name}")


def validate_blocks(root: Path, blocks: list[dict], requirement_ids: set[str]) -> None:
    unique_index(blocks, "instance", "block instance")
    for block in blocks:
        contract_path = project_path(root, block["contract"])
        if file_digest(contract_path) != block.get("contract_sha256"):
            raise ValueError(f"Block contract changed: {block['instance']}")
        contract = read_json(contract_path)
        if contract.get("schema") not in ("engineering-block/v1", "ufc-block/v1") or not contract.get("revision"):
            raise ValueError(f"Invalid versioned block contract: {block['instance']}")
        if contract.get("status") != "released":
            raise ValueError(f"Selected block needs a released contract: {block['instance']}")
        if not block.get("population") or not contract.get("artifacts"):
            raise ValueError(f"Block needs population and controlled source artifacts: {block['instance']}")
        if block["population"] not in string_references(contract.get("populations", []), "block populations"):
            raise ValueError(f"Unapproved block population: {block['instance']}")
        if any(not isinstance(contract.get(field), str) or not contract[field].strip()
               for field in ("conditions", "integration")):
            raise ValueError(f"Block needs operating and integration conditions: {block['instance']}")
        if set(contract.get("requirements", [])) - requirement_ids:
            raise ValueError(f"Block has unknown requirements: {block['instance']}")
        for artifact in contract["artifacts"]:
            if file_digest(project_path(root, artifact["path"])) != artifact.get("sha256"):
                raise ValueError(f"Block artifact changed: {artifact['path']}")


def validate_parameter_contract(root: Path, capability: dict, parameters: dict,
                                requirements: dict[str, dict]) -> None:
    reference = capability.get("parameter_contract")
    if reference is None or not capability["selected"]:
        return
    if not isinstance(reference, dict):
        raise ValueError(f"Parameter contract needs an object: {capability['id']}")
    path = project_path(root, reference["path"])
    if file_digest(path) != reference.get("sha256"):
        raise ValueError(f"Shared parameter contract changed: {capability['id']}")
    contract = read_json(path)
    if contract.get("schema") not in ("engineering-parameter-constraints/v1", "ufc-parameter-constraints/v1"):
        raise ValueError("Unsupported parameter constraint schema")
    if contract.get("specification") != capability["document"] or contract.get("specification_sha256") != capability["specification_sha256"]:
        raise ValueError(f"Parameter contract specification identity mismatch: {capability['id']}")
    for name, constraint in contract["parameters"].items():
        if name not in capability.get("parameters", []):
            raise ValueError(f"Required shared parameter binding missing: {capability['id']}/{name}")
        parameter = parameters[name]
        if parameter["unit"] != constraint["unit"] or parameter["kind"] != constraint["kind"]:
            raise ValueError(f"Parameter unit/kind violates shared contract: {name}")
        for bound in ("minimum", "maximum", "equals", "covers"):
            if bound not in constraint:
                continue
            bound_values = constraint[bound] if isinstance(constraint[bound], list) else [constraint[bound]]
            if not bound_values or any(type(item) not in (int, float) or not math.isfinite(item) for item in bound_values):
                raise ValueError(f"Shared parameter constraint needs finite numeric values: {name}/{bound}")
            if bound in ("minimum", "maximum") and isinstance(constraint[bound], list):
                raise ValueError(f"Shared parameter constraint needs a scalar bound: {name}/{bound}")
        if "minimum" in constraint and "maximum" in constraint and constraint["minimum"] > constraint["maximum"]:
            raise ValueError(f"Shared parameter constraint bounds are reversed: {name}")
        if "covers" in constraint and (not isinstance(constraint["covers"], list)
                or len(constraint["covers"]) != 2 or constraint["covers"][0] > constraint["covers"][1]):
            raise ValueError(f"Shared parameter coverage needs an ordered two-value range: {name}")
        sources = string_references(constraint.get("requirements", []), f"constraint {name} sources")
        if not sources or any(key not in requirements or requirements[key]["document"] != capability["document"] for key in sources):
            raise ValueError(f"Invalid shared parameter source requirements: {name}")
        if not set(sources) <= set(parameter["requirements"]):
            raise ValueError(f"Parameter omits shared contract source requirements: {name}")
        value = parameter["value"]
        if value is None:
            continue
        if "equals" in constraint and value != constraint["equals"]:
            raise ValueError(f"Parameter violates fixed shared value: {name}")
        values = value if isinstance(value, list) else [value]
        if "minimum" in constraint and any(item < constraint["minimum"] for item in values):
            raise ValueError(f"Parameter violates shared minimum: {name}")
        if "maximum" in constraint and any(item > constraint["maximum"] for item in values):
            raise ValueError(f"Parameter violates shared maximum: {name}")
        if "covers" in constraint:
            if parameter["kind"] != "range" or value[0] > constraint["covers"][0] or value[1] < constraint["covers"][1]:
                raise ValueError(f"Parameter range fails shared coverage: {name}")


def validate_pinout(pinout: dict, capabilities: dict, parameters: dict) -> None:
    if pinout.get("schema") not in ("engineering-model-pinout/v1", "ufc-model-pinout/v1"):
        raise ValueError("Unsupported model pinout schema")
    status = pinout.get("status")
    if status not in ("unallocated", "allocated"):
        raise ValueError("Pinout needs explicit allocation status")
    pins = {}
    connectors = unique_index(pinout.get("connectors"), "id", "connector")
    if not connectors:
        raise ValueError("Model pinout needs a declared connector")
    for connector_id, connector in connectors.items():
        contact_count = connector.get("contact_count")
        if type(contact_count) is not int or contact_count < 1:
            raise ValueError(f"Invalid contact count: {connector_id}")
        connector_pins = connector.get("pins")
        if not isinstance(connector_pins, list):
            raise ValueError(f"Connector needs an explicit pin list: {connector_id}")
        for pin in connector_pins:
            if not isinstance(pin, dict):
                raise ValueError(f"Pin needs an object: {connector_id}")
            number = pin.get("number")
            if type(number) is not int or not 1 <= number <= contact_count:
                raise ValueError(f"Invalid contact number: {connector_id}:{number}")
            identity = f"{connector_id}:{number}"
            if identity in pins:
                raise ValueError(f"Duplicate pin: {identity}")
            pins[identity] = pin
            for capability_id in string_references(pin.get("capabilities", []), f"pin {identity} capabilities"):
                if capability_id not in capabilities or not capabilities[capability_id]["selected"]:
                    raise ValueError(f"Pin references an unavailable capability: {identity}/{capability_id}")
            if set(string_references(pin.get("parameters", []), f"pin {identity} parameters")) - parameters.keys():
                raise ValueError(f"Pin references an unknown parameter: {identity}")
    groups = unique_index(pinout.get("groups"), "id", "pin group")
    if not groups:
        raise ValueError("Model pinout needs declared groups")
    assigned = set()
    for group in groups.values():
        if type(group.get("channel_count")) is not int or group["channel_count"] < 1:
            raise ValueError(f"Invalid group channel count: {group['id']}")
        members = group.get("pins", [])
        if not isinstance(members, list) or any(not isinstance(member, str) for member in members):
            raise ValueError(f"Invalid group pin list: {group['id']}")
        if len(members) != len(set(members)) or set(members) - pins.keys():
            raise ValueError(f"Invalid group pin references: {group['id']}")
        if assigned.intersection(members):
            raise ValueError(f"Pin assigned to multiple power-stage groups: {group['id']}")
        assigned.update(members)
        if members and len(members) != group["channel_count"]:
            raise ValueError(f"Incomplete group allocation: {group['id']}")
        if not members and status == "allocated":
            raise ValueError(f"Allocated group needs physical contacts: {group['id']}")


def resolve_evidence(root: Path, evidence: dict, subject: dict, requirements: dict,
                     context_hash: str) -> dict[str, dict]:
    if evidence.get("schema") not in ("engineering-evidence/v1", "ufc-evidence/v1") or evidence.get("subject") != subject:
        raise ValueError("Evidence subject does not match the selected model/revision/assembly")
    records = unique_index(evidence.get("records", []), "requirement_id", "evidence requirement")
    result = {}
    for identity, record in records.items():
        if identity not in requirements:
            raise ValueError(f"Evidence references an inapplicable requirement: {identity}")
        status = record.get("status")
        if status not in ("planned", "verified", "failed", "waived"):
            raise ValueError(f"Invalid evidence status: {identity}")
        if status == "planned":
            result[identity] = record
            continue
        if record.get("context_sha256") != context_hash:
            raise ValueError(f"Stale evidence context: {identity}")
        if record.get("requirement_sha256") != requirement_digest(requirements[identity]):
            raise ValueError(f"Stale requirement evidence: {identity}")
        for field in ("procedure", "conditions", "reviewer"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                raise ValueError(f"Evidence needs {field}: {identity}")
        if file_digest(project_path(root, record["artifact"])) != record.get("artifact_sha256"):
            raise ValueError(f"Evidence artifact changed: {identity}")
        if status == "waived":
            if requirements[identity]["priority"] not in ("SHOULD", "SHOULD NOT"):
                raise ValueError(f"Only SHOULD obligations support a waiver: {identity}")
            if not isinstance(record.get("waiver"), str) or not record["waiver"].strip():
                raise ValueError(f"Waiver needs a rationale: {identity}")
        result[identity] = record
    return result


def capability_status(requirements: list[dict]) -> str:
    if not requirements:
        raise ValueError("A selected capability needs requirements")
    if any(row["evidence_status"] == "failed" for row in requirements):
        return "failed"
    for row in requirements:
        acceptable = {"verified"}
        if row["priority"] in ("SHOULD", "SHOULD NOT"):
            acceptable.add("waived")
        if row["evidence_status"] not in acceptable:
            return "proposed"
    return "verified"


def resolve_operating_policies(root: Path, references: list[dict], subject: dict,
                              requirements: dict[str, dict]) -> list[dict]:
    """Load model-controlled configuration proposals with exact identity and evidence scope."""
    unique_index(references, "path", "operating policy reference")
    policies = []
    for reference in references:
        path = project_path(root, reference["path"])
        if file_digest(path) != reference.get("sha256"):
            raise ValueError(f"Operating policy content changed: {reference['path']}")
        policy = read_json(path)
        if policy.get("schema") != "engineering-operating-policy/v1" or policy.get("subject") != subject:
            raise ValueError(f"Operating policy schema/subject mismatch: {reference['path']}")
        if policy.get("status") not in ("proposed", "verified"):
            raise ValueError(f"Invalid operating policy status: {reference['path']}")
        for field in ("application", "conditions", "verification"):
            if not isinstance(policy.get(field), str) or not policy[field].strip():
                raise ValueError(f"Operating policy needs {field}: {reference['path']}")
        sources = string_references(policy.get("requirements"), "operating policy source requirements")
        if not sources or set(sources) - requirements.keys():
            raise ValueError(f"Operating policy has unknown source requirements: {reference['path']}")
        configuration = policy.get("configuration")
        if not isinstance(configuration, dict) or not configuration:
            raise ValueError(f"Operating policy needs configuration: {reference['path']}")
        json.dumps(configuration, allow_nan=False)
        sources_by_path = unique_index(policy.get("verification_sources", []), "path", "operating policy verification source")
        for source in sources_by_path.values():
            if file_digest(project_path(root, source["path"])) != source.get("sha256"):
                raise ValueError(f"Operating policy verification source changed: {source['path']}")
        if policy["status"] == "verified" and any(requirements[key]["evidence_status"] != "verified" for key in sources):
            raise ValueError(f"Verified operating policy needs verified source requirements: {reference['path']}")
        policies.append({**policy, "source_path": reference["path"], "source_sha256": reference["sha256"]})
    unique_index(policies, "id", "operating policy")
    return policies


def resolve_board(root: Path, board: dict, inventory: list[dict], definitions: list[dict]) -> dict:
    if board.get("schema") not in ("engineering-board/v1", "ufc-board/v1") or not isinstance(board.get("id"), str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", board["id"]):
        raise ValueError("Unsupported board schema or missing model identity")
    identity = board["identity"]
    if identity.get("model") != board["id"]:
        raise ValueError("Board identity disagrees with the model")
    for field in ("pcb_revision", "assembly_revision", "assembly_variant"):
        if not isinstance(identity.get(field), str) or not identity[field]:
            raise ValueError(f"Missing board identity field: {field}")
    documents = {row["path"]: row for row in inventory}
    capabilities = unique_index(board["capabilities"], "id", "capability")
    selected_documents = {row["path"] for row in inventory if row["scope"] == board["id"]}
    for capability in capabilities.values():
        if type(capability.get("selected")) is not bool:
            raise ValueError(f"Capability selection must be explicit: {capability['id']}")
        document = capability["document"]
        if document not in documents or documents[document]["scope"] != "shared":
            raise ValueError(f"Capability references an unknown shared specification: {document}")
        if capability["selected"] and file_digest(project_path(root, document)) != capability.get("specification_sha256"):
            raise ValueError(f"Shared specification changed: {capability['id']}")
        expected_contract = documents[document].get("parameter_contract")
        if capability["selected"] and expected_contract:
            reference = capability.get("parameter_contract")
            if not isinstance(reference, dict) or reference.get("path") != expected_contract:
                raise ValueError(f"Required shared parameter contract missing: {capability['id']}")
        if capability["selected"]:
            selected_documents.add(document)
            for dependency in string_references(capability.get("depends_on", []), f"{capability['id']} dependencies"):
                if dependency not in capabilities or not capabilities[dependency]["selected"]:
                    raise ValueError(f"Missing capability dependency: {capability['id']}/{dependency}")
        if set(string_references(capability.get("parameters", []), f"{capability['id']} parameters")) - board["parameters"].keys():
            raise ValueError(f"Capability references an unknown parameter: {capability['id']}")
    definition_index = unique_index(definitions, "id", "requirement")
    excluded = {}
    for capability in capabilities.values():
        if not capability["selected"]:
            continue
        for exclusion in capability.get("excluded_requirements", []):
            requirement_id = exclusion.get("id")
            row = definition_index.get(requirement_id, {})
            if row.get("document") != capability["document"] or row.get("priority") != "MAY":
                raise ValueError(f"Only optional requirements of this capability may be excluded: {requirement_id}")
            if not isinstance(exclusion.get("reason"), str) or not exclusion["reason"].strip():
                raise ValueError(f"Optional requirement exclusion needs a reason: {requirement_id}")
            excluded[requirement_id] = exclusion["reason"]
    for capability in capabilities.values():
        own_exclusions = {item["id"] for item in capability.get("excluded_requirements", [])}
        if capability["selected"] and any(
                definition_index[key]["document"] == capability["document"] and key not in own_exclusions
                for key in excluded):
            raise ValueError(f"Conflicting optional requirement selection: {capability['id']}")
    applicable = {row["id"]: dict(row) for row in definitions
                  if row["document"] in selected_documents and row["id"] not in excluded}
    if not applicable:
        raise ValueError("Model has no applicable requirements")
    validate_parameters(board["parameters"], set(applicable))
    for capability in capabilities.values():
        validate_parameter_contract(root, capability, board["parameters"], applicable)
    validate_blocks(root, board.get("blocks", []), set(applicable))
    pinout = read_json(project_path(root, board["pinout"]))
    if pinout.get("subject") != identity:
        raise ValueError("Pinout subject does not match the selected board")
    validate_pinout(pinout, capabilities, board["parameters"])
    context_hash = digest({"board": board, "pinout": pinout})
    evidence = read_json(project_path(root, board["evidence"]))
    records = resolve_evidence(root, evidence, identity, applicable, context_hash)
    for requirement_id, requirement in applicable.items():
        record = records.get(requirement_id, {})
        requirement.update(requirement_sha256=requirement_digest(requirement),
                           evidence_status=record.get("status", "planned"),
                           evidence=record.get("artifact", "TBD"), waiver=record.get("waiver", "—"))
    for name, parameter in board["parameters"].items():
        if parameter["status"] == "validated" and any(
                applicable[key]["evidence_status"] != "verified" for key in parameter["requirements"]):
            raise ValueError(f"Validated parameter needs verified source requirements: {name}")
    operating_policies = resolve_operating_policies(root, board.get("operating_policies", []), identity, applicable)

    def dependency_closure(capability_id: str, trail: tuple[str, ...] = ()) -> set[str]:
        if capability_id in trail:
            raise ValueError(f"Capability dependency cycle: {' -> '.join(trail + (capability_id,))}")
        capability = capabilities[capability_id]
        result = {capability_id}
        for dependency in capability.get("depends_on", []):
            result.update(dependency_closure(dependency, trail + (capability_id,)))
        return result

    resolved_capabilities = []
    for capability in capabilities.values():
        resolved = dict(capability)
        resolved["requirements"] = [row["id"] for row in applicable.values()
                                    if row["document"] == capability["document"]]
        resolved["status"] = "not-selected"
        if capability["selected"]:
            if not resolved["requirements"]:
                raise ValueError(f"A selected capability needs its own applicable requirements: {capability['id']}")
            closure = dependency_closure(capability["id"])
            documents_in_closure = {capabilities[key]["document"] for key in closure}
            acceptance = [row for row in applicable.values() if row["document"] in documents_in_closure]
            resolved["acceptance_requirements"] = sorted(row["id"] for row in acceptance)
            resolved["status"] = capability_status(acceptance)
            unresolved = any(board["parameters"][name]["status"] != "validated"
                             for key in closure for name in capabilities[key].get("parameters", []))
            if resolved["status"] == "verified" and (unresolved or pinout["status"] != "allocated"):
                resolved["status"] = "proposed"
        resolved_capabilities.append(resolved)
    unselected = [{**definition_index[key], "applicability": "unselected", "exclusion_reason": reason,
                   "evidence_status": "not-applicable", "evidence": "—", "waiver": "—"}
                  for key, reason in sorted(excluded.items())]
    result = {"schema": "ufc-resolved-board/v1" if board["schema"] == "ufc-board/v1" else "engineering-resolved-board/v1", "subject": identity, "context_sha256": context_hash,
            "requirements": list(applicable.values()) + unselected, "capabilities": resolved_capabilities,
            "parameters": board["parameters"], "blocks": board.get("blocks", []), "pinout": pinout,
            "unselected_optional_requirements": excluded}
    if operating_policies:
        result["operating_policies"] = operating_policies
    return result
