"""
Neural Consensus
Reach consensus from multiple neural patterns.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class NeuralConsensusResult:
    """Result of neural consensus."""
    audio: np.ndarray
    consensus_score: float
    patterns_used: int


class NeuralConsensus:
    """
    Reach neural consensus from patterns.
    
    Aggregate responses from simulated population
    to find universal optimal audio characteristics.
    """
    
    def __init__(self, sr: int = 44100, population_size: int = 100):
        """Initialize Neural Consensus."""
        self.sr = sr
        self.population_size = population_size
        
        logger.info(f"NeuralConsensus initialized: population={population_size}")
    
    def reach_consensus(self, audio: np.ndarray) -> NeuralConsensusResult:
        """
        Reach consensus across neural patterns.
        
        Args:
            audio: Input audio
            
        Returns:
            NeuralConsensusResult
        """
        # Generate variations
        variations = self._generate_variations(audio)
        
        # Score each variation
        scores = [self._score_variation(v) for v in variations]
        
        # Weighted consensus
        weights = np.array(scores)
        weights = weights / (np.sum(weights) + 1e-10)
        
        consensus = np.zeros_like(audio, dtype=np.float64)
        for var, weight in zip(variations, weights):
            consensus += weight * var
        
        consensus_score = np.mean(scores)
        
        return NeuralConsensusResult(
            audio=consensus.astype(np.float32),
            consensus_score=consensus_score,
            patterns_used=len(variations),
        )
    
    def _generate_variations(self, audio: np.ndarray) -> List[np.ndarray]:
        """Generate neural preference variations."""
        variations = [audio.copy()]
        
        for i in range(min(10, self.population_size)):
            variation = (i + 1) / 11  # 0.09 to 0.91
            
            # Brightness variation
            fft = np.fft.rfft(audio)
            freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
            boost = 1 + (variation - 0.5) * 0.2 * np.clip((freqs - 3000) / 3000, 0, 1)
            var_audio = np.fft.irfft(fft * boost, len(audio))
            variations.append(var_audio)
        
        return variations
    
    def _score_variation(self, audio: np.ndarray) -> float:
        """Score a variation based on universal preferences."""
        if len(audio) == 0:
            return 0.5
        
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Universal preferences
        scores = []
        
        # Phase coherence (universally preferred)
        phase = np.angle(np.fft.rfft(audio))
        phase_diff = np.diff(phase)
        coherence = 1 - min(1, np.std(phase_diff) / np.pi)
        scores.append(coherence)
        
        # Balanced spectrum
        if len(fft) >= 4:
            low = np.mean(fft[freqs < 200])
            mid = np.mean(fft[(freqs >= 200) & (freqs < 4000)])
            high = np.mean(fft[freqs >= 4000])
            balance = 1 - np.std([low, mid, high]) / (np.mean([low, mid, high]) + 1e-10)
            scores.append(min(1, balance))
        
        return np.mean(scores)
