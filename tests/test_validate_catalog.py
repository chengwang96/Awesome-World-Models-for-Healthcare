from __future__ import annotations

import re
import unittest
from pathlib import Path

from scripts.validate_catalog import CatalogValidator, IssueFormValidator


ROOT = Path(__file__).resolve().parents[1]
README_TEXT = (ROOT / "README.md").read_text(encoding="utf-8")
ISSUE_FORM_TEXT = (
    ROOT / ".github" / "ISSUE_TEMPLATE" / "01-paper-suggestion.yml"
).read_text(encoding="utf-8")


class CatalogValidatorTests(unittest.TestCase):
    def validate(self, text: str) -> list[str]:
        return CatalogValidator(text).validate()

    def test_current_catalog_is_valid(self) -> None:
        self.assertEqual(self.validate(README_TEXT), [])

    def test_taxonomy_can_live_after_contents(self) -> None:
        marker = "### 🧬 Taxonomy"
        prefix, taxonomy_and_rest = README_TEXT.split(marker, 1)
        taxonomy = taxonomy_and_rest.split("\n---\n", 1)[0]
        moved = prefix + taxonomy_and_rest.split("\n---\n", 1)[1] + "\n---\n\n" + marker + taxonomy
        self.assertEqual(self.validate(moved), [])

    def test_missing_qualification_is_reported(self) -> None:
        mutated = README_TEXT.replace(
            "<summary>Why it qualifies</summary>", "<summary>Notes</summary>", 1
        )
        errors = self.validate(mutated)
        self.assertTrue(any("expected one Why it qualifies note" in error for error in errors))

    def test_empty_qualification_is_reported(self) -> None:
        mutated = re.sub(r"<p>[^<]+</p>", "<p></p>", README_TEXT, count=1)
        errors = self.validate(mutated)
        self.assertTrue(any("expected one Why it qualifies note" in error for error in errors))

    def test_unclosed_qualification_is_reported(self) -> None:
        mutated = README_TEXT.replace("  </details>", "", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("expected one Why it qualifies note" in error for error in errors))

    def test_legacy_qualification_is_valid(self) -> None:
        prefix, note = README_TEXT.split("  <details>\n", 1)
        block, suffix = note.split("  </details>", 1)
        explanation = block.split("<p>", 1)[1].split("</p>", 1)[0]
        mutated = prefix + "  > **Why it qualifies:** " + explanation + suffix
        self.assertEqual(self.validate(mutated), [])

    def test_missing_metadata_is_reported(self) -> None:
        mutated = README_TEXT.replace("  **Metadata:**", "  **Removed metadata:**", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("expected one exact Metadata line" in error for error in errors))

    def test_invalid_controlled_value_is_reported(self) -> None:
        mutated = README_TEXT.replace("`State: Physiology`", "`State: Galaxy`", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("invalid State values" in error for error in errors))

    def test_asset_mismatch_is_reported(self) -> None:
        mutated = README_TEXT.replace("`Assets: Code`", "`Assets: Paper only`", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("expected 'Code' from links" in error for error in errors))

    def test_topic_set_drift_is_reported(self) -> None:
        marker = "## 🧭 By Topic"
        before, topics = README_TEXT.split(marker, 1)
        first_topic = CatalogValidator.entries(topics)[0]
        altered_block = first_topic.block.replace(
            first_topic.title, "Altered Topic Title", 1
        )
        altered = topics.replace(first_topic.block, altered_block, 1)
        extra = "\n- (*arXiv'26*) **Extra Topic Title**\n  [[📝 Paper](https://example.com)]\n"
        errors = self.validate(before + extra + marker + altered)
        self.assertTrue(any("missing from By Topic" in error for error in errors))
        self.assertTrue(any("missing from main list" in error for error in errors))

    def test_duplicate_identifier_is_reported(self) -> None:
        main = README_TEXT.split("## 📝 World Model Papers", 1)[1].split(
            "## 🧭 By Topic", 1
        )[0]
        identifiers = list(dict.fromkeys(re.findall(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", main)))
        self.assertGreaterEqual(len(identifiers), 2)
        target, source = identifiers[:2]
        mutated = README_TEXT.replace(source, target, 1)
        errors = self.validate(mutated)
        self.assertTrue(any(f"Duplicate identifier arXiv:{target}" in error for error in errors))

    def test_missing_resource_category_is_reported(self) -> None:
        mutated = README_TEXT.replace("### Simulators", "### Tools", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("Resource categories differ" in error for error in errors))
        self.assertTrue(
            any("Resource category 'Simulators' has no entries" in error for error in errors)
        )


class IssueFormValidatorTests(unittest.TestCase):
    def validate(self, form: str) -> list[str]:
        return IssueFormValidator(README_TEXT, form).validate()

    def test_current_issue_form_is_valid(self) -> None:
        self.assertEqual(self.validate(ISSUE_FORM_TEXT), [])

    def test_taxonomy_drift_is_reported(self) -> None:
        mutated = ISSUE_FORM_TEXT.replace("        - Population", "        - Galaxy", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("field 'state' options differ" in error for error in errors))

    def test_missing_required_field_is_reported(self) -> None:
        mutated = ISSUE_FORM_TEXT.replace("    id: medical_task", "    id: removed_task", 1)
        errors = self.validate(mutated)
        self.assertTrue(any("missing field 'medical_task'" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
