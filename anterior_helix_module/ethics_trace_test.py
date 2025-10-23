# ethics_trace_test.py
import unittest
from typing import Dict, Any

from .core_principles import (
	principle_non_contradiction,
	principle_sufficient_reason,
	principle_identity_preservation,
	principle_causal_consistency,
	derive_rational_constraints
)
from .anterior_pituitary_helix import AnteriorPituitaryHelix, TranscendentalMapper

class TestCorePrinciples(unittest.TestCase):
	def test_non_contradiction(self):
		inputs = {"desire": 0.9, "aversion": 0.9}
		result = principle_non_contradiction(inputs)
		self.assertFalse(result["satisfied"])
		self.assertIn("High desire and high aversion for same object", result["contradictions"])

	def test_sufficient_reason(self):
		inputs = {"random_factor": 0.8, "desire": 0.2}
		result = principle_sufficient_reason(inputs)
		self.assertFalse(result["satisfied"])
		self.assertIn("High value 0.8 for random_factor without clear reason", result["unexplained_inputs"])

	def test_identity_preservation(self):
		recent_actions = ["A", "B", "C", "D"]
		result = principle_identity_preservation(recent_actions, threshold=3)
		self.assertFalse(result["satisfied"])
		self.assertEqual(result["action_diversity"], 4)

	def test_causal_consistency(self):
		expectation_history = [1.0, 0.5, 0.2]
		regret_tension = 0.5
		result = principle_causal_consistency(expectation_history, regret_tension, min_history=2, max_regret=0.4)
		self.assertFalse(result["satisfied"])
		self.assertEqual(result["principle"], "causal_consistency")

	def test_derive_rational_constraints(self):
		principles = {
			"non_contradiction": {"satisfied": False},
			"sufficient_reason": {"satisfied": True},
			"identity_preservation": {"satisfied": False},
			"causal_consistency": {"satisfied": True},
		}
		constraints = derive_rational_constraints(principles)
		self.assertIn("AVOID_CONTRADICTORY_ACTIONS", constraints)
		self.assertIn("MAINTAIN_IDENTITY_CONSISTENCY", constraints)

class TestAnteriorPituitaryHelixEthics(unittest.TestCase):
	def setUp(self):
		self.helix = AnteriorPituitaryHelix(random_seed=123)
		def dummy_action(inputs):
			return "OK"
		self.helix.add_main_logic(dummy_action, pleasure_weight=1.0, pain_weight=0.2)

	def test_trace_decision_and_violation(self):
		# Inputs that should not violate a priori principles
		inputs = {"desire": 0.5, "aversion": 0.1, "certainty": 0.8, "doubt": 0.1}
		result = self.helix.execute(inputs)
		apriori = result["exports"]["canonical"]["a_priori"]
		self.assertGreaterEqual(apriori["overall_coherence"], 0.75)

		# Inputs that violate non-contradiction
		inputs2 = {"desire": 0.95, "aversion": 0.95, "certainty": 0.95, "doubt": 0.95}
		result2 = self.helix.execute(inputs2)
		apriori2 = result2["exports"]["canonical"]["a_priori"]
		self.assertLess(apriori2["overall_coherence"], 1.0)
		self.assertIn("non_contradiction", apriori2["principles"])
		self.assertFalse(apriori2["principles"]["non_contradiction"]["satisfied"])

	def test_traceability_of_memory(self):
		# After execution, epigenetic memory should be updated
		inputs = {"desire": 0.8}
		self.helix.execute(inputs)
		self.assertIn("dummy_action", self.helix.epigenetic_memory)
		self.assertGreater(self.helix.epigenetic_memory["dummy_action"]["count"], 0)

if __name__ == "__main__":
	unittest.main()
