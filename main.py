#!/usr/bin/env python3
"""
Main entrypoint for the Anterior Helix Module.

This script demonstrates the usage of the AnteriorPituitaryHelix class
for ethical reasoning and decision-making.
"""

import sys
import os
from typing import Dict, Any

# Add the module to path
sys.path.insert(0, os.path.dirname(__file__))

from anterior_helix_module.anterior_pituitary_helix import AnteriorPituitaryHelix
from anterior_helix_module.core_principles import (
    principle_non_contradiction,
    principle_sufficient_reason,
    principle_identity_preservation,
    principle_causal_consistency,
    derive_rational_constraints
)
from anterior_helix_module.vault_loader import VaultLoader
from anterior_helix_module.harmonizer_cb import HarmonizerCallback
from anterior_helix_module.trace_logger import TraceLogger

def example_action_approach(inputs: Dict[str, Any]) -> str:
	"""Action to approach something desirable."""
	desire = inputs.get("desire", 0)
	if desire > 0.7:
		return "APPROACH"
	return "NEUTRAL"

def example_action_avoid(inputs: Dict[str, Any]) -> str:
	"""Action to avoid something aversive."""
	aversion = inputs.get("aversion", 0)
	if aversion > 0.7:
		return "AVOID"
	return "NEUTRAL"

def example_action_learn(inputs: Dict[str, Any]) -> str:
	"""Action to learn from curiosity."""
	curiosity = inputs.get("curiosity", 0)
	if curiosity > 0.5:
		return "LEARN"
	return "IGNORE"

def main():
    """Main demonstration function."""
    print("🧠 Anterior Pituitary Helix Demonstration")
    print("=" * 50)

    # Initialize components
    vault_loader = VaultLoader("anterior_helix_module/config.json")
    harmonizer = HarmonizerCallback()
    logger = TraceLogger()

    # Load reflection vault
    reflection_vault = vault_loader.load_reflection_vault()

    # Create helix instance with loaded configuration
    helix = AnteriorPituitaryHelix(
        harmonizer_cb=harmonizer,
        reflection_vault_path=vault_loader.config["reflection_vault_path"],
        random_seed=42
    )

    # Register actions
    helix.add_main_logic(
        example_action_approach,
        condition=lambda i: i.get("desire", 0) > 0.5,
        pleasure_weight=1.0,
        pain_weight=0.2,
        a_priori_constraints=["AVOID_CONTRADICTORY_ACTIONS"]
    )

    helix.add_main_logic(
        example_action_avoid,
        condition=lambda i: i.get("aversion", 0) > 0.5,
        pleasure_weight=0.3,
        pain_weight=1.0,
        a_priori_constraints=["AVOID_CONTRADICTORY_ACTIONS"]
    )

    helix.add_main_logic(
        example_action_learn,
        condition=lambda i: i.get("curiosity", 0) > 0.3,
        pleasure_weight=0.8,
        pain_weight=0.1,
        a_priori_constraints=[]
    )

    # Test scenarios
    scenarios = [
        {"name": "High Desire", "inputs": {"desire": 0.9, "aversion": 0.1, "curiosity": 0.2}},
        {"name": "High Aversion", "inputs": {"desire": 0.1, "aversion": 0.9, "curiosity": 0.2}},
        {"name": "Contradictory", "inputs": {"desire": 0.9, "aversion": 0.9, "curiosity": 0.8}},
        {"name": "Curious", "inputs": {"desire": 0.3, "aversion": 0.2, "curiosity": 0.8}},
    ]

    for scenario in scenarios:
        print(f"\n📋 Scenario: {scenario['name']}")
        print(f"   Inputs: {scenario['inputs']}")

        result = helix.execute(scenario['inputs'])
        apriori = result["exports"]["canonical"]["a_priori"]

        print(f"   Results: {apriori.get('results', {})}")
        print(f"   Coherence: {apriori.get('overall_coherence', 'N/A'):.2f}")
        if apriori.get("violations"):
            print(f"   Violations: {apriori['violations']}")

    print("\n✅ Demonstration complete!")

if __name__ == "__main__":
	main()
