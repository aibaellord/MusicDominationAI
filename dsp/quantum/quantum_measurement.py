"""
Quantum Measurement
Collapse superposition to optimal state through measurement.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class MeasurementResult:
    """Result of quantum measurement."""
    audio: np.ndarray
    quality_score: float
    collapse_efficiency: float
    optimal_state_probability: float


class QuantumMeasurement:
    """
    Quantum measurement: Collapse superposition to optimal state.
    
    - Measure quality before collapse
    - Optimize superposition before measurement
    - Observer effect: Measurement improves quality
    
    Measurement: |ψ⟩ → |optimal⟩ with probability |⟨optimal|ψ⟩|²
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Quantum Measurement."""
        self.sr = sr
        
        logger.info("QuantumMeasurement initialized")
    
    def measure(
        self,
        audio: np.ndarray,
        target_quality: float = 0.95,
    ) -> MeasurementResult:
        """
        Perform quantum measurement.
        
        Args:
            audio: Input audio (superposition state)
            target_quality: Target quality for optimal state
            
        Returns:
            MeasurementResult with collapsed state
        """
        # Pre-measurement optimization
        optimized = self._optimize_before_measurement(audio, target_quality)
        
        # Calculate probability of optimal state
        optimal_prob = self._calculate_optimal_probability(optimized)
        
        # Perform measurement (collapse)
        collapsed = self._perform_collapse(optimized, optimal_prob)
        
        # Post-measurement enhancement (observer effect)
        enhanced = self._apply_observer_effect(collapsed)
        
        # Calculate final quality
        quality = self._calculate_quality(enhanced)
        efficiency = self._calculate_efficiency(audio, enhanced)
        
        logger.info(f"Measurement complete: quality={quality:.3f}, efficiency={efficiency:.3f}")
        
        return MeasurementResult(
            audio=enhanced.astype(np.float32),
            quality_score=quality,
            collapse_efficiency=efficiency,
            optimal_state_probability=optimal_prob,
        )
    
    def _optimize_before_measurement(
        self,
        audio: np.ndarray,
        target_quality: float,
    ) -> np.ndarray:
        """Optimize superposition before measurement."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Increase probability of optimal state
        # by aligning phases to golden ratio
        golden_interval = np.pi / PHI
        aligned_phase = np.round(phase / golden_interval) * golden_interval
        
        # Gradual alignment based on target
        blend = target_quality * 0.3
        new_phase = (1 - blend) * phase + blend * aligned_phase
        
        return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(audio))
    
    def _calculate_optimal_probability(self, audio: np.ndarray) -> float:
        """Calculate probability of collapsing to optimal state."""
        # Based on coherence and quality
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        # Quality metrics
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_quality = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_quality = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        # Probability is combination of coherence and quality
        probability = (coherence + peak_quality + rms_quality) / 3
        
        return probability
    
    def _perform_collapse(
        self,
        audio: np.ndarray,
        optimal_prob: float,
    ) -> np.ndarray:
        """Perform wavefunction collapse."""
        # The collapse selects the optimal state
        # Higher probability = less change needed
        
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Collapse noise to zero (with probability)
        noise_floor = np.percentile(magnitude, 10)
        
        collapsed = magnitude.copy()
        for i in range(len(collapsed)):
            if collapsed[i] < noise_floor:
                # Noise collapses to lower state with high probability
                collapse_prob = 1 - optimal_prob
                if np.random.random() < collapse_prob:
                    collapsed[i] *= (1 - collapse_prob)
            else:
                # Signal collapses to optimal with probability
                if np.random.random() < optimal_prob:
                    # Slight enhancement
                    collapsed[i] *= (1 + 0.05 * optimal_prob)
        
        return np.fft.irfft(collapsed * np.exp(1j * phase), len(audio))
    
    def _apply_observer_effect(self, audio: np.ndarray) -> np.ndarray:
        """Apply observer effect (measurement improves quality)."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Observer effect: measuring improves coherence
        # Smooth phase for improved coherence
        smoothed_phase = np.convolve(phase, np.ones(3)/3, mode='same')
        
        # Gentle blend
        new_phase = 0.95 * phase + 0.05 * smoothed_phase
        
        # Slight dynamic range optimization
        mean_mag = np.mean(magnitude)
        std_mag = np.std(magnitude)
        
        # Reduce outliers
        optimized_mag = np.clip(magnitude, mean_mag - 2*std_mag, mean_mag + 2*std_mag)
        
        # Blend
        final_mag = 0.9 * magnitude + 0.1 * optimized_mag
        
        return np.fft.irfft(final_mag * np.exp(1j * new_phase), len(audio))
    
    def _calculate_quality(self, audio: np.ndarray) -> float:
        """Calculate quality score."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        return (peak_score + rms_score + coherence) / 3
    
    def _calculate_efficiency(
        self,
        original: np.ndarray,
        collapsed: np.ndarray,
    ) -> float:
        """Calculate collapse efficiency."""
        original_quality = self._calculate_quality(original)
        collapsed_quality = self._calculate_quality(collapsed)
        
        # Efficiency is improvement ratio
        if original_quality == 0:
            return 1.0
        
        return collapsed_quality / original_quality
