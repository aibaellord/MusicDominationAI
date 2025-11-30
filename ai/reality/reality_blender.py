"""
Reality Blender
Blend optimal aspects from each reality.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

from .multi_reality_processor import RealityState

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class BlendResult:
    """Result of reality blending."""
    audio: np.ndarray
    contributing_realities: int
    blend_quality: float
    transcendence_achieved: float


class RealityBlender:
    """
    Blend optimal aspects from multiple realities.
    
    - Frequency domain blending
    - Temporal domain blending
    - Perception-weighted blending
    - Golden ratio blending
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Reality Blender."""
        self.sr = sr
        
        logger.info("RealityBlender initialized")
    
    def blend(
        self,
        realities: List[RealityState],
        method: str = 'golden',
    ) -> BlendResult:
        """
        Blend realities.
        
        Args:
            realities: List of reality states
            method: 'weighted', 'frequency', 'temporal', 'golden'
            
        Returns:
            BlendResult
        """
        if not realities:
            return BlendResult(np.array([]), 0, 0.0, 0.0)
        
        if method == 'weighted':
            return self._weighted_blend(realities)
        elif method == 'frequency':
            return self._frequency_blend(realities)
        elif method == 'temporal':
            return self._temporal_blend(realities)
        elif method == 'golden':
            return self._golden_blend(realities)
        else:
            return self._golden_blend(realities)
    
    def _weighted_blend(self, realities: List[RealityState]) -> BlendResult:
        """Quality-weighted blend."""
        total_weight = sum(r.quality_score for r in realities)
        
        if total_weight == 0:
            return BlendResult(realities[0].audio, 1, 0.0, 0.0)
        
        result = np.zeros_like(realities[0].audio, dtype=np.float64)
        
        for reality in realities:
            weight = reality.quality_score / total_weight
            result += weight * reality.audio
        
        quality = self._calculate_quality(result)
        transcendence = self._calculate_transcendence(result)
        
        return BlendResult(
            audio=result.astype(np.float32),
            contributing_realities=len(realities),
            blend_quality=quality,
            transcendence_achieved=transcendence,
        )
    
    def _frequency_blend(self, realities: List[RealityState]) -> BlendResult:
        """Blend best frequencies from each reality."""
        if not realities:
            return BlendResult(np.array([]), 0, 0.0, 0.0)
        
        audio_len = len(realities[0].audio)
        
        # FFT of all realities
        reality_ffts = [np.fft.rfft(r.audio) for r in realities]
        
        # For each frequency, select best reality
        result_fft = np.zeros(len(reality_ffts[0]), dtype=complex)
        
        for freq_idx in range(len(result_fft)):
            # Find reality with best quality at this frequency
            best_mag = 0
            best_phase = 0
            best_weight = 0
            
            for i, fft in enumerate(reality_ffts):
                weight = realities[i].quality_score
                mag = np.abs(fft[freq_idx])
                phase = np.angle(fft[freq_idx])
                
                if mag * weight > best_mag * best_weight:
                    best_mag = mag
                    best_phase = phase
                    best_weight = weight
            
            result_fft[freq_idx] = best_mag * np.exp(1j * best_phase)
        
        result = np.fft.irfft(result_fft, audio_len)
        
        quality = self._calculate_quality(result)
        transcendence = self._calculate_transcendence(result)
        
        return BlendResult(
            audio=result.astype(np.float32),
            contributing_realities=len(realities),
            blend_quality=quality,
            transcendence_achieved=transcendence,
        )
    
    def _temporal_blend(self, realities: List[RealityState]) -> BlendResult:
        """Blend best time segments from each reality."""
        if not realities:
            return BlendResult(np.array([]), 0, 0.0, 0.0)
        
        audio_len = len(realities[0].audio)
        segment_size = max(256, audio_len // 100)
        
        result = np.zeros(audio_len, dtype=np.float32)
        
        for start in range(0, audio_len, segment_size):
            end = min(start + segment_size, audio_len)
            
            # Find best reality for this segment
            best_segment = None
            best_quality = -1
            
            for reality in realities:
                segment = reality.audio[start:end]
                quality = self._calculate_segment_quality(segment) * reality.quality_score
                
                if quality > best_quality:
                    best_quality = quality
                    best_segment = segment
            
            if best_segment is not None:
                result[start:end] = best_segment
        
        quality = self._calculate_quality(result)
        transcendence = self._calculate_transcendence(result)
        
        return BlendResult(
            audio=result,
            contributing_realities=len(realities),
            blend_quality=quality,
            transcendence_achieved=transcendence,
        )
    
    def _golden_blend(self, realities: List[RealityState]) -> BlendResult:
        """Blend using golden ratio relationships."""
        # Sort by quality
        sorted_realities = sorted(realities, key=lambda r: r.quality_score, reverse=True)
        
        # Golden ratio weights: 1, 1/φ, 1/φ², ...
        weights = np.array([1.0 / (PHI ** i) for i in range(len(sorted_realities))])
        weights = weights / np.sum(weights)
        
        result = np.zeros_like(sorted_realities[0].audio, dtype=np.float64)
        
        for reality, weight in zip(sorted_realities, weights):
            result += weight * reality.audio
        
        quality = self._calculate_quality(result)
        transcendence = self._calculate_transcendence(result)
        
        return BlendResult(
            audio=result.astype(np.float32),
            contributing_realities=len(realities),
            blend_quality=quality,
            transcendence_achieved=transcendence,
        )
    
    def _calculate_quality(self, audio: np.ndarray) -> float:
        """Calculate quality score."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        return (peak_score + rms_score) / 2
    
    def _calculate_segment_quality(self, segment: np.ndarray) -> float:
        """Calculate quality of a segment."""
        if len(segment) == 0:
            return 0.0
        
        rms = np.sqrt(np.mean(segment ** 2))
        return min(1.0, rms / 0.1) if rms > 0.01 else 0.5
    
    def _calculate_transcendence(self, audio: np.ndarray) -> float:
        """Calculate transcendence score."""
        if len(audio) == 0:
            return 0.0
        
        quality = self._calculate_quality(audio)
        
        # Phase coherence
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        return (quality + coherence * PHI) / (1 + PHI)

