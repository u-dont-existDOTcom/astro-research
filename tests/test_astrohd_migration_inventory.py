"""Public/private boundary regressions for the migrated AstroHD package."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class PublicPrivateBoundaryTests(unittest.TestCase):
    def test_private_migration_inventory_is_not_public(self):
        self.assertFalse((ROOT / "docs/astrohd/MIGRATION_INVENTORY_20261121.json").exists())
        for rel in ("README.md", "docs/INDEX.md", "docs/astrohd/README.md", "tools/astrohd/README.md"):
            self.assertNotIn("MIGRATION_INVENTORY_20261121.json", (ROOT / rel).read_text(encoding="utf-8"))

    def test_person_derived_reports_are_not_public(self):
        forbidden = (
            "bounded_behavior_comparison_20261123.md",
            "full_grid_behavior_comparison_20261123.md",
            "person_specific_top_model_selection_20261205.md",
            "fixed_model_development_transfer_20261125.md",
            "transfer_observation_coverage_20261125.md",
            "multitradition_same_row_comparison_20261124.md",
        )
        for name in forbidden:
            self.assertFalse(any(p.name == name for p in (ROOT / "docs/astrohd").rglob("*")))

    def test_private_mastro_cohort_reports_are_not_public(self):
        for rel in (
            "docs/mastro/reanalysis-results.md",
            "docs/mastro/reanalysis-aggregate.json",
            "docs/mastro/source-corrections.md",
            "docs/mastro/source-corrections-aggregate.json",
            "docs/mastro/operating-guide.md",
            "docs/mastro/inversion-use-policy.md",
        ):
            self.assertFalse((ROOT / rel).exists(), rel)

if __name__ == "__main__":
    unittest.main()
