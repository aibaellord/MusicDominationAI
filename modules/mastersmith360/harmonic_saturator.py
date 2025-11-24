"""
Module 4.2: Harmonic Saturator
Golden ratio-based harmonic enhancement
"""

from __future__ import annotations

from typing import Optional
import numpy as np
import logging

from dsp.harmonic.phase_coherent_synthesis import PhaseCoherentHarmonicSynthesizer

logger = logging.getLogger(__name__)


class HarmonicSaturator:
    """
    Harmonic saturation using golden ratio principles.
    """
    
    GOLDEN_RATIO = 1.618033988749895
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.harmonic_synth = PhaseCoherentHarmonicSynthesizer(sr=sr)
    
    def saturate(
        self,
        audio: np.ndarray,
        amount: float = 0.5,
    ) -> np.ndarray:
        """
        Apply harmonic saturation.
        
        Args:
            audio: Input audio
            amount: Saturation amount [0, 1]
            
        Returns:
            Saturated audio
        """
        # Generate golden ratio-based harmonics
        harmonics = self.harmonic_synth.generate_harmonics(
            audio,
            n_harmonics=5,
            phase_relationship='golden_ratio',
        )
        
        # Blend with original
        saturated = audio + amount * harmonics
        
        # Normalize
        peak = np.max(np.abs(saturated))
        if peak > 0.95:
            saturated = saturated / peak * 0.95
        
        return saturated.astype(np.float32)






