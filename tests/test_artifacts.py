from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import validate_artifacts  # noqa: E402


class ArtifactValidationTests(unittest.TestCase):
    def test_all_validation_checks_pass(self) -> None:
        results = validate_artifacts.run_all_checks()
        self.assertEqual(len(results), 6)

    def test_every_requirement_is_traced(self) -> None:
        requirements = validate_artifacts.ids_in(
            ROOT / "docs" / "04-requirements.md", "FR"
        ) | validate_artifacts.ids_in(
            ROOT / "docs" / "07-non-functional-requirements.md", "NFR"
        )
        traced = {
            row["requirement_id"] for row in validate_artifacts.load_traceability()
        }
        self.assertEqual(requirements, traced)

    def test_sample_records_are_explicitly_fictional(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        self.assertIn("fictional", readme)
        self.assertIn("synthetic", readme)
        self.assertIn("does not represent professional", readme)


if __name__ == "__main__":
    unittest.main()

