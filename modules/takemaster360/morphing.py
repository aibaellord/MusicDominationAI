"""
Module 1.12: Morphing Engine
Timbre-preserving morphing between takes
"""

from __future__ import annotations

from typing import Optional
import numpy as np
import librosa
import logging

logger = logging.getLogger(__name__)


class MorphingEngine:
    """
    Spectral morphing between takes with timbre preservation.
    """
    
    def __init__(self, n_fft: int = 2048, hop_length: int = 512):
        self.n_fft = n_fft
        self.hop_length = hop_length
    
    def morph(
        self,
        audio_a: np.ndarray,
        audio_b: np.ndarray,
        sr: int,
        morph_factor: float = 0.5,
        preserve_timbre: bool = True,
    ) -> np.ndarray:
        """
        Morph between two audio signals.
        
        Args:
            audio_a: First audio
            audio_b: Second audio
            sr: Sample rate
            morph_factor: Morph factor [0, 1] (0 = a, 1 = b)
            preserve_timbre: Preserve timbre characteristics
            
        Returns:
            Morphed audio
        """
        if audio_a.ndim > 1:
            audio_a = np.mean(audio_a, axis=0)
        if audio_b.ndim > 1:
            audio_b = np.mean(audio_b, axis=0)
        
        # Ensure same length
        min_len = min(len(audio_a), len(audio_b))
        audio_a = audio_a[:min_len]
        audio_b = audio_b[:min_len]
        
        # Compute STFT
        stft_a = librosa.stft(audio_a, n_fft=self.n_fft, hop_length=self.hop_length)
        stft_b = librosa.stft(audio_b, n_fft=self.n_fft, hop_length=self.hop_length)
        
        # Morph in spectral domain
        if preserve_timbre:
            stft_morphed = self._timbre_preserving_morph(stft_a, stft_b, morph_factor)
        else:
            stft_morphed = (1 - morph_factor) * stft_a + morph_factor * stft_b
        
        # Convert back to time domain
        audio_morphed = librosa.istft(
            stft_morphed,
            hop_length=self.hop_length,
            length=min_len,
        )
        
        return audio_morphed.astype(np.float32)
    
    def _timbre_preserving_morph(
        self,
        stft_a: np.ndarray,
        stft_b: np.ndarray,
        morph_factor: float,
    ) -> np.ndarray:
        """Morph while preserving timbre characteristics"""
        # Magnitude and phase
        mag_a = np.abs(stft_a)
        phase_a = np.angle(stft_a)
        mag_b = np.abs(stft_b)
        phase_b = np.angle(stft_b)
        
        # Morph magnitude (preserve spectral shape)
        mag_morphed = (1 - morph_factor) * mag_a + morph_factor * mag_b
        
        # Morph phase (weighted average)
        phase_morphed = (1 - morph_factor) * phase_a + morph_factor * phase_b
        
        # Reconstruct
        stft_morphed = mag_morphed * np.exp(1j * phase_morphed)
        
        return stft_morphed







