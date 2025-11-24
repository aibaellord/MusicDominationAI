"""
Module 2.2: Expressivity Enhancer
Enhance emotional expressivity using golden ratio and neural processing
"""

from __future__ import annotations

from typing import Optional
import numpy as np
import logging

from dsp.golden_ratio.multiscale_processor import MultiScaleGoldenRatioProcessor

logger = logging.getLogger(__name__)


class ExpressivityEnhancer:
    """
    Enhance emotional expressivity.
    """
    
    GOLDEN_RATIO = 1.618033988749895
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.golden_processor = MultiScaleGoldenRatioProcessor(sr=sr)
    
    def enhance(
        self,
        audio: np.ndarray,
        emotion: np.ndarray,
        intensity: float = 0.5,
    ) -> np.ndarray:
        """
        Enhance expressivity.
        
        Args:
            audio: Input audio
            emotion: Emotion vector
            intensity: Enhancement intensity [0, 1]
            
        Returns:
            Enhanced audio
        """
        # Extract emotion components
        valence = emotion[0]
        arousal = emotion[1]
        tension = emotion[2]
        energy = emotion[3]
        
        # Apply golden ratio-based dynamics
        # Valence affects harmonic content
        if valence > 0.6:
            # Positive: enhance brightness
            audio = self._enhance_brightness(audio, intensity * valence)
        
        # Arousal affects dynamics
        if arousal > 0.6:
            # High arousal: enhance transients
            audio = self._enhance_transients(audio, intensity * arousal)
        
        # Tension affects modulation
        if tension > 0.5:
            # High tension: add subtle modulation
            audio = self._add_tension_modulation(audio, intensity * tension)
        
        # Energy affects overall level
        if energy > 0.6:
            # High energy: enhance punch
            audio = self._enhance_punch(audio, intensity * energy)
        
        return audio.astype(np.float32)
    
    def _enhance_brightness(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Enhance brightness using high-frequency boost"""
        from scipy import signal
        nyquist = self.sr / 2
        # Golden ratio-based frequency
        cutoff = 5000.0 * (1.0 + amount * self.GOLDEN_RATIO)
        b, a = signal.butter(2, min(cutoff, nyquist * 0.9) / nyquist, 'high')
        enhanced = signal.filtfilt(b, a, audio)
        return audio + amount * enhanced
    
    def _enhance_transients(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Enhance transients"""
        # Simple transient enhancement
        diff = np.diff(audio, prepend=audio[0])
        enhanced = audio + amount * diff
        return enhanced
    
    def _add_tension_modulation(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Add subtle modulation for tension"""
        t = np.arange(len(audio)) / self.sr
        # Golden ratio-based modulation frequency
        mod_freq = 0.5 * self.GOLDEN_RATIO
        modulation = 1.0 + amount * 0.1 * np.sin(2 * np.pi * mod_freq * t)
        return audio * modulation
    
    def _enhance_punch(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Enhance punch using compression"""
        # Simple compression
        threshold = 0.7
        ratio = 2.0 + amount * 2.0
        compressed = np.where(
            np.abs(audio) > threshold,
            np.sign(audio) * (threshold + (np.abs(audio) - threshold) / ratio),
            audio
        )
        return audio + amount * (compressed - audio)






