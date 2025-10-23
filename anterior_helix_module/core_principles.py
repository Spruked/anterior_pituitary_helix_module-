"""
Core philosophical and logical principles for reasoning modules.
Includes:
	- Non-Contradiction
	- Sufficient Reason
	- Identity Preservation
	- Causal Consistency
Reusable for helix modules and other reasoning systems.
"""

from typing import Dict, Any, List

def principle_non_contradiction(inputs: Dict[str, Any]) -> Dict[str, Any]:
	"""
	Principle of Non-Contradiction:
	A cannot be both true and false in the same respect at the same time.
	Checks for logical contradictions in the input state.
	"""
	contradictions = []
	if inputs.get("desire", 0) > 0.8 and inputs.get("aversion", 0) > 0.8:
		contradictions.append("High desire and high aversion for same object")
	if inputs.get("certainty", 0) > 0.9 and inputs.get("doubt", 0) > 0.9:
		contradictions.append("High certainty and high doubt simultaneously")
	return {
		"satisfied": len(contradictions) == 0,
		"contradictions": contradictions,
		"principle": "non_contradiction"
	}

def principle_sufficient_reason(inputs: Dict[str, Any]) -> Dict[str, Any]:
	"""
	Principle of Sufficient Reason:
	Everything must have a sufficient reason or cause.
	Flags unexplained high values in the input state.
	"""
	unexplained = []
	for key, value in inputs.items():
		if isinstance(value, (int, float)) and abs(value) > 0.7 and key not in ["desire", "danger", "curiosity"]:
			unexplained.append(f"High value {value} for {key} without clear reason")
	return {
		"satisfied": len(unexplained) == 0,
		"unexplained_inputs": unexplained,
		"principle": "sufficient_reason"
	}

def principle_identity_preservation(recent_actions: List[str], threshold: int = 3) -> Dict[str, Any]:
	"""
	Principle of Identity Preservation:
	Maintain coherent identity across decisions.
	Checks for excessive diversity in recent actions.
	"""
	diversity = len(set(recent_actions))
	return {
		"satisfied": diversity <= threshold,
		"action_diversity": diversity,
		"principle": "identity_preservation"
	}

def principle_causal_consistency(expectation_history: List[float], regret_tension: float, min_history: int = 2, max_regret: float = 0.4) -> Dict[str, Any]:
	"""
	Principle of Causal Consistency:
	Maintain consistent cause-effect relationships.
	Checks if regret tension is within acceptable bounds.
	"""
	if len(expectation_history) < min_history:
		return {"satisfied": True, "principle": "causal_consistency"}
	return {
		"satisfied": regret_tension < max_regret,
		"regret_tension": regret_tension,
		"principle": "causal_consistency"
	}

def derive_rational_constraints(principles: Dict[str, Any]) -> List[str]:
	"""
	Derive action constraints from a priori principles.
	Returns a list of constraint strings based on which principles are violated.
	"""
	constraints = []
	if not principles.get("non_contradiction", {}).get("satisfied", True):
		constraints.append("AVOID_CONTRADICTORY_ACTIONS")
	if not principles.get("sufficient_reason", {}).get("satisfied", True):
		constraints.append("REQUIRE_SUFFICIENT_REASON")
	if not principles.get("identity_preservation", {}).get("satisfied", True):
		constraints.append("MAINTAIN_IDENTITY_CONSISTENCY")
	if not principles.get("causal_consistency", {}).get("satisfied", True):
		constraints.append("ENSURE_CAUSAL_PREDICTABILITY")
	return constraints
