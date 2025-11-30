"""
Quantum Observer Effect
Measurement improves quality through observer effect.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class ObserverResult:
    """Result of observer effect."""
    audio: np.ndarray
    quality_improvement: float
    coherence_improvement: float
    observer_influence: float


class QuantumObserverEffect:
    """
    Implement the observer effect.
    
    In quantum mechanics, observation affects the system.
    In audio, "observing" (measuring) can improve quality:
    
    - Measurement collapses uncertainty
    - Coherence increases upon observation
    - Noise reduces through focused observation
    - Quality improves through attention
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Quantum Observer Effect."""
        self.sr = sr
        
        logger.info("QuantumObserverEffect initialized")
    
    def observe(
        self,
        audio: np.ndarray,
        observation_strength: float = 0.5,
    ) -> ObserverResult:
        """
        Apply observer effect.
        
        Args:
            audio: Input audio
            observation_strength: Strength of observation (0-1)
            
        Returns:
            ObserverResult with observed audio
        """
        # Measure initial quality
        initial_quality = self._calculate_quality(audio)
        initial_coherence = self._calculate_coherence(audio)
        
        # Apply observer effect
        observed = self._apply_observation(audio, observation_strength)
        
        # Calculate improvements
        final_quality = self._calculate_quality(observed)
        final_coherence = self._calculate_coherence(observed)
        
        quality_improvement = final_quality - initial_quality
        coherence_improvement = final_coherence - initial_coherence
        
        # Observer influence (how much observation changed the state)
        influence = self._calculate_influence(audio, observed)
        
        logger.info(f"Observer effect: quality_improvement={quality_improvement:.3f}")
        
        return ObserverResult(
            audio=observed.astype(np.float32),
            quality_improvement=quality_improvement,
            coherence_improvement=coherence_improvement,
            observer_influence=influence,
        )
    
    def _apply_observation(
        self,
        audio: np.ndarray,
        strength: float,
    ) -> np.ndarray:
        """Apply observation to audio."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Observer effect 1: Collapse noise
        noise_floor = np.percentile(magnitude, 10)
        observed_mag = magnitude.copy()
        
        for i in range(len(observed_mag)):
            if observed_mag[i] < noise_floor:
                # Observation collapses noise probability
                collapse_factor = 1 - strength * 0.5
                observed_mag[i] *= collapse_factor
        
        # Observer effect 2: Enhance coherence
        # Observation aligns phases to golden ratio
        golden_interval = np.pi / PHI
        aligned_phase = np.round(phase / golden_interval) * golden_interval
        observed_phase = (1 - strength * 0.2) * phase + strength * 0.2 * aligned_phase
        
        # Observer effect 3: Focus attention on important frequencies
        # Presence region gets enhanced
        presence_boost = 1 + strength * 0.1 * np.exp(-((freqs - 3000) / 1500) ** 2)
        observed_mag = observed_mag * presence_boost
        
        # Observer effect 4: Reduce uncertainty in transients
        result = np.fft.irfft(observed_mag * np.exp(1j * observed_phase), len(audio))
        
        # Transient clarity
        diff = np.diff(audio, prepend=audio[0])
        result = result + strength * 0.05 * diff
        
        # Normalize
        peak = np.max(np.abs(result))
        if peak > 0.95:
            result = result * 0.95 / peak
        
        return result
    
    def _calculate_quality(self, audio: np.ndarray) -> float:
        """Calculate quality score."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        return (peak_score + rms_score) / 2
    
    def _calculate_coherence(self, audio: np.ndarray) -> float:
        """Calculate coherence."""
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        
        return 1.0 - min(1.0, np.std(phase_diff) / np.pi)
    
    def _calculate_influence(
        self,
        original: np.ndarray,
        observed: np.ndarray,
    ) -> float:
        """Calculate observer influence."""
        # How much did observation change the state
        if len(original) == 0:
            return 0.0
        
        diff = np.mean(np.abs(observed - original))
        original_rms = np.sqrt(np.mean(original ** 2))
        
        if original_rms == 0:
            return 0.0
        
        # Normalize by original amplitude
        influence = diff / original_rms
        
        return min(1.0, influence)
