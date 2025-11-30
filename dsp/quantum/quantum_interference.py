"""
Quantum Interference
Apply quantum interference patterns for constructive enhancement.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class InterferenceResult:
    """Result of interference processing."""
    audio: np.ndarray
    constructive_ratio: float
    destructive_ratio: float
    enhancement_factor: float


class QuantumInterference:
    """
    Apply quantum interference patterns.
    
    Constructive interference: Enhance desired characteristics
    Destructive interference: Cancel unwanted artifacts
    
    Based on wave superposition:
    |ψ₁ + ψ₂|² = |ψ₁|² + |ψ₂|² + 2|ψ₁||ψ₂|cos(φ₁ - φ₂)
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Quantum Interference."""
        self.sr = sr
        
        logger.info("QuantumInterference initialized")
    
    def apply_interference(
        self,
        audio: np.ndarray,
        interference_type: str = 'constructive',
    ) -> InterferenceResult:
        """
        Apply interference patterns.
        
        Args:
            audio: Input audio
            interference_type: 'constructive', 'destructive', 'optimal'
            
        Returns:
            InterferenceResult
        """
        if interference_type == 'constructive':
            result = self._constructive_interference(audio)
        elif interference_type == 'destructive':
            result = self._destructive_interference(audio)
        else:
            result = self._optimal_interference(audio)
        
        # Calculate ratios
        constructive = self._measure_constructive(result, audio)
        destructive = self._measure_destructive(result, audio)
        enhancement = self._calculate_enhancement(result, audio)
        
        logger.info(f"Interference applied: constructive={constructive:.3f}")
        
        return InterferenceResult(
            audio=result.astype(np.float32),
            constructive_ratio=constructive,
            destructive_ratio=destructive,
            enhancement_factor=enhancement,
        )
    
    def _constructive_interference(self, audio: np.ndarray) -> np.ndarray:
        """Apply constructive interference for enhancement."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Create interference wave at golden ratio frequencies
        interference = np.zeros_like(fft)
        
        # Find dominant frequencies
        threshold = np.mean(magnitude) * 2
        dominant = magnitude > threshold
        
        for i in np.where(dominant)[0]:
            if freqs[i] < 50:
                continue
            
            # Create constructive interference at same frequency
            # Phase aligned for maximum constructive interference
            interference[i] = magnitude[i] * 0.2 * np.exp(1j * phase[i])
            
            # And at golden ratio harmonic
            golden_idx = int(i * PHI)
            if golden_idx < len(interference):
                golden_phase = phase[i] * PHI
                interference[golden_idx] += magnitude[i] * 0.1 * np.exp(1j * golden_phase)
        
        # Add interference (constructive)
        result_fft = fft + interference
        
        return np.fft.irfft(result_fft, len(audio))
    
    def _destructive_interference(self, audio: np.ndarray) -> np.ndarray:
        """Apply destructive interference to cancel noise/artifacts."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Identify noise (low-energy, incoherent regions)
        mean_mag = np.mean(magnitude)
        noise_threshold = mean_mag * 0.1
        
        # Create destructive interference for noise
        interference = np.zeros_like(fft)
        
        for i in range(len(fft)):
            if magnitude[i] < noise_threshold and freqs[i] > 20:
                # Phase-inverted to cancel
                interference[i] = magnitude[i] * 0.5 * np.exp(1j * (phase[i] + np.pi))
        
        result_fft = fft + interference
        
        return np.fft.irfft(result_fft, len(audio))
    
    def _optimal_interference(self, audio: np.ndarray) -> np.ndarray:
        """Apply optimal interference pattern."""
        # Combine constructive for signal, destructive for noise
        constructive = self._constructive_interference(audio)
        destructive = self._destructive_interference(audio)
        
        # Golden ratio blend
        return (constructive * PHI + destructive) / (1 + PHI)
    
    def _measure_constructive(
        self,
        result: np.ndarray,
        original: np.ndarray,
    ) -> float:
        """Measure constructive interference ratio."""
        if len(result) == 0 or len(original) == 0:
            return 0.0
        
        # Energy increase indicates constructive interference
        orig_energy = np.sum(original ** 2)
        result_energy = np.sum(result ** 2)
        
        if orig_energy == 0:
            return 0.5
        
        ratio = result_energy / orig_energy
        
        # Constructive if energy increased
        if ratio > 1:
            return min(1.0, (ratio - 1) * 2)
        
        return 0.0
    
    def _measure_destructive(
        self,
        result: np.ndarray,
        original: np.ndarray,
    ) -> float:
        """Measure destructive interference ratio."""
        if len(result) == 0 or len(original) == 0:
            return 0.0
        
        orig_energy = np.sum(original ** 2)
        result_energy = np.sum(result ** 2)
        
        if orig_energy == 0:
            return 0.5
        
        ratio = result_energy / orig_energy
        
        # Destructive if energy decreased
        if ratio < 1:
            return min(1.0, (1 - ratio) * 2)
        
        return 0.0
    
    def _calculate_enhancement(
        self,
        result: np.ndarray,
        original: np.ndarray,
    ) -> float:
        """Calculate enhancement factor."""
        orig_rms = np.sqrt(np.mean(original ** 2))
        result_rms = np.sqrt(np.mean(result ** 2))
        
        if orig_rms == 0:
            return 1.0
        
        return result_rms / orig_rms
