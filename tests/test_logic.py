"""
Tests for core logic functionality.
"""

import unittest
from anterior_helix_module.anterior_pituitary_helix import AnteriorPituitaryHelix
from anterior_helix_module.core_principles import (
    principle_non_contradiction,
    principle_sufficient_reason,
    derive_rational_constraints
)

class TestLogic(unittest.TestCase):
    def setUp(self):
        self.helix = AnteriorPituitaryHelix(random_seed=42)

    def test_action_registration(self):
        """Test registering actions."""
        def test_action(inputs):
            return "test_result"

        self.helix.add_main_logic(test_action)
        self.assertEqual(len(self.helix.helix_main), 1)

    def test_execution_with_conditions(self):
        """Test execution with conditions."""
        results = []

        def action1(inputs):
            results.append("action1")
            return "result1"

        def action2(inputs):
            results.append("action2")
            return "result2"

        self.helix.add_main_logic(action1, condition=lambda i: i.get("trigger1", False))
        self.helix.add_main_logic(action2, condition=lambda i: i.get("trigger2", False))

        # Test with trigger1
        self.helix.execute({"trigger1": True})
        self.assertIn("action1", results)
        self.assertNotIn("action2", results)

        # Reset results
        results.clear()

        # Test with trigger2
        self.helix.execute({"trigger2": True})
        self.assertNotIn("action1", results)
        self.assertIn("action2", results)

    def test_principle_integration(self):
        """Test that principles affect coherence."""
        # Normal inputs
        result1 = self.helix.execute({"desire": 0.5, "aversion": 0.1})
        coherence1 = result1["exports"]["canonical"]["a_priori"]["overall_coherence"]

        # Contradictory inputs
        result2 = self.helix.execute({"desire": 0.9, "aversion": 0.9})
        coherence2 = result2["exports"]["canonical"]["a_priori"]["overall_coherence"]

        # Coherence should be lower for contradictory inputs
        self.assertGreater(coherence1, coherence2)

    def test_epigenetic_memory(self):
        """Test that actions update epigenetic memory."""
        def memory_action(inputs):
            return "memory_test"

        self.helix.add_main_logic(memory_action)
        self.helix.execute({})

        self.assertIn("memory_action", self.helix.epigenetic_memory)
        self.assertEqual(self.helix.epigenetic_memory["memory_action"]["count"], 1)

if __name__ == "__main__":
    unittest.main()