"""
Sacred Geometry Optimizer
Parameter helpers guided by golden ratio and fractal patterns.
"""

from __future__ import annotations

from typing import Dict, Any

from .golden_ratio import PHI


def apply_golden_guidance(config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Nudge parameters toward golden-ratio-aligned values.
    """
    cfg = dict(config)
    # Example mappings
    if "reverb_wet" in cfg:
        # Prefer around 0.2 ~ 0.3 (approx 1/PHI^2)
        target = 1.0 / (PHI * PHI)
        cfg["reverb_wet"] = float(0.5 * cfg["reverb_wet"] + 0.5 * target)
    if "delay_feedback" in cfg:
        # Prefer around 1/PHI (~0.618)
        target = 1.0 / PHI
        cfg["delay_feedback"] = float(0.5 * cfg["delay_feedback"] + 0.5 * target)
    if "fractal_eq_scale" in cfg:
        # Encourage stronger fractal influence
        cfg["fractal_eq_scale"] = float(min(1.0, 0.5 * cfg["fractal_eq_scale"] + 0.3))
    return cfg


