"""
Probability Manipulation & Chance Control System
Manipulate probability and chance itself to guarantee desired outcomes.
"""

from .manipulation.probability_control import ProbabilityControlEngine
from .control.chance_control import ChanceControlEngine
from .prediction.outcome_guarantee import OutcomeGuaranteeEngine

__all__ = [
    "ProbabilityControlEngine",
    "ChanceControlEngine",
    "OutcomeGuaranteeEngine",
]




