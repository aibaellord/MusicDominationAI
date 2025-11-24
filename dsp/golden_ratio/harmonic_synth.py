"""
Golden Ratio Harmonic Series Synthesizer
Synthesizes harmonics using Golden Ratio frequency relationships.
Creates naturally pleasing harmonics based on φ.
"""

from __future__ import annotations

from typing import Optional
import numpy as np

PHI = 1.61803398875


class GoldenRatioHarmonicSynthesizer:
    """
    Synthesizes harmonics using Golden Ratio relationships.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def synthesize(
        self,
        fundamental_freq: float,
        duration: float,
        num_harmonics: int = 10,
    ) -> np.ndarray:
        """
        Synthesize using Golden Ratio harmonic series.
        
        Harmonic series: 1, φ, φ², φ³, etc. (instead of 1, 2, 3, 4...)
        
        Args:
            fundamental_freq: Fundamental frequency
            duration: Duration in seconds
            num_harmonics: Number of harmonics
            
        Returns:
            Synthesized audio
        """
        n_samples = int(duration * self.sr)
        t = np.linspace(0, duration, n_samples)
        
        signal = np.zeros(n_samples, dtype=np.float64)
        
        for i in range(num_harmonics):
            # Golden Ratio-based frequency
            freq_multiplier = self.phi ** i
            freq = fundamental_freq * freq_multiplier
            
            # Golden Ratio-based amplitude
            amplitude = 1.0 / (self.phi ** i)
            
            # Golden Ratio-based phase
            phase = 2 * np.pi * i / self.phi
            
            # Generate harmonic
            harmonic = amplitude * np.sin(2 * np.pi * freq * t + phase)
            signal += harmonic
        
        # Normalize
        max_val = np.max(np.abs(signal))
        if max_val > 0:
            signal = signal / max_val * 0.9
        
        return signal.astype(np.float32)








