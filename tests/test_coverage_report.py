# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic numeric, resource-allocation and source-lock regression cases."""
import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import coverage_report as coverage

class NumericCoverageTests(unittest.TestCase):
    def test_minimum_demand_does_not_establish_upper_bound_fit(self):
        source = dict(value=20, unit="mA", kind="minimum_input_drive")
        target = dict(value=1, unit="A", status="target")
        self.assertEqual(coverage.numeric_comparison(source, target, "at-most")["status"], "unresolved")
        source["value"] = 2000
        self.assertEqual(coverage.numeric_comparison(source, target, "at-most")["status"], "target-gap")

    def test_malformed_numeric_shapes_and_nonfinite_values_rejected(self):
        invalid = [(True, 1, "at-most"), (float("nan"), 1, "at-most"),
                   (1, float("inf"), "at-most"), ([], 1, "at-most"),
                   ([2, 1], 3, "at-most"), (1, [0, 5], "at-most"),
                   ([0, 1], 5, "inside"), ([0, 1], [0], "inside"),
                   ([0, 1], [5, 0], "inside"), (1, [12, 24], "model-options-in-range"),
                   ([0, 30], 12, "model-options-in-range")]
        for value, target, relation in invalid:
            with self.subTest(value=value, target=target, relation=relation):
                with self.assertRaises(ValueError):
                    coverage.numeric_comparison(dict(value=value, unit="A", kind="published"),
                        dict(value=target, unit="A", status="target"), relation)

    def test_unknown_quantity_cannot_hide_unknown_comparison_relation(self):
        with self.assertRaisesRegex(ValueError, "Unknown coverage comparison relation"):
            coverage.numeric_comparison(dict(value=None, unit="A", kind="unknown"),
                dict(value=1, unit="A", status="target"), "misspelled")

    def test_current_units_preserve_published_startup_gap(self):
        source = dict(value=11500, unit="mA", kind="startup_maximum")
        target = dict(value=1, unit="A", status="target")
        self.assertEqual(coverage.numeric_comparison(source, target, "at-most")["status"], "target-gap")

    def test_unknown_current_stays_unresolved(self):
        source = dict(value=None, unit="A", kind="startup_unknown")
        target = dict(value=1, unit="A", status="target")
        self.assertEqual(coverage.numeric_comparison(source, target, "at-most")["status"], "unresolved")

    def test_twelve_and_twenty_four_volt_options_are_separate(self):
        source = dict(value=[18, 30], unit="V", kind="operating_range")
        target = dict(value=[12, 24], unit="V", status="target")
        result = coverage.numeric_comparison(source, target, "model-options-in-range")
        self.assertEqual(result["status"], "partial-target-envelope")
        self.assertIn("outside [12]", result["reason"])

    def test_ten_volt_signal_exceeds_precision_target(self):
        source = dict(value=[0, 10], unit="V", kind="published_signal")
        target = dict(value=[0, 5], unit="V", status="target")
        self.assertEqual(coverage.numeric_comparison(source, target, "inside")["status"], "target-gap")

    def test_incompatible_dimensions_rejected(self):
        with self.assertRaisesRegex(ValueError, "compatible units"):
            coverage.numeric_comparison(dict(value=1, unit="V", kind="published"), dict(value=1, unit="A"), "at-most")

class ScenarioCoverageTests(unittest.TestCase):
    def setUp(self):
        self.cases = {"pair": dict(id="pair", channels_per_instance=2, candidate_channels=["CH01", "CH02"])}
        self.scenario = dict(id="example", allocations=[dict(case_id="pair", channels=["CH01", "CH02"])])

    def test_complete_pair_preserved(self):
        self.assertEqual(coverage.validate_scenario(self.scenario, self.cases, {"CH01", "CH02"}), ["CH01", "CH02"])

    def test_missing_pair_member_rejected(self):
        self.scenario["allocations"][0]["channels"].pop()
        with self.assertRaisesRegex(ValueError, "Incomplete resource group"):
            coverage.validate_scenario(self.scenario, self.cases, {"CH01", "CH02"})

    def test_double_booking_rejected(self):
        self.scenario["allocations"].append(copy.deepcopy(self.scenario["allocations"][0]))
        with self.assertRaisesRegex(ValueError, "Conflicting channel use"):
            coverage.validate_scenario(self.scenario, self.cases, {"CH01", "CH02"})

    def test_candidate_pool_cannot_be_bypassed(self):
        self.scenario["allocations"][0]["channels"][1] = "CH03"
        with self.assertRaisesRegex(ValueError, "outside candidate channels"):
            coverage.validate_scenario(self.scenario, self.cases, {"CH01", "CH02", "CH03"})

class CoverageSourceTests(unittest.TestCase):
    def test_changed_catalog_commit_rejected(self):
        with patch.object(coverage.subprocess, "check_output", return_value="changed\n"):
            with self.assertRaisesRegex(ValueError, "locked commit"):
                coverage.locked_json("unused", dict(commit="expected", repository="example"), "data/boards.json")

    def test_changed_catalog_hash_rejected(self):
        lock = dict(commit="expected", repository="example", files={"data/boards.json": "incorrect"})
        with patch.object(coverage.subprocess, "check_output", side_effect=["expected\n", b"{}"]):
            with patch.object(coverage.subprocess, "run"):
                with self.assertRaisesRegex(ValueError, "Catalog hash differs"):
                    coverage.locked_json("unused", lock, "data/boards.json")


class CoverageReportTests(unittest.TestCase):
    def setUp(self):
        fixture = Path(__file__).resolve().parents[1] / "examples/family"
        def read(name):
            return json.loads((fixture / name).read_text(encoding="utf-8"))
        self.plan = read("coverage-plan.json")
        self.model = read("model.json")
        self.pinout = read("pinout.json")
        self.boards = read("board-catalog.json")
        self.equipment = read("equipment-catalog.json")
        self.registry = read("registry.json")

    def report(self):
        return coverage.build_report(self.plan, self.model, self.pinout,
            self.boards, self.equipment, self.registry)

    def test_synthetic_report_preserves_case_and_source(self):
        report = self.report()
        self.assertEqual(report["cases"][0]["numeric_status"], "target-gap")
        self.assertEqual(report["cases"][0]["equipment_evidence"][0]["id"], "SYNTHETIC-LOAD")

    def test_pinout_subject_cannot_be_borrowed_from_another_assembly(self):
        self.pinout["subject"]["assembly_variant"] = "different-assembly"
        with self.assertRaisesRegex(ValueError, "pinout subject"):
            self.report()

    def test_invalid_or_duplicate_pinout_groups_rejected(self):
        for value in (-1, 0, True, 1.5):
            with self.subTest(value=value):
                self.pinout["groups"][0]["channel_count"] = value
                with self.assertRaisesRegex(ValueError, "positive channel count"):
                    self.report()
        self.pinout["groups"][0]["channel_count"] = 2
        self.pinout["groups"].append(copy.deepcopy(self.pinout["groups"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate coverage pinout group"):
            self.report()

    def test_duplicate_source_and_scenario_identities_rejected(self):
        for records in (self.boards["records"], self.equipment["records"],
                        self.registry["capabilities"], self.plan["scenarios"]):
            with self.subTest(identity=records[0]["id"]):
                records.append(copy.deepcopy(records[0]))
                with self.assertRaisesRegex(ValueError, "Duplicate"):
                    self.report()
                records.pop()

    def test_numeric_evidence_cannot_use_unrelated_equipment(self):
        unrelated = copy.deepcopy(self.equipment["records"][0])
        unrelated["id"] = "UNRELATED"
        self.equipment["records"].append(unrelated)
        self.plan["cases"][0]["numeric_checks"][0]["equipment"] = "UNRELATED"
        with self.assertRaisesRegex(ValueError, "unrelated equipment"):
            self.report()

    def test_resource_count_requires_nonnegative_integer(self):
        for value in (-1, True, 1.5):
            with self.subTest(value=value):
                self.plan["cases"][0]["channels_per_instance"] = value
                with self.assertRaisesRegex(ValueError, "nonnegative resource count"):
                    self.report()

    def test_dedicated_transport_case_can_use_no_field_channels(self):
        self.plan["cases"][0].update(channels_per_instance=0, candidate_channels=[])
        for channel in self.plan["channels"]:
            channel["case_ids"] = []
        self.plan["scenarios"][0]["allocations"][0]["channels"] = []
        report = self.report()
        self.assertEqual(report["scenarios"][0]["used_channels"], [])

    def test_duplicate_candidate_reference_rejected(self):
        self.plan["cases"][0]["candidate_channels"].append("IO1")
        with self.assertRaisesRegex(ValueError, "Duplicate reference"):
            self.report()
