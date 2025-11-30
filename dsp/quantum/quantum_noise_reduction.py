"""
Quantum Noise Reduction
Reduce noise through quantum tunneling.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class NoiseReductionResult:
    """Result of noise reduction."""
    audio: np.ndarray
    noise_reduction_db: float
    signal_preservation: float
    quantum_tunneling_efficiency: float


class QuantumNoiseReduction:
    """
    Quantum tunneling through noise.
    
    - Signal tunnels through noise barrier
    - Destructive interference for noise
    - Constructive interference for signal
    - Probability amplitude optimization
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Quantum Noise Reduction."""
        self.sr = sr
        
        logger.info("QuantumNoiseReduction initialized")
    
    def reduce_noise(
        self,
        audio: np.ndarray,
        noise_threshold: float = 0.1,
    ) -> NoiseReductionResult:
        """
        Reduce noise through quantum tunneling.
        
        Args:
            audio: Input audio
            noise_threshold: Noise threshold (0-1)
            
        Returns:
            NoiseReductionResult
        """
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Identify noise floor
        noise_floor = np.percentile(magnitude, noise_threshold * 100)
        
        # Apply quantum tunneling
        tunneled_mag = self._quantum_tunneling(magnitude, noise_floor)
        
        # Apply destructive interference for remaining noise
        cleaned_mag = self._destructive_interference(tunneled_mag, noise_floor)
        
        # Reconstruct
        result = np.fft.irfft(cleaned_mag * np.exp(1j * phase), len(audio))
        
        # Calculate metrics
        original_noise = np.sum(magnitude[magnitude < noise_floor] ** 2)
        final_noise = np.sum(cleaned_mag[magnitude < noise_floor] ** 2)
        
        if original_noise > 0:
            reduction_ratio = final_noise / original_noise
            reduction_db = -10 * np.log10(reduction_ratio + 1e-10)
        else:
            reduction_db = 0
        
        signal_preservation = self._calculate_signal_preservation(audio, result)
        tunneling_efficiency = self._calculate_tunneling_efficiency(magnitude, cleaned_mag, noise_floor)
        
        logger.info(f"Noise reduction: {reduction_db:.1f}dB, preservation={signal_preservation:.3f}")
        
        return NoiseReductionResult(
            audio=result.astype(np.float32),
            noise_reduction_db=reduction_db,
            signal_preservation=signal_preservation,
            quantum_tunneling_efficiency=tunneling_efficiency,
        )
    
    def _quantum_tunneling(
        self,
        magnitude: np.ndarray,
        noise_floor: float,
    ) -> np.ndarray:
        """Apply quantum tunneling to magnitude."""
        tunneled = magnitude.copy()
        
        for i in range(len(magnitude)):
            if magnitude[i] < noise_floor:
                # Tunneling probability decreases with barrier height
                barrier_height = noise_floor - magnitude[i]
                
                # Quantum tunneling probability: e^(-2κd)
                # Where κ = √(2m(V-E))/ℏ, simplified here
                tunneling_prob = np.exp(-2 * barrier_height / noise_floor)
                
                # If tunneling succeeds, reduce noise
                if np.random.random() < tunneling_prob:
                    # Noise tunnels to zero
                    tunneled[i] = magnitude[i] * (1 - tunneling_prob)
            else:
                # Signal tunnels through with high probability
                # Actually gets slightly enhanced
                tunneled[i] = magnitude[i] * (1 + 0.05 * (magnitude[i] - noise_floor) / magnitude[i])
        
        return tunneled
    
    def _destructive_interference(
        self,
        magnitude: np.ndarray,
        noise_floor: float,
    ) -> np.ndarray:
        """Apply destructive interference to noise."""
        cleaned = magnitude.copy()
        
        # Create anti-noise wave
        noise_mask = magnitude < noise_floor
        
        # Soft knee reduction
        for i in np.where(noise_mask)[0]:
            # Reduction based on how far below noise floor
            ratio = magnitude[i] / (noise_floor + 1e-10)
            
            # Golden ratio based reduction curve
            reduction = ratio ** PHI
            
            cleaned[i] = magnitude[i] * reduction
        
        return cleaned
    
    def _calculate_signal_preservation(
        self,
        original: np.ndarray,
        result: np.ndarray,
    ) -> float:
        """Calculate signal preservation."""
        if len(original) == 0:
            return 1.0
        
        # Correlation between original and result
        correlation = np.corrcoef(original, result)[0, 1]
        
        if np.isnan(correlation):
            return 0.5
        
        return (correlation + 1) / 2
    
    def _calculate_tunneling_efficiency(
        self,
        original_mag: np.ndarray,
        cleaned_mag: np.ndarray,
        noise_floor: float,
    ) -> float:
        """Calculate quantum tunneling efficiency."""
        noise_mask = original_mag < noise_floor
        signal_mask = ~noise_mask
        
        # Noise reduction efficiency
        if np.any(noise_mask):
            noise_reduction = 1 - np.sum(cleaned_mag[noise_mask]) / (np.sum(original_mag[noise_mask]) + 1e-10)
        else:
            noise_reduction = 1.0
        
        # Signal preservation efficiency
        if np.any(signal_mask):
            signal_preservation = np.sum(cleaned_mag[signal_mask]) / (np.sum(original_mag[signal_mask]) + 1e-10)
        else:
            signal_preservation = 1.0
        
        # Combined efficiency
        return (noise_reduction + min(1.0, signal_preservation)) / 2
