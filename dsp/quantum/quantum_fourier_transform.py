"""
Quantum Fourier Transform
Process frequency domain in quantum superposition.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class QFTResult:
    """Result of Quantum Fourier Transform."""
    audio: np.ndarray
    coherence: float
    phase_alignment: float
    frequency_enhancement: float


class QuantumFourierTransform:
    """
    Quantum FFT: Process frequency domain in superposition.
    
    - All frequency components in superposition
    - Phase relationships quantum-correlated
    - Interference patterns create perfect coherence
    
    QFT: |j⟩ → (1/√N) Σ exp(2πijk/N)|k⟩
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Quantum Fourier Transform."""
        self.sr = sr
        
        logger.info("QuantumFourierTransform initialized")
    
    def transform(self, audio: np.ndarray) -> QFTResult:
        """
        Apply Quantum Fourier Transform.
        
        Args:
            audio: Input audio
            
        Returns:
            QFTResult with transformed audio
        """
        # Classical FFT as base
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Create quantum superposition of all frequencies
        quantum_fft = self._quantum_superposition_fft(fft, freqs)
        
        # Apply quantum interference
        interfered = self._apply_quantum_interference(quantum_fft, fft)
        
        # Collapse to optimal
        result_fft = self._collapse_to_optimal(interfered, fft)
        
        # Transform back
        result = np.fft.irfft(result_fft, len(audio))
        
        # Calculate metrics
        coherence = self._calculate_coherence(result_fft)
        phase_alignment = self._calculate_phase_alignment(result_fft)
        enhancement = self._calculate_enhancement(result, audio)
        
        logger.info(f"QFT complete: coherence={coherence:.3f}")
        
        return QFTResult(
            audio=result.astype(np.float32),
            coherence=coherence,
            phase_alignment=phase_alignment,
            frequency_enhancement=enhancement,
        )
    
    def _quantum_superposition_fft(
        self,
        fft: np.ndarray,
        freqs: np.ndarray,
    ) -> np.ndarray:
        """Create quantum superposition of FFT."""
        n = len(fft)
        
        # QFT rotation matrix
        # For each frequency, create superposition of all others
        superposition = np.zeros_like(fft, dtype=complex)
        
        for k in range(n):
            # Superposition amplitude
            amplitude = 0
            for j in range(n):
                # QFT phase factor: exp(2πijk/N)
                phase_factor = np.exp(2j * np.pi * j * k / n)
                amplitude += fft[j] * phase_factor / np.sqrt(n)
            
            superposition[k] = amplitude
        
        return superposition
    
    def _apply_quantum_interference(
        self,
        quantum_fft: np.ndarray,
        classical_fft: np.ndarray,
    ) -> np.ndarray:
        """Apply quantum interference between states."""
        # Constructive interference where phases align
        quantum_phase = np.angle(quantum_fft)
        classical_phase = np.angle(classical_fft)
        
        # Phase difference determines interference type
        phase_diff = np.abs(quantum_phase - classical_phase)
        
        # Constructive where phase difference is small
        constructive = np.cos(phase_diff / 2) ** 2
        destructive = np.sin(phase_diff / 2) ** 2
        
        # Combine with preference for constructive
        result = (
            constructive * (np.abs(quantum_fft) + np.abs(classical_fft)) +
            destructive * np.abs(np.abs(quantum_fft) - np.abs(classical_fft))
        ) / 2
        
        # Use quantum phase
        return result * np.exp(1j * quantum_phase)
    
    def _collapse_to_optimal(
        self,
        interfered: np.ndarray,
        original: np.ndarray,
    ) -> np.ndarray:
        """Collapse quantum state to optimal."""
        interfered_mag = np.abs(interfered)
        original_mag = np.abs(original)
        
        # Choose higher magnitude at each frequency
        optimal_mag = np.maximum(interfered_mag, original_mag)
        
        # Phase from interfered (more coherent)
        optimal_phase = np.angle(interfered)
        
        # Golden ratio blend for stability
        blend = 1 / PHI
        final_mag = blend * optimal_mag + (1 - blend) * original_mag
        final_phase = blend * optimal_phase + (1 - blend) * np.angle(original)
        
        return final_mag * np.exp(1j * final_phase)
    
    def _calculate_coherence(self, fft: np.ndarray) -> float:
        """Calculate phase coherence."""
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        
        return 1.0 - min(1.0, np.std(phase_diff) / np.pi)
    
    def _calculate_phase_alignment(self, fft: np.ndarray) -> float:
        """Calculate phase alignment to golden ratio."""
        phase = np.angle(fft)
        
        # Check alignment to golden ratio intervals
        golden_interval = np.pi / PHI
        residuals = phase % golden_interval
        
        # Low residuals = high alignment
        return 1.0 - np.mean(residuals) / golden_interval
    
    def _calculate_enhancement(
        self,
        result: np.ndarray,
        original: np.ndarray,
    ) -> float:
        """Calculate frequency enhancement."""
        orig_rms = np.sqrt(np.mean(original ** 2))
        result_rms = np.sqrt(np.mean(result ** 2))
        
        if orig_rms == 0:
            return 1.0
        
        return result_rms / orig_rms
