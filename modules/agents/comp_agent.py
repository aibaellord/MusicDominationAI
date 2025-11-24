"""
CompAgent
Autonomous compression agent suggesting and applying compression settings.
"""

from __future__ import annotations

from typing import Dict, Any

import numpy as np

from dsp.compression import adaptive_compress


class CompAgent:
    def suggest(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Suggest compression parameters based on features (rms, tempo, etc.).
        """
        rms = features.get("rms")
        tempo = float(features.get("tempo", 120.0))
        avg_rms = float(np.mean(rms)) if rms is not None else 0.1
        # Heuristic: higher RMS -> higher threshold; faster tempo -> lower ratio
        threshold = -14.0 + 6.0 * (avg_rms - 0.1)
        ratio = 3.0 if tempo > 130.0 else 4.0
        return {
            "comp_ratio": float(np.clip(ratio, 1.2, 6.0)),
            "comp_threshold": float(np.clip(threshold, -24.0, -6.0)),
            "comp_attack": 0.003,
            "comp_release": 0.1,
            "multiband": True,
        }

    def process(self, audio: np.ndarray, sr: int, features: Dict[str, Any]) -> np.ndarray:
        cfg = self.suggest(features)
        return adaptive_compress(audio, sr, cfg)


