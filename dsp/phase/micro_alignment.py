"""
Micro-Phase Alignment Engine
Sample-accurate phase alignment for perfect coherence.
Aligns phase at sample level, not just block level.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
from scipy import signal
import librosa

PHI = 1.61803398875


class MicroPhaseAlignment:
    """
    Aligns phase with sample accuracy.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def align_phase(
        self,
        audio1: np.ndarray,
        audio2: np.ndarray,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Align phase between two audio signals with sample accuracy.
        
        Args:
            audio1: Reference audio
            audio2: Audio to align
            
        Returns:
            (aligned_audio2, alignment_info)
        """
        # Ensure same length
        min_length = min(len(audio1), len(audio2))
        audio1 = audio1[:min_length]
        audio2 = audio2[:min_length]
        
        # Sample-accurate cross-correlation
        correlation = np.correlate(audio1, audio2, mode='full')
        
        # Find peak
        peak_idx = np.argmax(correlation)
        offset = peak_idx - (len(audio2) - 1)
        
        # Fractional-sample delay using perfect interpolation
        if abs(offset) < len(audio2):
            aligned = self._apply_fractional_delay(audio2, -offset)
        else:
            aligned = audio2
        
        # Golden Ratio-based alignment points
        phi_points = self._get_phi_alignment_points(len(audio1))
        
        # Refine alignment at Golden Ratio points
        aligned = self._refine_at_phi_points(audio1, aligned, phi_points)
        
        info = {
            "offset_samples": int(offset),
            "phi_points": phi_points,
            "correlation_peak": float(np.max(correlation)),
        }
        
        return aligned.astype(np.float32), info
    
    def _apply_fractional_delay(
        self,
        audio: np.ndarray,
        delay_samples: float,
    ) -> np.ndarray:
        """Apply fractional-sample delay with perfect interpolation."""
        # Use FFT-based delay for perfect interpolation
        n = len(audio)
        fft_audio = np.fft.fft(audio)
        
        # Phase shift
        freqs = np.fft.fftfreq(n, 1.0 / self.sr)
        phase_shift = np.exp(-2j * np.pi * freqs * delay_samples / self.sr)
        
        # Apply phase shift
        fft_delayed = fft_audio * phase_shift
        
        # Inverse FFT
        delayed = np.fft.ifft(fft_delayed).real
        
        return delayed
    
    def _get_phi_alignment_points(
        self,
        length: int,
    ) -> List[int]:
        """Get Golden Ratio-based alignment points."""
        points = []
        current = 0
        
        while current < length:
            points.append(int(current))
            current = int(current * self.phi) + 1
        
        return points
    
    def _refine_at_phi_points(
        self,
        reference: np.ndarray,
        audio: np.ndarray,
        phi_points: List[int],
    ) -> np.ndarray:
        """Refine alignment at Golden Ratio points."""
        aligned = audio.copy()
        
        for point in phi_points:
            if point < len(reference) and point < len(audio):
                # Local cross-correlation
                window_size = min(1024, len(reference) - point)
                ref_window = reference[point:point + window_size]
                audio_window = aligned[point:point + window_size]
                
                if len(ref_window) > 0 and len(audio_window) > 0:
                    corr = np.correlate(ref_window, audio_window, mode='full')
                    peak_idx = np.argmax(corr)
                    local_offset = peak_idx - (len(audio_window) - 1)
                    
                    # Apply local correction
                    if abs(local_offset) < window_size:
                        corrected_window = self._apply_fractional_delay(
                            audio_window, -local_offset
                        )
                        aligned[point:point + window_size] = corrected_window
        
        return aligned








