"""
Module 3.2: Gain Stage Optimizer
Optimal gain staging with information preservation
"""

from __future__ import annotations

from typing import Dict
import numpy as np
import logging

from ai.information.optimal_processing import InformationPreserver

logger = logging.getLogger(__name__)


class GainStageOptimizer:
    """
    Optimize gain staging to preserve information.
    """
    
    def __init__(self):
        self.info_preserver = InformationPreserver()
    
    def optimize_gains(
        self,
        stems: Dict[str, np.ndarray],
        target_lufs: float = -14.0,
    ) -> Dict[str, float]:
        """
        Optimize gain for each stem.
        
        Returns:
            Dictionary of stem_name -> optimal_gain
        """
        gains = {}
        
        for stem_name, audio in stems.items():
            # Calculate optimal gain to preserve information
            optimal_gain = self._calculate_optimal_gain(audio, target_lufs)
            gains[stem_name] = optimal_gain
        
        return gains
    
    def _calculate_optimal_gain(
        self,
        audio: np.ndarray,
        target_lufs: float,
    ) -> float:
        """Calculate optimal gain using information theory"""
        # Calculate current LUFS
        from dsp.psychoacoustics import lufs_integrated
        current_lufs = lufs_integrated(audio, 44100) or -20.0
        
        # Calculate gain adjustment
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        
        # Limit to preserve information
        gain_linear = np.clip(gain_linear, 0.1, 3.0)
        
        return float(gain_linear)






