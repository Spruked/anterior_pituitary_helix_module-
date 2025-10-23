"""
Anterior Helix Module

A Python module implementing the Anterior Pituitary Helix for ethical reasoning and decision-making.
"""

from .anterior_pituitary_helix import AnteriorPituitaryHelix
from .core_principles import (
    principle_non_contradiction,
    principle_sufficient_reason,
    principle_identity_preservation,
    principle_causal_consistency,
    derive_rational_constraints
)

__all__ = [
    "AnteriorPituitaryHelix",
    "principle_non_contradiction",
    "principle_sufficient_reason",
    "principle_identity_preservation",
    "principle_causal_consistency",
    "derive_rational_constraints"
]

__version__ = "1.0.0"