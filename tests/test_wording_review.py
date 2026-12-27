# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic wording-level and baseline-preservation regression cases."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import family_srs
import validate_srs


class ModalWordingTests(unittest.TestCase):
    def warnings(self, summary):
        validator = validate_srs.Validator(Path("."), "compact")
        lines = ["| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |",
                 "|---|---|---|---|---|---|",
                 f"| R-TEST-001 | MUST | Test | {summary} | Synthetic fixture | I: fixture |"]
        tables = validate_srs.parse_tables(lines, validate_srs.compute_fence_mask(lines))
        validator.validate_requirement_tables(Path("synthetic.md"), tables)
        return validator.warnings

    def test_required_positive_and_negative_clauses_share_an_obligation_level(self):
        for summary in ("The fixture SHALL respond and SHALL NOT reset.",
                        "The fixture must respond and must not reset.",
                        "The fixture SHOULD respond and SHOULD NOT reset."):
            with self.subTest(summary=summary):
                self.assertFalse(self.warnings(summary))

    def test_real_mixed_levels_warn_in_either_case(self):
        for summary in ("The fixture MUST respond and MAY reset.",
                        "The fixture shall respond and should reset."):
            with self.subTest(summary=summary):
                self.assertTrue(any("mixes modal levels" in warning.message for warning in self.warnings(summary)))

    def test_vague_word_warning_remains_active(self):
        self.assertTrue(any("weak word" in warning.message
            for warning in self.warnings("The fixture shall provide appropriate protection.")))


class EditorialReviewTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="editorial-review-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.before = dict(id="R-TEST-001", priority="MUST", category="Test",
            summary="Synthetic original wording.", source="Synthetic source", verification="I: synthetic inspection")
        self.baseline = dict(baseline_commit="synthetic-commit", requirements=[dict(
            id="R-TEST-001", file="original.md", semantic_sha256=family_srs.digest(self.before))])
        self.current = [{**self.before, "summary": "Synthetic clarified wording.",
            "file": "current.md", "document": "docs/SRS/current.md", "scope": "shared"}]
        self.journal = dict(schema="engineering-requirement-editorials/v1", baseline_commit="synthetic-commit",
            changes=[dict(id="R-TEST-001", before=self.before, after_summary=self.current[0]["summary"],
                reason="Synthetic wording clarification", reviewer="Synthetic reviewer")])
        self.write("baseline.json", self.baseline)

    def write(self, name, value):
        (self.root / name).write_text(json.dumps(value), encoding="utf-8")

    def review(self):
        self.write("editorials.json", self.journal)
        return family_srs.reviewed_editorials(self.root, self.baseline, self.current, "editorials.json")

    def test_explicit_summary_only_edit_is_traced_in_crosswalk(self):
        self.review()
        report = family_srs.migration_report(self.root, self.current, baseline_path="baseline.json",
            editorial_changes_path="editorials.json")
        self.assertIn("Reviewed wording clarifications", report)
        self.assertIn("Synthetic wording clarification", report)

    def test_unrecorded_change_still_fails_preservation(self):
        with self.assertRaisesRegex(ValueError, "changed or disappeared"):
            family_srs.migration_report(self.root, self.current, baseline_path="baseline.json")

    def test_priority_source_and_verification_changes_cannot_use_editorial_path(self):
        for field in ("priority", "category", "source", "verification"):
            with self.subTest(field=field):
                original = self.current[0][field]
                self.current[0][field] = "Changed"
                with self.assertRaisesRegex(ValueError, "summary-only"):
                    self.review()
                self.current[0][field] = original

    def test_forged_original_cannot_replace_baseline(self):
        self.journal["changes"][0]["before"] = {**self.before, "summary": "Different original"}
        with self.assertRaisesRegex(ValueError, "differs from the baseline"):
            self.review()

    def test_stale_or_unknown_edit_rejected(self):
        self.journal["changes"][0]["after_summary"] = "Stale text"
        with self.assertRaisesRegex(ValueError, "summary-only"):
            self.review()
        self.journal["changes"][0]["id"] = "R-UNKNOWN-001"
        with self.assertRaisesRegex(ValueError, "unknown baseline"):
            self.review()

    def test_duplicate_or_unattributed_edit_rejected(self):
        self.journal["changes"].append(copy.deepcopy(self.journal["changes"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate editorial"):
            self.review()
        self.journal["changes"].pop()
        for field in ("reviewer", "reason"):
            original = self.journal["changes"][0][field]
            self.journal["changes"][0][field] = " "
            with self.assertRaisesRegex(ValueError, "Editorial change needs"):
                self.review()
            self.journal["changes"][0][field] = original

    def test_baseline_identity_must_match(self):
        self.journal["baseline_commit"] = "different-baseline"
        with self.assertRaisesRegex(ValueError, "baseline mismatch"):
            self.review()
