"""
Reality Synthesizer
Synthesize optimal reality from components.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class SynthesizedReality:
    """A synthesized reality."""
    audio: np.ndarray
    quality_score: float
    transcendence_score: float
    components_used: List[str]


class RealitySynthesizer:
    """
    Synthesize optimal reality from components.
    
    - Combine best aspects of all realities
    - Optimize for transcendence
    - Create new realities
    - Synthesize perfection
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Reality Synthesizer."""
        self.sr = sr
        
        logger.info("RealitySynthesizer initialized")
    
    def synthesize(
        self,
        components: Dict[str, np.ndarray],
        target_transcendence: float = 0.95,
    ) -> SynthesizedReality:
        """
        Synthesize optimal reality.
        
        Args:
            components: Dict of component name -> audio
            target_transcendence: Target transcendence score
            
        Returns:
            SynthesizedReality
        """
        if not components:
            return SynthesizedReality(np.array([]), 0.0, 0.0, [])
        
        # Evaluate each component
        evaluated = {}
        for name, audio in components.items():
            quality = self._evaluate_quality(audio)
            transcendence = self._evaluate_transcendence(audio)
            evaluated[name] = {
                'audio': audio,
                'quality': quality,
                'transcendence': transcendence,
            }
        
        # Golden ratio weighted synthesis
        result = self._golden_synthesis(evaluated)
        
        # Iteratively optimize
        for _ in range(10):
            current_trans = self._evaluate_transcendence(result)
            if current_trans >= target_transcendence:
                break
            
            result = self._optimize_for_transcendence(result)
        
        final_quality = self._evaluate_quality(result)
        final_transcendence = self._evaluate_transcendence(result)
        
        return SynthesizedReality(
            audio=result.astype(np.float32),
            quality_score=final_quality,
            transcendence_score=final_transcendence,
            components_used=list(components.keys()),
        )
    
    def _golden_synthesis(
        self,
        evaluated: Dict[str, Dict[str, Any]],
    ) -> np.ndarray:
        """Synthesize using golden ratio."""
        # Sort by transcendence
        sorted_items = sorted(
            evaluated.items(),
            key=lambda x: x[1]['transcendence'],
            reverse=True
        )
        
        # Golden ratio weights
        weights = [1.0 / (PHI ** i) for i in range(len(sorted_items))]
        total = sum(weights)
        weights = [w / total for w in weights]
        
        result = np.zeros_like(sorted_items[0][1]['audio'], dtype=np.float64)
        
        for (name, data), weight in zip(sorted_items, weights):
            result += weight * data['audio']
        
        return result
    
    def _optimize_for_transcendence(self, audio: np.ndarray) -> np.ndarray:
        """Optimize audio for transcendence."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Align phases to golden ratio intervals
        golden_interval = np.pi / PHI
        aligned = np.round(phase / golden_interval) * golden_interval
        
        # Gradual alignment
        new_phase = 0.9 * phase + 0.1 * aligned
        
        # Enhance golden ratio harmonics
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        for base_freq in [100, 200, 440]:
            for multiplier in [PHI, PHI**2, 1/PHI]:
                target_freq = base_freq * multiplier
                idx = np.argmin(np.abs(freqs - target_freq))
                if idx < len(magnitude):
                    magnitude[idx] *= 1.02
        
        return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(audio))
    
    def _evaluate_quality(self, audio: np.ndarray) -> float:
        """Evaluate quality."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        return (peak_score + rms_score) / 2
    
    def _evaluate_transcendence(self, audio: np.ndarray) -> float:
        """Evaluate transcendence."""
        if len(audio) == 0:
            return 0.0
        
        quality = self._evaluate_quality(audio)
        
        # Phase coherence
        fft = np.fft.rfft(audio)
        phase = np.angle(fft)
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        # Golden ratio presence
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        magnitude = np.abs(fft)
        
        peaks = []
        for i in range(1, len(magnitude) - 1):
            if magnitude[i] > magnitude[i-1] and magnitude[i] > magnitude[i+1]:
                if freqs[i] > 50:
                    peaks.append(freqs[i])
        
        golden_score = 0.5
        if len(peaks) >= 2:
            golden_count = 0
            for i in range(len(peaks) - 1):
                ratio = peaks[i+1] / (peaks[i] + 1e-10)
                if abs(ratio - PHI) < 0.1 or abs(ratio - 1/PHI) < 0.1:
                    golden_count += 1
            golden_score = min(1.0, golden_count / (len(peaks) - 1) + 0.5)
        
        # Weighted combination
        return (quality + coherence * PHI + golden_score * PHI * PHI) / (1 + PHI + PHI * PHI)

