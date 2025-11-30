"""
Audio Morphing Engine
Transform and morph between sounds.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class MorphResult:
    """Result of audio morphing."""
    audio: np.ndarray
    morph_factor: float
    source_contribution: float
    target_contribution: float
    method: str


class AudioMorphingEngine:
    """
    Audio Morphing Engine.
    
    Transform between sounds:
    - Spectral: Morph frequency content
    - Temporal: Morph time structure
    - Cross-fade: Smooth transitions
    - Hybrid: Combine multiple methods
    - Animated: Time-varying morphs
    
    COMPETITIVE ADVANTAGES:
    1. Multi-Method - Spectral + Temporal
    2. Smooth Transitions - No artifacts
    3. Animated Morphs - Time-varying
    4. Preserve Character - Maintain identity
    5. Golden Ratio - PHI-based blending
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Audio Morphing Engine."""
        self.sr = sr
        
        logger.info("AudioMorphingEngine initialized")
    
    def morph(
        self,
        source: np.ndarray,
        target: np.ndarray,
        factor: float = 0.5,
        method: str = 'hybrid',
    ) -> MorphResult:
        """
        Morph between two sounds.
        
        Args:
            source: Source audio
            target: Target audio
            factor: Morph factor (0=source, 1=target)
            method: 'spectral', 'temporal', 'crossfade', 'hybrid'
            
        Returns:
            MorphResult
        """
        logger.info(f"Morphing: factor={factor}, method={method}")
        
        # Align lengths
        max_len = max(len(source), len(target))
        source = self._resize_audio(source, max_len)
        target = self._resize_audio(target, max_len)
        
        # Apply morph method
        if method == 'spectral':
            audio = self._spectral_morph(source, target, factor)
        elif method == 'temporal':
            audio = self._temporal_morph(source, target, factor)
        elif method == 'crossfade':
            audio = self._crossfade_morph(source, target, factor)
        else:  # hybrid
            audio = self._hybrid_morph(source, target, factor)
        
        # Normalize
        peak = np.max(np.abs(audio))
        if peak > 0.95:
            audio = audio * 0.95 / peak
        
        logger.info("Morphing complete")
        
        return MorphResult(
            audio=audio.astype(np.float32),
            morph_factor=factor,
            source_contribution=1 - factor,
            target_contribution=factor,
            method=method,
        )
    
    def animated_morph(
        self,
        source: np.ndarray,
        target: np.ndarray,
        morph_curve: Optional[np.ndarray] = None,
        method: str = 'hybrid',
    ) -> MorphResult:
        """
        Create time-varying morph animation.
        
        Args:
            source: Source audio
            target: Target audio
            morph_curve: Factor curve over time (0-1)
            method: Morph method
            
        Returns:
            MorphResult with animated morph
        """
        logger.info(f"Creating animated morph: method={method}")
        
        # Align lengths
        max_len = max(len(source), len(target))
        source = self._resize_audio(source, max_len)
        target = self._resize_audio(target, max_len)
        
        # Default morph curve (linear)
        if morph_curve is None:
            morph_curve = np.linspace(0, 1, max_len)
        else:
            morph_curve = np.interp(
                np.linspace(0, 1, max_len),
                np.linspace(0, 1, len(morph_curve)),
                morph_curve,
            )
        
        # Frame-by-frame morphing
        frame_size = 2048
        hop_size = 512
        
        audio = np.zeros(max_len)
        window_sum = np.zeros(max_len)
        window = np.hanning(frame_size)
        
        for start in range(0, max_len - frame_size, hop_size):
            end = start + frame_size
            
            # Get morph factor for this frame
            factor = np.mean(morph_curve[start:end])
            
            # Get frames
            source_frame = source[start:end] * window
            target_frame = target[start:end] * window
            
            # Morph frame
            if method == 'spectral':
                morphed = self._spectral_morph_frame(source_frame, target_frame, factor)
            else:
                morphed = (1 - factor) * source_frame + factor * target_frame
            
            # Overlap-add
            audio[start:end] += morphed * window
            window_sum[start:end] += window ** 2
        
        # Normalize window sum
        window_sum[window_sum < 0.01] = 1
        audio = audio / window_sum
        
        # Final normalization
        peak = np.max(np.abs(audio))
        if peak > 0.95:
            audio = audio * 0.95 / peak
        
        avg_factor = np.mean(morph_curve)
        
        logger.info("Animated morph complete")
        
        return MorphResult(
            audio=audio.astype(np.float32),
            morph_factor=avg_factor,
            source_contribution=1 - avg_factor,
            target_contribution=avg_factor,
            method=f'animated_{method}',
        )
    
    def multi_morph(
        self,
        sounds: List[np.ndarray],
        weights: List[float],
        method: str = 'hybrid',
    ) -> MorphResult:
        """
        Morph between multiple sounds.
        
        Args:
            sounds: List of audio sources
            weights: Weights for each source (should sum to 1)
            method: Morph method
            
        Returns:
            MorphResult
        """
        if len(sounds) != len(weights):
            raise ValueError("Number of sounds must match number of weights")
        
        logger.info(f"Multi-morph: {len(sounds)} sources")
        
        # Normalize weights
        weights = np.array(weights)
        weights = weights / np.sum(weights)
        
        # Align lengths
        max_len = max(len(s) for s in sounds)
        sounds = [self._resize_audio(s, max_len) for s in sounds]
        
        # Morph all
        if method == 'spectral':
            # FFT all sounds
            ffts = [np.fft.rfft(s) for s in sounds]
            magnitudes = [np.abs(f) for f in ffts]
            phases = [np.angle(f) for f in ffts]
            
            # Weighted average
            blended_mag = np.zeros_like(magnitudes[0])
            blended_phase = np.zeros_like(phases[0])
            
            for mag, phase, weight in zip(magnitudes, phases, weights):
                blended_mag += mag * weight
                blended_phase += phase * weight
            
            audio = np.fft.irfft(blended_mag * np.exp(1j * blended_phase), max_len)
        else:
            # Simple weighted average
            audio = np.zeros(max_len)
            for sound, weight in zip(sounds, weights):
                audio += sound * weight
        
        # Normalize
        peak = np.max(np.abs(audio))
        if peak > 0.95:
            audio = audio * 0.95 / peak
        
        return MorphResult(
            audio=audio.astype(np.float32),
            morph_factor=0.5,
            source_contribution=float(weights[0]) if len(weights) > 0 else 0,
            target_contribution=1 - float(weights[0]) if len(weights) > 0 else 0,
            method=f'multi_{method}',
        )
    
    def _resize_audio(self, audio: np.ndarray, target_len: int) -> np.ndarray:
        """Resize audio to target length."""
        if len(audio) == target_len:
            return audio
        elif len(audio) > target_len:
            return audio[:target_len]
        else:
            # Pad with zeros
            padded = np.zeros(target_len)
            padded[:len(audio)] = audio
            return padded
    
    def _spectral_morph(
        self,
        source: np.ndarray,
        target: np.ndarray,
        factor: float,
    ) -> np.ndarray:
        """Spectral morphing."""
        source_fft = np.fft.rfft(source)
        target_fft = np.fft.rfft(target)
        
        source_mag = np.abs(source_fft)
        target_mag = np.abs(target_fft)
        source_phase = np.angle(source_fft)
        target_phase = np.angle(target_fft)
        
        # Morph magnitude (log domain)
        source_log = np.log(source_mag + 1e-10)
        target_log = np.log(target_mag + 1e-10)
        morphed_log = (1 - factor) * source_log + factor * target_log
        morphed_mag = np.exp(morphed_log)
        
        # Morph phase (using golden ratio blending)
        # Phase is tricky - use weighted circular mean
        morphed_phase = np.arctan2(
            (1 - factor) * np.sin(source_phase) + factor * np.sin(target_phase),
            (1 - factor) * np.cos(source_phase) + factor * np.cos(target_phase),
        )
        
        morphed_fft = morphed_mag * np.exp(1j * morphed_phase)
        
        return np.fft.irfft(morphed_fft, len(source))
    
    def _temporal_morph(
        self,
        source: np.ndarray,
        target: np.ndarray,
        factor: float,
    ) -> np.ndarray:
        """Temporal morphing (envelope-based)."""
        # Extract envelopes
        window = 256
        source_env = np.sqrt(np.convolve(source ** 2, np.ones(window) / window, mode='same'))
        target_env = np.sqrt(np.convolve(target ** 2, np.ones(window) / window, mode='same'))
        
        # Morph envelopes
        morphed_env = (1 - factor) * source_env + factor * target_env
        
        # Apply morphed envelope to content blend
        source_norm = source / (source_env + 1e-10)
        target_norm = target / (target_env + 1e-10)
        
        content = (1 - factor) * source_norm + factor * target_norm
        
        return content * morphed_env
    
    def _crossfade_morph(
        self,
        source: np.ndarray,
        target: np.ndarray,
        factor: float,
    ) -> np.ndarray:
        """Simple crossfade morphing."""
        # Golden ratio crossfade curve
        curve = factor ** PHI
        
        return (1 - curve) * source + curve * target
    
    def _hybrid_morph(
        self,
        source: np.ndarray,
        target: np.ndarray,
        factor: float,
    ) -> np.ndarray:
        """Hybrid morphing combining multiple methods."""
        # Spectral morph for high frequencies
        spectral = self._spectral_morph(source, target, factor)
        
        # Temporal morph for low frequencies
        temporal = self._temporal_morph(source, target, factor)
        
        # Separate by frequency
        fft_spectral = np.fft.rfft(spectral)
        fft_temporal = np.fft.rfft(temporal)
        freqs = np.fft.rfftfreq(len(source), 1/self.sr)
        
        # Crossover at 500Hz
        crossover = 500
        blend = np.clip((freqs - crossover) / 500, 0, 1)
        
        # Combine
        combined = (1 - blend) * fft_temporal + blend * fft_spectral
        
        return np.fft.irfft(combined, len(source))
    
    def _spectral_morph_frame(
        self,
        source_frame: np.ndarray,
        target_frame: np.ndarray,
        factor: float,
    ) -> np.ndarray:
        """Spectral morph for a single frame."""
        source_fft = np.fft.rfft(source_frame)
        target_fft = np.fft.rfft(target_frame)
        
        source_mag = np.abs(source_fft)
        target_mag = np.abs(target_fft)
        source_phase = np.angle(source_fft)
        target_phase = np.angle(target_fft)
        
        # Morph
        morphed_mag = (1 - factor) * source_mag + factor * target_mag
        
        # Keep source phase for smoother morphing
        morphed_phase = source_phase
        
        morphed_fft = morphed_mag * np.exp(1j * morphed_phase)
        
        return np.fft.irfft(morphed_fft, len(source_frame))

