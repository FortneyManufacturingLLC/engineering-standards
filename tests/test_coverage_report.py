# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic numeric, resource-allocation and source-lock regression cases."""
import copy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import coverage_report as coverage

class NumericCoverageTests(unittest.TestCase):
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
