"""
Tests for export functionality and API responses.
"""

import unittest
import json
from anterior_helix_module.anterior_pituitary_helix import AnteriorPituitaryHelix
from anterior_helix_module.vault_loader import VaultLoader

class TestExports(unittest.TestCase):
    def setUp(self):
        self.helix = AnteriorPituitaryHelix(random_seed=42)

    def test_export_structure(self):
        """Test that exports have correct structure."""
        def test_action(inputs):
            return {"action_result": "success"}

        self.helix.add_main_logic(test_action)
        result = self.helix.execute({"test": True})

        # Check top-level structure
        self.assertIn("exports", result)
        self.assertIn("canonical", result["exports"])
        self.assertIn("a_priori", result["exports"]["canonical"])

        apriori = result["exports"]["canonical"]["a_priori"]
        self.assertIn("results", apriori)
        self.assertIn("principles", apriori)
        self.assertIn("constraints", apriori)
        self.assertIn("violations", apriori)
        self.assertIn("overall_coherence", apriori)

    def test_principle_exports(self):
        """Test that principles are properly exported."""
        result = self.helix.execute({"desire": 0.9, "aversion": 0.9})

        principles = result["exports"]["canonical"]["a_priori"]["principles"]
        self.assertIn("non_contradiction", principles)
        self.assertIn("sufficient_reason", principles)
        self.assertIn("identity_preservation", principles)
        self.assertIn("causal_consistency", principles)

        # For contradictory inputs, non_contradiction should not be satisfied
        self.assertFalse(principles["non_contradiction"]["satisfied"])

    def test_constraint_derivation(self):
        """Test that constraints are derived from principles."""
        from anterior_helix_module.core_principles import derive_rational_constraints

        principles = {
            "non_contradiction": {"satisfied": False},
            "sufficient_reason": {"satisfied": True},
            "identity_preservation": {"satisfied": False},
            "causal_consistency": {"satisfied": True}
        }

        constraints = derive_rational_constraints(principles)
        self.assertIn("AVOID_CONTRADICTORY_ACTIONS", constraints)
        self.assertIn("MAINTAIN_IDENTITY_CONSISTENCY", constraints)
        self.assertNotIn("REQUIRE_SUFFICIENT_REASON", constraints)

    def test_vault_loader(self):
        """Test vault loading functionality."""
        loader = VaultLoader()

        # Test loading non-existent vaults returns empty dict
        vault = loader.load_seed_vault()
        self.assertIsInstance(vault, dict)

        # Test config loading
        config = loader.config
        self.assertIn("reflection_vault_path", config)
        self.assertIn("seed_vault_path", config)

if __name__ == "__main__":
    unittest.main()