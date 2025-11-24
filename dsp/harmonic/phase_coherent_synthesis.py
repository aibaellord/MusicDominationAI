"""
Phase-Coherent Harmonic Synthesis
Synthesizes harmonics with perfect phase relationships.
Creates harmonics that reinforce, not cancel.
"""

from __future__ import annotations

from typing import Dict, List, Optional
import numpy as np
from scipy import signal

PHI = 1.61803398875


class PhaseCoherentHarmonicSynthesizer:
    """
    Synthesizes harmonics with perfect phase relationships.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def synthesize_harmonics(
        self,
        fundamental_freq: float,
        duration: float,
        num_harmonics: int = 10,
        amplitudes: Optional[np.ndarray] = None,
    ) -> np.ndarray:
        """
        Synthesize harmonics with perfect phase relationships.
        
        Args:
            fundamental_freq: Fundamental frequency
            duration: Duration in seconds
            amplitudes: Optional amplitude for each harmonic
            
        Returns:
            Synthesized harmonic series
        """
        n_samples = int(duration * self.sr)
        t = np.linspace(0, duration, n_samples)
        
        # Generate harmonics
        signal = np.zeros(n_samples, dtype=np.float64)
        
        if amplitudes is None:
            # Natural harmonic amplitudes (1/n)
            amplitudes = 1.0 / np.arange(1, num_harmonics + 1)
        
        for n in range(1, num_harmonics + 1):
            freq = fundamental_freq * n
            
            # Phase-locked harmonic generation
            # Use Golden Ratio for phase relationships
            phase_offset = (n - 1) * 2 * np.pi / self.phi
            
            # Generate harmonic
            harmonic = amplitudes[n - 1] * np.sin(
                2 * np.pi * freq * t + phase_offset
            )
            
            signal += harmonic
        
        # Normalize
        max_val = np.max(np.abs(signal))
        if max_val > 0:
            signal = signal / max_val * 0.9
        
        return signal.astype(np.float32)
    
    def enhance_harmonics(
        self,
        audio: np.ndarray,
        fundamental_freq: Optional[float] = None,
    ) -> np.ndarray:
        """
        Enhance existing harmonics with phase-coherent synthesis.
        
        Args:
            audio: Input audio
            fundamental_freq: Optional fundamental frequency
            
        Returns:
            Enhanced audio
        """
        # Detect fundamental if not provided
        if fundamental_freq is None:
            fundamental_freq = self._detect_fundamental(audio)
        
        # Synthesize phase-coherent harmonics
        duration = len(audio) / self.sr
        harmonics = self.synthesize_harmonics(fundamental_freq, duration)
        
        # Blend with original
        # Use Golden Ratio blend
        blend_factor = 1.0 / self.phi
        enhanced = blend_factor * audio + (1 - blend_factor) * harmonics
        
        return enhanced.astype(np.float32)
    
    def _detect_fundamental(
        self,
        audio: np.ndarray,
    ) -> float:
        """Detect fundamental frequency."""
        # Use autocorrelation
        autocorr = np.correlate(audio, audio, mode='full')
        autocorr = autocorr[len(autocorr) // 2:]
        
        # Find first peak (fundamental period)
        # Skip first sample (zero lag)
        peaks = signal.find_peaks(autocorr[1:])[0]
        
        if len(peaks) > 0:
            period_samples = peaks[0] + 1
            fundamental = self.sr / period_samples
        else:
            fundamental = 440.0  # Default to A4
        
        return float(fundamental)








