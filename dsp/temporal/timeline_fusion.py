"""
Timeline Fusion
Fuse optimal results from multiple timelines.

Multiple fusion strategies for different optimization goals.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum
import logging

from .multi_timeline_processor import TimelineState

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


class FusionStrategy(Enum):
    """Fusion strategy types."""
    WEIGHTED_AVERAGE = "weighted_average"
    QUALITY_GATED = "quality_gated"
    FREQUENCY_SELECTIVE = "frequency_selective"
    TEMPORAL_SELECTIVE = "temporal_selective"
    GOLDEN_RATIO = "golden_ratio"
    OPTIMAL_ONLY = "optimal_only"


@dataclass
class FusionResult:
    """Result of timeline fusion."""
    audio: np.ndarray
    strategy_used: FusionStrategy
    contributing_timelines: int
    effective_weights: np.ndarray
    quality_score: float


class TimelineFusion:
    """
    Fuse multiple timelines into optimal result.
    
    Strategies:
    - Weighted Average: Simple quality-weighted blend
    - Quality Gated: Only include timelines above threshold
    - Frequency Selective: Different timelines for different frequencies
    - Temporal Selective: Different timelines for different time segments
    - Golden Ratio: Use golden ratio for optimal blending
    - Optimal Only: Use only the best timeline
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Timeline Fusion."""
        self.sr = sr
        
        logger.info("TimelineFusion initialized")
    
    def fuse(
        self,
        timelines: List[TimelineState],
        strategy: FusionStrategy = FusionStrategy.GOLDEN_RATIO,
        quality_threshold: float = 0.5,
    ) -> FusionResult:
        """
        Fuse timelines using specified strategy.
        
        Args:
            timelines: List of timeline states
            strategy: Fusion strategy to use
            quality_threshold: Threshold for quality gating
            
        Returns:
            FusionResult with fused audio
        """
        if not timelines:
            return FusionResult(
                audio=np.array([]),
                strategy_used=strategy,
                contributing_timelines=0,
                effective_weights=np.array([]),
                quality_score=0.0,
            )
        
        if strategy == FusionStrategy.WEIGHTED_AVERAGE:
            return self._weighted_average_fusion(timelines)
        elif strategy == FusionStrategy.QUALITY_GATED:
            return self._quality_gated_fusion(timelines, quality_threshold)
        elif strategy == FusionStrategy.FREQUENCY_SELECTIVE:
            return self._frequency_selective_fusion(timelines)
        elif strategy == FusionStrategy.TEMPORAL_SELECTIVE:
            return self._temporal_selective_fusion(timelines)
        elif strategy == FusionStrategy.GOLDEN_RATIO:
            return self._golden_ratio_fusion(timelines)
        elif strategy == FusionStrategy.OPTIMAL_ONLY:
            return self._optimal_only_fusion(timelines)
        else:
            return self._weighted_average_fusion(timelines)
    
    def _weighted_average_fusion(
        self,
        timelines: List[TimelineState],
    ) -> FusionResult:
        """Simple quality-weighted average."""
        qualities = np.array([t.quality_score for t in timelines])
        
        # Normalize to weights
        weights = qualities / (np.sum(qualities) + 1e-10)
        
        # Weighted sum
        result = np.zeros_like(timelines[0].audio, dtype=np.float64)
        for timeline, weight in zip(timelines, weights):
            result += weight * timeline.audio
        
        quality = self._calculate_quality(result)
        
        return FusionResult(
            audio=result.astype(np.float32),
            strategy_used=FusionStrategy.WEIGHTED_AVERAGE,
            contributing_timelines=len(timelines),
            effective_weights=weights,
            quality_score=quality,
        )
    
    def _quality_gated_fusion(
        self,
        timelines: List[TimelineState],
        threshold: float,
    ) -> FusionResult:
        """Only include timelines above quality threshold."""
        # Filter by quality
        good_timelines = [t for t in timelines if t.quality_score >= threshold]
        
        if not good_timelines:
            # Use best timeline if none pass threshold
            good_timelines = [max(timelines, key=lambda t: t.quality_score)]
        
        # Apply weighted average to filtered timelines
        qualities = np.array([t.quality_score for t in good_timelines])
        weights = qualities / (np.sum(qualities) + 1e-10)
        
        result = np.zeros_like(good_timelines[0].audio, dtype=np.float64)
        for timeline, weight in zip(good_timelines, weights):
            result += weight * timeline.audio
        
        # Build full weights array
        full_weights = np.zeros(len(timelines))
        for i, t in enumerate(timelines):
            if t in good_timelines:
                idx = good_timelines.index(t)
                full_weights[i] = weights[idx]
        
        quality = self._calculate_quality(result)
        
        return FusionResult(
            audio=result.astype(np.float32),
            strategy_used=FusionStrategy.QUALITY_GATED,
            contributing_timelines=len(good_timelines),
            effective_weights=full_weights,
            quality_score=quality,
        )
    
    def _frequency_selective_fusion(
        self,
        timelines: List[TimelineState],
    ) -> FusionResult:
        """Select different timelines for different frequencies."""
        if not timelines:
            return FusionResult(np.array([]), FusionStrategy.FREQUENCY_SELECTIVE, 0, np.array([]), 0.0)
        
        audio_len = len(timelines[0].audio)
        
        # Define frequency bands
        n_bands = min(4, len(timelines))
        
        # FFT of all timelines
        timeline_ffts = [np.fft.rfft(t.audio) for t in timelines]
        
        # For each band, select best timeline
        fft_len = len(timeline_ffts[0])
        band_size = fft_len // n_bands
        
        result_fft = np.zeros(fft_len, dtype=complex)
        contributing = set()
        
        for band in range(n_bands):
            start = band * band_size
            end = start + band_size if band < n_bands - 1 else fft_len
            
            # Find timeline with best quality for this band
            band_qualities = []
            for i, fft in enumerate(timeline_ffts):
                band_energy = np.sum(np.abs(fft[start:end]) ** 2)
                band_quality = band_energy * timelines[i].quality_score
                band_qualities.append((i, band_quality))
            
            best_idx = max(band_qualities, key=lambda x: x[1])[0]
            result_fft[start:end] = timeline_ffts[best_idx][start:end]
            contributing.add(best_idx)
        
        result = np.fft.irfft(result_fft, audio_len)
        
        # Build weights (binary for this strategy)
        weights = np.zeros(len(timelines))
        for idx in contributing:
            weights[idx] = 1.0 / len(contributing)
        
        quality = self._calculate_quality(result)
        
        return FusionResult(
            audio=result.astype(np.float32),
            strategy_used=FusionStrategy.FREQUENCY_SELECTIVE,
            contributing_timelines=len(contributing),
            effective_weights=weights,
            quality_score=quality,
        )
    
    def _temporal_selective_fusion(
        self,
        timelines: List[TimelineState],
    ) -> FusionResult:
        """Select different timelines for different time segments."""
        if not timelines:
            return FusionResult(np.array([]), FusionStrategy.TEMPORAL_SELECTIVE, 0, np.array([]), 0.0)
        
        audio_len = len(timelines[0].audio)
        
        # Define time segments
        segment_size = max(int(self.sr * 0.1), audio_len // 10)  # 100ms or 10 segments
        n_segments = audio_len // segment_size
        
        result = np.zeros(audio_len, dtype=np.float32)
        contributing = set()
        
        for seg in range(n_segments):
            start = seg * segment_size
            end = min(start + segment_size, audio_len)
            
            # Find best timeline for this segment
            segment_qualities = []
            for i, t in enumerate(timelines):
                segment = t.audio[start:end]
                seg_quality = self._calculate_quality(segment) * t.quality_score
                segment_qualities.append((i, seg_quality))
            
            best_idx = max(segment_qualities, key=lambda x: x[1])[0]
            result[start:end] = timelines[best_idx].audio[start:end]
            contributing.add(best_idx)
        
        # Handle remaining samples
        if n_segments * segment_size < audio_len:
            best_idx = max(range(len(timelines)), key=lambda i: timelines[i].quality_score)
            result[n_segments * segment_size:] = timelines[best_idx].audio[n_segments * segment_size:]
        
        # Crossfade between segments
        result = self._crossfade_segments(result, segment_size)
        
        weights = np.zeros(len(timelines))
        for idx in contributing:
            weights[idx] = 1.0 / len(contributing)
        
        quality = self._calculate_quality(result)
        
        return FusionResult(
            audio=result,
            strategy_used=FusionStrategy.TEMPORAL_SELECTIVE,
            contributing_timelines=len(contributing),
            effective_weights=weights,
            quality_score=quality,
        )
    
    def _golden_ratio_fusion(
        self,
        timelines: List[TimelineState],
    ) -> FusionResult:
        """Fuse using golden ratio relationships."""
        # Sort by quality
        sorted_timelines = sorted(timelines, key=lambda t: t.quality_score, reverse=True)
        
        # Golden ratio weights: 1, 1/φ, 1/φ², ...
        weights = np.array([1.0 / (PHI ** i) for i in range(len(sorted_timelines))])
        weights = weights / np.sum(weights)
        
        # Weighted sum
        result = np.zeros_like(sorted_timelines[0].audio, dtype=np.float64)
        for timeline, weight in zip(sorted_timelines, weights):
            result += weight * timeline.audio
        
        # Map back to original order
        full_weights = np.zeros(len(timelines))
        for i, t in enumerate(timelines):
            sorted_idx = sorted_timelines.index(t)
            full_weights[i] = weights[sorted_idx]
        
        quality = self._calculate_quality(result)
        
        return FusionResult(
            audio=result.astype(np.float32),
            strategy_used=FusionStrategy.GOLDEN_RATIO,
            contributing_timelines=len(timelines),
            effective_weights=full_weights,
            quality_score=quality,
        )
    
    def _optimal_only_fusion(
        self,
        timelines: List[TimelineState],
    ) -> FusionResult:
        """Use only the best timeline."""
        best = max(timelines, key=lambda t: t.quality_score)
        
        weights = np.zeros(len(timelines))
        best_idx = timelines.index(best)
        weights[best_idx] = 1.0
        
        return FusionResult(
            audio=best.audio.copy(),
            strategy_used=FusionStrategy.OPTIMAL_ONLY,
            contributing_timelines=1,
            effective_weights=weights,
            quality_score=best.quality_score,
        )
    
    def _calculate_quality(self, audio: np.ndarray) -> float:
        """Calculate quality of audio."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        return (peak_score + rms_score) / 2
    
    def _crossfade_segments(
        self,
        audio: np.ndarray,
        segment_size: int,
    ) -> np.ndarray:
        """Apply crossfade between segments."""
        fade_len = min(256, segment_size // 4)
        result = audio.copy()
        
        n_segments = len(audio) // segment_size
        
        for seg in range(1, n_segments):
            pos = seg * segment_size
            if pos + fade_len <= len(audio):
                fade_out = np.linspace(1, 0, fade_len)
                fade_in = np.linspace(0, 1, fade_len)
                
                # Simple crossfade
                before = result[pos - fade_len:pos] * fade_out
                after = result[pos:pos + fade_len] * fade_in
                result[pos - fade_len:pos] = before + result[pos - fade_len:pos] * (1 - fade_out)
        
        return result

