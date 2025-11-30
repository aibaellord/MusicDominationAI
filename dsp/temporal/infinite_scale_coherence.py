"""
Infinite Scale Coherence
Achieve coherence at all time scales from samples to infinite.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


class ScaleLevel(Enum):
    """Time scale levels."""
    SAMPLE = "sample"           # ~23 microseconds at 44.1kHz
    MICROSECOND = "microsecond" # ~1000 samples
    MILLISECOND = "millisecond" # ~44 samples
    CENTISECOND = "centisecond" # ~441 samples
    DECISECOND = "decisecond"   # ~4410 samples
    SECOND = "second"           # 44100 samples
    MINUTE = "minute"           # ~2.6M samples
    INFINITE = "infinite"       # Full duration


@dataclass
class ScaleCoherence:
    """Coherence at a specific scale."""
    scale: ScaleLevel
    coherence: float
    window_samples: int
    optimizations_applied: int


@dataclass
class InfiniteScaleResult:
    """Result of infinite scale coherence optimization."""
    audio: np.ndarray
    scale_coherences: List[ScaleCoherence]
    overall_coherence: float
    scales_optimized: int


class InfiniteScaleCoherence:
    """
    Achieve coherence at infinite time scales.
    
    - Sample-level: Perfect phase coherence
    - Microsecond: Perfect transient coherence
    - Millisecond: Perfect rhythm coherence
    - Second: Perfect phrase coherence
    - Minute: Perfect section coherence
    - Hour: Perfect album coherence
    - ... (infinite scales)
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Infinite Scale Coherence."""
        self.sr = sr
        
        # Define scale windows in samples
        self.scale_windows = {
            ScaleLevel.SAMPLE: 1,
            ScaleLevel.MICROSECOND: max(1, sr // 1000),  # ~1ms
            ScaleLevel.MILLISECOND: max(1, sr // 100),   # ~10ms
            ScaleLevel.CENTISECOND: sr // 10,            # 100ms
            ScaleLevel.DECISECOND: sr,                   # 1s
            ScaleLevel.SECOND: sr * 10,                  # 10s
            ScaleLevel.MINUTE: sr * 60,                  # 1min
            ScaleLevel.INFINITE: None,                   # Full duration
        }
        
        logger.info("InfiniteScaleCoherence initialized")
    
    def optimize_all_scales(
        self,
        audio: np.ndarray,
        target_coherence: float = 0.95,
    ) -> InfiniteScaleResult:
        """
        Optimize coherence at all scales.
        
        Args:
            audio: Input audio
            target_coherence: Target coherence (0-1)
            
        Returns:
            InfiniteScaleResult with optimized audio
        """
        logger.info("Optimizing coherence at all scales...")
        
        current = audio.copy()
        scale_coherences = []
        
        # Process from smallest to largest scale
        for scale in ScaleLevel:
            window = self.scale_windows[scale]
            
            if window is None:
                window = len(audio)
            
            if window > len(audio):
                continue
            
            # Measure current coherence
            initial_coherence = self._measure_scale_coherence(current, window)
            
            # Optimize if below target
            optimizations = 0
            if initial_coherence < target_coherence:
                current = self._optimize_scale(current, window, target_coherence)
                optimizations = 1
            
            # Measure final coherence
            final_coherence = self._measure_scale_coherence(current, window)
            
            scale_coherences.append(ScaleCoherence(
                scale=scale,
                coherence=final_coherence,
                window_samples=window,
                optimizations_applied=optimizations,
            ))
        
        # Calculate overall coherence
        overall = np.mean([sc.coherence for sc in scale_coherences])
        scales_optimized = sum(sc.optimizations_applied for sc in scale_coherences)
        
        logger.info(f"Infinite scale optimization complete: overall={overall:.3f}")
        
        return InfiniteScaleResult(
            audio=current.astype(np.float32),
            scale_coherences=scale_coherences,
            overall_coherence=overall,
            scales_optimized=scales_optimized,
        )
    
    def optimize_scale(
        self,
        audio: np.ndarray,
        scale: ScaleLevel,
    ) -> np.ndarray:
        """Optimize coherence at a specific scale."""
        window = self.scale_windows[scale]
        if window is None:
            window = len(audio)
        
        return self._optimize_scale(audio, window, target_coherence=0.95)
    
    def _measure_scale_coherence(
        self,
        audio: np.ndarray,
        window_size: int,
    ) -> float:
        """Measure coherence at a specific scale."""
        if len(audio) < window_size * 2:
            return 1.0
        
        # Measure phase coherence at this scale
        coherences = []
        
        for start in range(0, len(audio) - window_size, window_size):
            window = audio[start:start + window_size]
            
            # Phase coherence within window
            fft = np.fft.rfft(window)
            phase = np.angle(fft)
            phase_diff = np.diff(phase)
            
            coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
            coherences.append(coherence)
        
        return np.mean(coherences) if coherences else 1.0
    
    def _optimize_scale(
        self,
        audio: np.ndarray,
        window_size: int,
        target_coherence: float,
    ) -> np.ndarray:
        """Optimize coherence at a specific scale."""
        result = audio.copy()
        
        for start in range(0, len(audio) - window_size, window_size // 2):
            end = start + window_size
            window = result[start:end]
            
            # Measure current coherence
            current = self._measure_window_coherence(window)
            
            if current < target_coherence:
                # Apply coherence optimization
                optimized = self._optimize_window_coherence(window, target_coherence)
                
                # Crossfade with original
                fade_len = min(64, window_size // 4)
                if fade_len > 0:
                    fade_in = np.linspace(0, 1, fade_len)
                    fade_out = np.linspace(1, 0, fade_len)
                    
                    optimized[:fade_len] = (
                        fade_in * optimized[:fade_len] + 
                        fade_out * window[:fade_len]
                    )
                
                result[start:end] = optimized
        
        return result
    
    def _measure_window_coherence(self, window: np.ndarray) -> float:
        """Measure coherence of a single window."""
        fft = np.fft.rfft(window)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        
        return 1.0 - min(1.0, np.std(phase_diff) / np.pi)
    
    def _optimize_window_coherence(
        self,
        window: np.ndarray,
        target: float,
    ) -> np.ndarray:
        """Optimize coherence of a single window."""
        fft = np.fft.rfft(window)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Align phases to golden ratio intervals
        golden_interval = np.pi / PHI
        aligned = np.round(phase / golden_interval) * golden_interval
        
        # Blend toward aligned
        blend = (target - self._measure_window_coherence(window)) * 0.5
        blend = np.clip(blend, 0, 0.5)
        
        new_phase = (1 - blend) * phase + blend * aligned
        
        return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(window))

