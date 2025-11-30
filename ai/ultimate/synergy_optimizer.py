"""
Synergy Optimizer
Optimize synergy between all 5 revolutionary systems.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class SynergyResult:
    """Result of synergy optimization."""
    audio: np.ndarray
    synergy_score: float
    system_contributions: Dict[str, float]
    amplification_factor: float


class SynergyOptimizer:
    """
    Optimize synergy between revolutionary systems.
    
    The whole is greater than the sum of its parts.
    Five systems together create synergy that none alone can achieve.
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Synergy Optimizer."""
        self.sr = sr
        
        # System contribution weights (will be optimized)
        self.system_weights = {
            'quantum': 1.0 / PHI,
            'consciousness': 1.0 / (PHI ** 2),
            'temporal': 1.0 / (PHI ** 3),
            'collective': 1.0 / (PHI ** 4),
            'reality': 1.0 / (PHI ** 5),
        }
        
        logger.info("SynergyOptimizer initialized")
    
    def optimize_synergy(
        self,
        system_outputs: Dict[str, np.ndarray],
        target_synergy: float = 0.95,
    ) -> SynergyResult:
        """
        Optimize synergy between system outputs.
        
        Args:
            system_outputs: Dict of system_name -> processed audio
            target_synergy: Target synergy score
            
        Returns:
            SynergyResult with synergistic output
        """
        if not system_outputs:
            return SynergyResult(np.array([]), 0.0, {}, 1.0)
        
        # Normalize weights
        total_weight = sum(self.system_weights.get(k, 0.1) for k in system_outputs.keys())
        normalized_weights = {
            k: self.system_weights.get(k, 0.1) / total_weight
            for k in system_outputs.keys()
        }
        
        # Initial blend
        first_audio = next(iter(system_outputs.values()))
        result = np.zeros_like(first_audio, dtype=np.float64)
        
        for system_name, audio in system_outputs.items():
            weight = normalized_weights[system_name]
            result += weight * audio
        
        # Measure initial synergy
        initial_synergy = self._measure_synergy(result, system_outputs)
        
        # Iteratively optimize
        best_synergy = initial_synergy
        best_result = result.copy()
        
        for iteration in range(20):
            # Try different weight adjustments
            for system_name in system_outputs.keys():
                for delta in [0.1, -0.1, 0.05, -0.05]:
                    # Adjust weight
                    test_weights = normalized_weights.copy()
                    test_weights[system_name] *= (1 + delta)
                    
                    # Renormalize
                    total = sum(test_weights.values())
                    test_weights = {k: v / total for k, v in test_weights.items()}
                    
                    # Blend with new weights
                    test_result = np.zeros_like(first_audio, dtype=np.float64)
                    for name, audio in system_outputs.items():
                        test_result += test_weights[name] * audio
                    
                    # Measure synergy
                    test_synergy = self._measure_synergy(test_result, system_outputs)
                    
                    if test_synergy > best_synergy:
                        best_synergy = test_synergy
                        best_result = test_result.copy()
                        normalized_weights = test_weights.copy()
            
            if best_synergy >= target_synergy:
                break
        
        # Calculate amplification factor
        amplification = best_synergy / (initial_synergy + 1e-10)
        
        return SynergyResult(
            audio=best_result.astype(np.float32),
            synergy_score=best_synergy,
            system_contributions=normalized_weights,
            amplification_factor=amplification,
        )
    
    def _measure_synergy(
        self,
        combined: np.ndarray,
        individual: Dict[str, np.ndarray],
    ) -> float:
        """Measure synergy of combined output."""
        if len(combined) == 0:
            return 0.0
        
        # Combined quality
        combined_quality = self._quality_score(combined)
        
        # Average individual quality
        individual_qualities = [self._quality_score(a) for a in individual.values()]
        avg_individual = np.mean(individual_qualities)
        
        # Synergy = how much better combined is than average
        synergy = combined_quality / (avg_individual + 1e-10)
        
        # Normalize to 0-1
        return min(1.0, synergy / 1.5)
    
    def _quality_score(self, audio: np.ndarray) -> float:
        """Calculate quality score."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        # Phase coherence
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        return (peak_score + rms_score + coherence) / 3

