"""
Module 1.11: Spectral Stitching
Phase-coherent crossfade with transient protection
"""

from __future__ import annotations

from typing import Tuple
import numpy as np
import logging

from modules.takemaster.crossfade import onset_protected_crossfade

logger = logging.getLogger(__name__)


class SpectralStitcher:
    """
    Spectral stitching with phase coherence and transient protection.
    """
    
    def __init__(self, crossfade_ms: float = 20.0):
        self.crossfade_ms = crossfade_ms
    
    def stitch_audio(
        self,
        segments: list[np.ndarray],
        sr: int,
        protect_transients: bool = True,
    ) -> np.ndarray:
        """
        Stitch audio segments with spectral crossfading.
        
        Args:
            segments: List of audio segments
            sr: Sample rate
            protect_transients: Protect transients during crossfade
            
        Returns:
            Stitched audio
        """
        if len(segments) == 0:
            return np.zeros(0, dtype=np.float32)
        
        if len(segments) == 1:
            return segments[0].astype(np.float32)
        
        # Start with first segment
        result = segments[0].astype(np.float32)
        
        # Stitch remaining segments
        for segment in segments[1:]:
            result = self._stitch_two(result, segment, sr, protect_transients)
        
        return result
    
    def _stitch_two(
        self,
        a: np.ndarray,
        b: np.ndarray,
        sr: int,
        protect_transients: bool,
    ) -> np.ndarray:
        """Stitch two audio segments"""
        fade_len = int((self.crossfade_ms * 1e-3) * sr)
        
        if protect_transients:
            # Use onset-protected crossfade
            return onset_protected_crossfade(
                a, b,
                fade_len=fade_len,
                max_shift=fade_len // 2,
                sr=sr,
            )
        else:
            # Simple crossfade
            return self._simple_crossfade(a, b, fade_len)
    
    def _simple_crossfade(
        self,
        a: np.ndarray,
        b: np.ndarray,
        fade_len: int,
    ) -> np.ndarray:
        """Simple linear crossfade"""
        fade_len = min(fade_len, len(a), len(b))
        
        # Fade curves
        fade_out = np.linspace(1.0, 0.0, fade_len)
        fade_in = np.linspace(0.0, 1.0, fade_len)
        
        # Apply fades
        a_faded = a.copy()
        a_faded[-fade_len:] *= fade_out
        
        b_faded = b.copy()
        b_faded[:fade_len] *= fade_in
        
        # Overlap and add
        result = np.zeros(len(a) + len(b) - fade_len, dtype=np.float32)
        result[:len(a)] = a_faded
        result[len(a) - fade_len:] += b_faded[:fade_len]
        result[len(a):] = b_faded[fade_len:]
        
        return result







