"""
MixAgent
Balances levels/EQ across stems with simple heuristics.
"""

from __future__ import annotations

from typing import Dict

import numpy as np

from dsp.eq import apply_parametric_eq


class MixAgent:
    def balance_levels(self, stems: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
        """
        Simple normalization per stem.
        """
        out = {}
        for name, y in stems.items():
            peak = float(np.max(np.abs(y)) + 1e-8)
            out[name] = (y / peak * 0.8).astype(np.float32)
        return out

    def apply_eq(self, stem: np.ndarray, sr: int, name: str) -> np.ndarray:
        """
        Apply coarse EQ by stem type.
        """
        bands = []
        if name == "vocals":
            bands = [{"f0": 3000.0, "q": 1.0, "gain_db": 2.0}]
        elif name == "drums":
            bands = [{"f0": 80.0, "q": 1.0, "gain_db": 2.0}]
        elif name == "bass":
            bands = [{"f0": 60.0, "q": 1.0, "gain_db": 2.0}]
        return apply_parametric_eq(stem, sr, bands) if bands else stem


