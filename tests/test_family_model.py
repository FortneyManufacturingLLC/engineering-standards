#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic contract fixtures for family model resolution, with no hardware evidence."""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import family_srs

import family_model as model


class ModelFixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="family-model-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.subject = {
            "model": "fixture", "pcb_revision": "test-pcb",
            "assembly_revision": "test-assembly", "assembly_variant": "synthetic",
        }
        self.inventory = []
        self.definitions = []
        self.board = {
            "schema": "engineering-board/v1", "id": "fixture", "identity": self.subject,
            "capabilities": [], "parameters": {}, "blocks": [],
            "pinout": "pinout.json", "evidence": "evidence.json",
        }
        self.pinout = {
            "schema": "engineering-model-pinout/v1", "subject": self.subject,
            "status": "allocated",
            "connectors": [{"id": "J1", "contact_count": 1, "pins": [
                {"number": 1, "capabilities": ["base"], "parameters": []},
            ]}],
            "groups": [{"id": "G1", "channel_count": 1, "pins": ["J1:1"]}],
        }
        self.evidence = {"schema": "engineering-evidence/v1", "subject": self.subject, "records": []}
        self.add_capability("base", "R-TEST-001", "MUST")

    def write_json(self, name, value):
        path = self.root / name
        path.write_text(json.dumps(value), encoding="utf-8")
        return path

    def add_capability(self, identity, requirement_id, priority, depends_on=()):
        document = f"{identity}.md"
        path = self.root / document
        path.write_text(f"# Synthetic {identity}\n", encoding="utf-8")
        self.inventory.append({"path": document, "scope": "shared"})
        self.definitions.append({
            "id": requirement_id, "priority": priority, "category": "Fixture",
            "summary": f"Synthetic requirement {requirement_id}", "source": "Test fixture",
            "verification": "I: synthetic fixture", "document": document,
        })
        capability = {
            "id": identity, "selected": True, "document": document,
            "specification_sha256": model.file_digest(path), "depends_on": list(depends_on),
            "parameters": [], "excluded_requirements": [],
        }
        self.board["capabilities"].append(capability)
        return capability

    def add_optional_requirement(self):
        row = copy.deepcopy(self.definitions[0])
        row.update(id="R-TEST-002", priority="MAY", summary="Optional synthetic feature")
        self.definitions.append(row)
        return row

    def parameter(self, value=5, status="target", kind="number"):
        return {"kind": kind, "value": value, "status": status, "unit": "V", "minimum": 0,
                "conditions": "Synthetic test condition", "requirements": ["R-TEST-001"]}

    def add_evidence(self, requirement_id="R-TEST-001", status="verified"):
        requirement = next(row for row in self.definitions if row["id"] == requirement_id)
        artifact = self.root / "synthetic-result.txt"
        artifact.write_text("Synthetic test result only\n", encoding="utf-8")
        record = {
            "requirement_id": requirement_id, "status": status,
            "requirement_sha256": model.requirement_digest(requirement),
            "context_sha256": model.digest({"board": self.board, "pinout": self.pinout}),
            "artifact": artifact.name, "artifact_sha256": model.file_digest(artifact),
            "procedure": "Synthetic test procedure", "conditions": "Synthetic fixture",
            "reviewer": "Unit test", "waiver": "Synthetic justified waiver",
        }
        self.evidence["records"].append(record)
        return record

    def resolve(self):
        self.write_json("pinout.json", self.pinout)
        self.write_json("evidence.json", self.evidence)
        return model.resolve_board(self.root, self.board, self.inventory, self.definitions)

    def capability(self, result, identity="base"):
        return next(row for row in result["capabilities"] if row["id"] == identity)

    def test_verified_fixture_resolves(self):
        self.add_evidence()
        self.assertEqual(self.capability(self.resolve())["status"], "verified")

    def operating_policy(self, **updates):
        policy = dict(schema="engineering-operating-policy/v1", id="synthetic-policy", subject=self.subject,
            application="synthetic application", status="proposed", requirements=["R-TEST-001"],
            conditions="Invented fixture only", verification="I/T: synthetic configuration and fault checks",
            configuration={"enabled": False, "timeout_ms": None})
        policy.update(updates)
        path = self.write_json("policy.json", policy)
        self.board["operating_policies"] = [{"path": path.name, "sha256": model.file_digest(path)}]
        return policy

    def test_controlled_policy_resolves_through_normal_model_entry(self):
        self.operating_policy()
        result = self.resolve()
        self.assertEqual(result["operating_policies"][0]["configuration"], {"enabled": False, "timeout_ms": None})
        self.assertIn("Operating policies", family_srs.model_markdown(result))

    def test_policy_edits_require_new_content_lock_and_evidence_context(self):
        policy = self.operating_policy()
        self.add_evidence()
        policy["configuration"]["enabled"] = True
        self.write_json("policy.json", policy)
        with self.assertRaisesRegex(ValueError, "content changed"):
            self.resolve()
        self.board["operating_policies"][0]["sha256"] = model.file_digest(self.root / "policy.json")
        with self.assertRaisesRegex(ValueError, "Stale evidence context"):
            self.resolve()

    def test_policy_subject_and_source_requirements_are_scoped(self):
        self.operating_policy(subject={**self.subject, "assembly_variant": "different"})
        with self.assertRaisesRegex(ValueError, "subject mismatch"):
            self.resolve()
        self.operating_policy(requirements=["R-UNKNOWN-001"])
        with self.assertRaisesRegex(ValueError, "unknown source requirements"):
            self.resolve()

    def test_verified_policy_requires_verified_source_evidence(self):
        self.operating_policy(status="verified")
        with self.assertRaisesRegex(ValueError, "verified source requirements"):
            self.resolve()
        self.add_evidence()
        self.assertEqual(self.resolve()["operating_policies"][0]["status"], "verified")

    def test_policy_rejects_nonfinite_or_empty_configuration_and_missing_review_context(self):
        for updates in ({"configuration": {}}, {"configuration": {"value": float("nan")}},
                        {"conditions": " "}, {"verification": " "}, {"application": " "}):
            with self.subTest(updates=updates):
                self.operating_policy(**updates)
                with self.assertRaises(ValueError):
                    self.resolve()

    def test_duplicate_policy_references_rejected(self):
        self.operating_policy()
        self.board["operating_policies"] *= 2
        with self.assertRaisesRegex(ValueError, "Duplicate operating policy reference"):
            self.resolve()

    def test_policy_verification_plan_change_requires_a_refreshed_lock(self):
        plan = self.root / "verification-plan.md"
        plan.write_text("Synthetic verification plan\n", encoding="utf-8")
        self.operating_policy(verification_sources=[{"path": plan.name, "sha256": model.file_digest(plan)}])
        self.resolve()
        plan.write_text("Changed synthetic verification plan\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "verification source changed"):
            self.resolve()

    def test_verified_evidence_requires_nonblank_text_metadata(self):
        for field in ("procedure", "conditions", "reviewer"):
            for value in (True, ["invalid"], {"invalid": "value"}, "  "):
                with self.subTest(field=field, value=value):
                    self.evidence["records"] = []
                    self.add_evidence()[field] = value
                    with self.assertRaisesRegex(ValueError, "Evidence needs"):
                        self.resolve()

    def test_waiver_requires_nonblank_text_rationale(self):
        self.definitions[0]["priority"] = "SHOULD"
        for value in (True, ["invalid"], "  "):
            with self.subTest(value=value):
                self.evidence["records"] = []
                self.add_evidence(status="waived")["waiver"] = value
                with self.assertRaisesRegex(ValueError, "Waiver needs"):
                    self.resolve()

    def test_dependency_cannot_verify_empty_child_specification(self):
        self.add_capability("child", "R-CHILD-001", "MUST", depends_on=["base"])
        self.definitions = self.definitions[:1]
        self.add_evidence()
        with self.assertRaisesRegex(ValueError, "own applicable requirements"):
            self.resolve()

    def test_custom_model_report_directory_keeps_evidence_link_valid(self):
        self.write_json("board.json", self.board)
        self.resolve()
        reports = SimpleNamespace(build_manifest=lambda *args: {},
            build_health=lambda *args: "", build_index=lambda *args: "")
        inventory = {"documents": self.inventory, "boards": ["board.json"]}
        with patch.object(family_srs, "load_definitions", return_value=([], self.definitions, [], [])):
            outputs, _ = family_srs.build_outputs(self.root, inventory, reports,
                config={"model_output_directory": "artifacts/models"})
        self.assertIn("[fixture](../artifacts/models/fixture/conformance.md)", outputs["docs/srs-evidence.md"])

    def test_evidence_subject_mismatch_rejected(self):
        self.evidence["subject"] = {**self.subject, "assembly_variant": "other"}
        with self.assertRaises(ValueError):
            self.resolve()

    def test_two_models_keep_shared_requirement_evidence_independent(self):
        self.add_evidence()
        first = self.resolve()
        self.assertEqual(self.capability(first)["status"], "verified")
        self.board["id"] = "second-fixture"
        self.board["identity"] = {**self.subject, "model": "second-fixture"}
        self.pinout["subject"] = self.board["identity"]
        self.evidence = {"schema": "engineering-evidence/v1", "subject": self.board["identity"], "records": []}
        second = self.resolve()
        self.assertEqual(self.capability(second)["status"], "proposed")
        self.assertEqual(first["requirements"][0]["id"], second["requirements"][0]["id"])
        self.assertNotEqual(first["context_sha256"], second["context_sha256"])
        self.evidence["records"] = [{
            "requirement_id": "R-TEST-001", "status": "verified",
            "requirement_sha256": first["requirements"][0]["requirement_sha256"],
            "context_sha256": first["context_sha256"], "artifact": "synthetic-result.txt",
            "artifact_sha256": model.file_digest(self.root / "synthetic-result.txt"),
            "procedure": "Synthetic copied record", "conditions": "Fixture only", "reviewer": "Unit test",
        }]
        with self.assertRaises(ValueError):
            self.resolve()

    def test_stale_evidence_hashes_rejected(self):
        for field in ("context_sha256", "requirement_sha256", "artifact_sha256"):
            with self.subTest(field=field):
                self.evidence["records"] = []
                self.add_evidence()[field] = "0" * 64
                with self.assertRaises(ValueError):
                    self.resolve()

    def test_changed_requirement_rejected(self):
        self.add_evidence()
        self.definitions[0]["summary"] = "Changed synthetic requirement"
        with self.assertRaises(ValueError):
            self.resolve()

    def test_changed_artifact_rejected(self):
        self.add_evidence()
        (self.root / "synthetic-result.txt").write_text("Changed fixture", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.resolve()

    def test_duplicate_evidence_rejected(self):
        self.add_evidence()
        self.evidence["records"].append(copy.deepcopy(self.evidence["records"][0]))
        with self.assertRaises(ValueError):
            self.resolve()

    def test_unknown_evidence_requirement_rejected(self):
        self.evidence["records"] = [{"requirement_id": "R-UNKNOWN-001", "status": "planned"}]
        with self.assertRaises(ValueError):
            self.resolve()

    def test_must_waiver_rejected(self):
        self.add_evidence(status="waived")
        with self.assertRaises(ValueError):
            self.resolve()

    def test_should_waiver_accepted(self):
        self.definitions[0]["priority"] = "SHOULD"
        self.add_evidence(status="waived")
        self.assertEqual(self.capability(self.resolve())["status"], "verified")

    def test_selected_optional_requirement_needs_acceptance(self):
        self.add_optional_requirement()
        self.add_evidence()
        self.assertEqual(self.capability(self.resolve())["status"], "proposed")
        self.add_evidence("R-TEST-002")
        self.assertEqual(self.capability(self.resolve())["status"], "verified")

    def test_unselected_optional_requirement_remains_visible(self):
        self.add_optional_requirement()
        self.board["capabilities"][0]["excluded_requirements"] = [
            {"id": "R-TEST-002", "reason": "Synthetic optional feature unselected"},
        ]
        self.add_evidence()
        result = self.resolve()
        self.assertEqual(self.capability(result)["status"], "verified")
        self.assertNotIn("R-TEST-002", self.capability(result)["requirements"])
        row = next(row for row in result["requirements"] if row["id"] == "R-TEST-002")
        self.assertEqual(row["applicability"], "unselected")

    def test_excluded_requirement_evidence_rejected(self):
        self.add_optional_requirement()
        self.board["capabilities"][0]["excluded_requirements"] = [
            {"id": "R-TEST-002", "reason": "Unselected fixture"},
        ]
        self.add_evidence("R-TEST-002")
        with self.assertRaises(ValueError):
            self.resolve()

    def test_excluding_must_rejected(self):
        self.board["capabilities"][0]["excluded_requirements"] = [
            {"id": "R-TEST-001", "reason": "Invalid exclusion fixture"},
        ]
        with self.assertRaises(ValueError):
            self.resolve()

    def test_conflicting_shared_optional_selection_rejected(self):
        self.add_optional_requirement()
        duplicate = copy.deepcopy(self.board["capabilities"][0])
        duplicate["id"] = "also-base"
        self.board["capabilities"].append(duplicate)
        self.board["capabilities"][0]["excluded_requirements"] = [
            {"id": "R-TEST-002", "reason": "Conflicting fixture selection"},
        ]
        with self.assertRaises(ValueError):
            self.resolve()

    def test_dependency_status_included(self):
        self.add_capability("child", "R-CHILD-001", "MUST", depends_on=["base"])
        self.add_evidence("R-CHILD-001")
        self.assertEqual(self.capability(self.resolve(), "child")["status"], "proposed")
        self.add_evidence(status="failed")
        self.assertEqual(self.capability(self.resolve(), "child")["status"], "failed")

    def test_dependency_unresolved_parameter_prevents_verified_child(self):
        self.add_capability("child", "R-CHILD-001", "MUST", depends_on=["base"])
        self.board["parameters"]["voltage"] = self.parameter(None, "unresolved")
        self.board["capabilities"][0]["parameters"] = ["voltage"]
        self.add_evidence()
        self.add_evidence("R-CHILD-001")
        result = self.resolve()
        self.assertEqual(self.capability(result)["status"], "proposed")
        self.assertEqual(self.capability(result, "child")["status"], "proposed")

    def test_dependency_cycle_rejected(self):
        self.add_capability("child", "R-CHILD-001", "MUST", depends_on=["base"])
        self.board["capabilities"][0]["depends_on"] = ["child"]
        with self.assertRaises(ValueError):
            self.resolve()

    def test_unresolved_bound_parameter_prevents_verified_capability(self):
        self.board["parameters"]["voltage"] = self.parameter(None, "unresolved")
        self.board["capabilities"][0]["parameters"] = ["voltage"]
        self.add_evidence()
        self.assertEqual(self.capability(self.resolve())["status"], "proposed")

    def test_validated_parameter_requires_verified_source(self):
        self.board["parameters"]["voltage"] = self.parameter(status="validated")
        self.board["capabilities"][0]["parameters"] = ["voltage"]
        with self.assertRaises(ValueError):
            self.resolve()
        self.add_evidence()
        self.assertEqual(self.capability(self.resolve())["status"], "verified")

    def test_duplicate_declared_identities_rejected(self):
        for field, container in (("capabilities", self.board),
                                 ("connectors", self.pinout), ("groups", self.pinout)):
            with self.subTest(field=field):
                original = copy.deepcopy(container[field])
                container[field].append(copy.deepcopy(container[field][0]))
                with self.assertRaises(ValueError):
                    self.resolve()
                container[field] = original

    def test_unallocated_pinout_prevents_verified_capability(self):
        self.pinout["status"] = "unallocated"
        self.pinout["connectors"][0]["pins"] = []
        self.pinout["groups"][0]["pins"] = []
        self.add_evidence()
        self.assertEqual(self.capability(self.resolve())["status"], "proposed")

    def test_pinout_subject_mismatch_rejected(self):
        self.pinout["subject"] = {**self.subject, "pcb_revision": "other"}
        with self.assertRaises(ValueError):
            self.resolve()

    def test_invalid_group_sizes_rejected(self):
        for count in (-1, 0, True, "1", 1.5):
            with self.subTest(count=count):
                self.pinout["status"] = "unallocated"
                self.pinout["groups"][0].update(channel_count=count, pins=[])
                with self.assertRaises(ValueError):
                    self.resolve()

    def test_allocated_group_cannot_be_empty(self):
        self.pinout["groups"][0]["pins"] = []
        with self.assertRaises(ValueError):
            self.resolve()

    def test_duplicate_physical_pin_rejected(self):
        self.pinout["connectors"][0]["pins"] *= 2
        with self.assertRaises(ValueError):
            self.resolve()

    def test_pin_number_types_and_bounds_rejected(self):
        for number in (True, 0, 2, "1", 1.1):
            with self.subTest(number=number):
                self.pinout["connectors"][0]["pins"][0]["number"] = number
                with self.assertRaises(ValueError):
                    self.resolve()

    def test_duplicate_group_pin_reference_rejected(self):
        self.pinout["groups"][0].update(channel_count=2, pins=["J1:1", "J1:1"])
        with self.assertRaises(ValueError):
            self.resolve()

    def test_pin_cannot_join_two_groups(self):
        self.pinout["groups"].append({"id": "G2", "channel_count": 1, "pins": ["J1:1"]})
        with self.assertRaises(ValueError):
            self.resolve()

    def test_unknown_group_pin_reference_rejected(self):
        self.pinout["groups"][0]["pins"] = ["J1:2"]
        with self.assertRaises(ValueError):
            self.resolve()

    def test_duplicate_capability_and_parameter_refs_rejected(self):
        self.board["parameters"]["voltage"] = self.parameter()
        pin = self.pinout["connectors"][0]["pins"][0]
        for field, values in (("capabilities", ["base", "base"]),
                              ("parameters", ["voltage", "voltage"])):
            with self.subTest(field=field):
                saved = copy.deepcopy(pin)
                pin[field] = values
                with self.assertRaises(ValueError):
                    self.resolve()
                pin.clear()
                pin.update(saved)

    def test_stale_specification_rejected(self):
        (self.root / "base.md").write_text("Changed specification\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.resolve()

    def test_specification_hash_line_endings_stable(self):
        path = self.root / "base.md"
        path.write_bytes(b"# Synthetic base\r\n")
        self.assertEqual(self.board["capabilities"][0]["specification_sha256"], model.file_digest(path))
        self.resolve()

    def add_fixed_parameter_contract(self):
        capability = self.board["capabilities"][0]
        self.board["parameters"]["voltage"] = self.parameter()
        capability["parameters"] = ["voltage"]
        contract = {
            "schema": "engineering-parameter-constraints/v1", "specification": capability["document"],
            "specification_sha256": capability["specification_sha256"],
            "parameters": {"voltage": {"kind": "number", "unit": "V", "equals": 5,
                                       "requirements": ["R-TEST-001"]}},
        }
        path = self.write_json("constraints.json", contract)
        capability["parameter_contract"] = {"path": path.name, "sha256": model.file_digest(path)}
        return contract

    def test_fixed_parameter_contract_accepts_compatible_value(self):
        self.add_fixed_parameter_contract()
        self.resolve()

    def test_shared_parameter_contract_rejects_invalid_numeric_constraints(self):
        invalid = [("maximum", float("nan")), ("minimum", float("inf")),
                   ("maximum", True), ("equals", [5, float("nan")]),
                   ("minimum", [0]), ("covers", [0, float("inf")]),
                   ("covers", [10, 0]), ("covers", [0]), ("covers", 5)]
        for field, value in invalid:
            with self.subTest(field=field, value=value):
                contract = self.add_fixed_parameter_contract()
                constraint = contract["parameters"]["voltage"]
                constraint.pop("equals")
                constraint[field] = value
                path = self.write_json("constraints.json", contract)
                self.board["capabilities"][0]["parameter_contract"]["sha256"] = model.file_digest(path)
                with self.assertRaisesRegex(ValueError, "Shared parameter"):
                    self.resolve()

    def test_shared_parameter_contract_rejects_reversed_bounds_even_when_unresolved(self):
        contract = self.add_fixed_parameter_contract()
        contract["parameters"]["voltage"].update(minimum=10, maximum=0)
        path = self.write_json("constraints.json", contract)
        self.board["capabilities"][0]["parameter_contract"]["sha256"] = model.file_digest(path)
        self.board["parameters"]["voltage"].update(value=None, status="unresolved")
        with self.assertRaisesRegex(ValueError, "bounds are reversed"):
            self.resolve()

    def test_shared_parameter_sources_must_be_in_model_parameter_provenance(self):
        self.add_fixed_parameter_contract()
        self.add_optional_requirement()
        self.board["parameters"]["voltage"].update(status="validated", requirements=["R-TEST-002"])
        self.add_evidence()
        self.add_evidence("R-TEST-002")
        with self.assertRaisesRegex(ValueError, "omits shared contract source requirements"):
            self.resolve()
        self.board["parameters"]["voltage"]["requirements"].append("R-TEST-001")
        self.evidence["records"] = []
        self.add_evidence()
        self.add_evidence("R-TEST-002")
        self.assertEqual(self.capability(self.resolve())["status"], "verified")

    def test_fixed_parameter_contract_rejects_incompatible_value(self):
        self.add_fixed_parameter_contract()
        self.board["parameters"]["voltage"]["value"] = 12
        with self.assertRaises(ValueError):
            self.resolve()

    def test_fixed_parameter_contract_rejects_wrong_unit(self):
        self.add_fixed_parameter_contract()
        self.board["parameters"]["voltage"]["unit"] = "A"
        with self.assertRaises(ValueError):
            self.resolve()

    def test_fixed_parameter_contract_rejects_changed_contract(self):
        contract = self.add_fixed_parameter_contract()
        contract["parameters"]["voltage"]["equals"] = 12
        self.write_json("constraints.json", contract)
        with self.assertRaises(ValueError):
            self.resolve()

    def test_fixed_parameter_contract_requires_capability_binding(self):
        self.add_fixed_parameter_contract()
        self.board["capabilities"][0]["parameters"] = []
        with self.assertRaises(ValueError):
            self.resolve()

    def test_fixed_parameter_contract_allows_unresolved_draft(self):
        self.add_fixed_parameter_contract()
        self.board["parameters"]["voltage"].update(value=None, status="unresolved")
        self.assertEqual(self.capability(self.resolve())["status"], "proposed")

    def test_inventory_required_parameter_contract_cannot_be_omitted(self):
        self.add_fixed_parameter_contract()
        self.inventory[0]["parameter_contract"] = "constraints.json"
        for reference in (None, {}):
            with self.subTest(reference=reference):
                self.board["capabilities"][0]["parameter_contract"] = reference
                with self.assertRaises(ValueError):
                    self.resolve()

    def test_fixed_parameter_contract_requires_matching_specification(self):
        contract = self.add_fixed_parameter_contract()
        contract["specification_sha256"] = "0" * 64
        path = self.write_json("constraints.json", contract)
        self.board["capabilities"][0]["parameter_contract"]["sha256"] = model.file_digest(path)
        with self.assertRaises(ValueError):
            self.resolve()

    def test_parameter_numeric_type_validation(self):
        invalid = [("number", True), ("number", "5"), ("number", float("nan")),
                   ("number", float("inf")), ("number", -1), ("integer", 1.5),
                   ("range", [3, 1]), ("range", [1]), ("set", []),
                   ("set", [1, 1]), ("set", [True, 2])]
        for kind, value in invalid:
            with self.subTest(kind=kind, value=value):
                with self.assertRaises(ValueError):
                    model.validate_parameters({"voltage": self.parameter(value, kind=kind)}, {"R-TEST-001"})

    def test_parameter_valid_shapes(self):
        for kind, value in (("number", 0), ("integer", 2), ("range", [0, 5]), ("set", [3.3, 5])):
            with self.subTest(kind=kind):
                model.validate_parameters({"voltage": self.parameter(value, kind=kind)}, {"R-TEST-001"})

    def test_signed_range_without_minimum_is_valid(self):
        parameter = self.parameter([-2, 5], kind="range")
        del parameter["minimum"]
        model.validate_parameters({"offset": parameter}, {"R-TEST-001"})

    def test_parameter_explicit_bounds_enforced(self):
        for value in (0, 6):
            with self.subTest(value=value):
                parameter = self.parameter(value)
                parameter.update(minimum=1, maximum=5)
                with self.assertRaises(ValueError):
                    model.validate_parameters({"voltage": parameter}, {"R-TEST-001"})

    def test_parameter_text_fields_and_duplicate_sources_rejected(self):
        for field, value in (("unit", True), ("conditions", True),
                             ("requirements", ["R-TEST-001", "R-TEST-001"])):
            with self.subTest(field=field):
                parameter = self.parameter()
                parameter[field] = value
                with self.assertRaises(ValueError):
                    model.validate_parameters({"voltage": parameter}, {"R-TEST-001"})

    def test_malformed_index_items_raise_validation_error(self):
        for value in (None, {}, [None], ["item"]):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    model.unique_index(value, "id", "fixture")

    def test_path_escape_rejected(self):
        with self.assertRaises(ValueError):
            model.project_path(self.root, "../outside.txt")

    def test_read_json_requires_object(self):
        path = self.root / "array.json"
        path.write_text("[]", encoding="utf-8")
        with self.assertRaises(ValueError):
            model.read_json(path)

    def test_stale_block_contract_and_artifact_rejected(self):
        source = self.root / "block-source.txt"
        source.write_text("Synthetic block\n", encoding="utf-8")
        contract = {"schema": "engineering-block/v1", "id": "synthetic-block", "revision": "test-1",
                    "status": "released", "populations": ["synthetic"],
                    "conditions": "Synthetic block integration condition",
                    "integration": "Synthetic board integration procedure",
                    "requirements": ["R-TEST-001"],
                    "artifacts": [{"path": source.name, "sha256": model.file_digest(source)}]}
        contract_path = self.write_json("block.json", contract)
        block = {"instance": "fixture-1", "contract": contract_path.name,
                 "contract_sha256": model.file_digest(contract_path), "population": "synthetic"}
        model.validate_blocks(self.root, [block], {"R-TEST-001"})
        wrong_population = copy.deepcopy(block)
        wrong_population["population"] = "unknown-population"
        with self.assertRaises(ValueError):
            model.validate_blocks(self.root, [wrong_population], {"R-TEST-001"})
        stale = copy.deepcopy(block)
        stale["contract_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            model.validate_blocks(self.root, [stale], {"R-TEST-001"})
        source.write_text("Changed synthetic block\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            model.validate_blocks(self.root, [block], {"R-TEST-001"})


class InventoryFixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="family-inventory-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.srs = self.root / "docs/SRS"
        self.srs.mkdir(parents=True)
        (self.srs / "listed.md").write_text("# Synthetic document\n", encoding="utf-8")
        self.inventory = {"schema": "engineering-srs-inventory/v1", "documents": [
            {"path": "docs/SRS/listed.md", "scope": "shared"},
        ], "artifacts": [], "boards": [], "previews": []}
        self.validator = SimpleNamespace(
            errors=[], warnings=[], validate_file=lambda path: None,
            validate_links=lambda path, lines, mask: None,
        )
        self.validator_module = SimpleNamespace(
            Validator=lambda root, profile: self.validator,
            compute_fence_mask=lambda lines: [False] * len(lines),
        )
        self.reports = SimpleNamespace(
            parse_requirements=lambda text, *args, **kwargs: [object()] if "R-UNLISTED-001" in text else [],
            compute_fence_mask=lambda lines: [False] * len(lines),
            first_h1=lambda lines, mask: lines[0].removeprefix("# ") if lines else None,
            STATUS_RES=[],
            OPTION_NAME_RE=re.compile(r"^\d+-O\d+", re.IGNORECASE),
        )

    def load(self):
        return family_srs.load_definitions(self.root, self.inventory, self.reports, self.validator_module)

    def test_missing_requirement_document_inventory_rejected(self):
        (self.srs / "unlisted.md").write_text("R-UNLISTED-001", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.load()

    def test_duplicate_document_inventory_rejected(self):
        self.inventory["documents"] *= 2
        with self.assertRaises(ValueError):
            self.load()

    def test_inventory_missing_file_rejected(self):
        self.inventory["documents"][0]["path"] = "docs/SRS/missing.md"
        with self.assertRaises((OSError, ValueError)):
            self.load()

    def test_duplicate_artifact_inventory_rejected(self):
        self.inventory["artifacts"] = ["docs/SRS/01-ADR-001-Fixture.md"] * 2
        with self.assertRaises(ValueError):
            self.load()

    def test_unlisted_decision_or_option_rejected(self):
        for filename in ("01-ADR-001-Fixture.md", "01-O1-Fixture.md"):
            with self.subTest(filename=filename):
                path = self.srs / filename
                path.write_text("# Synthetic artifact\n", encoding="utf-8")
                with self.assertRaises(ValueError):
                    self.load()
                path.unlink()


if __name__ == "__main__":
    unittest.main()
