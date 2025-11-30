"""
fMRI Interface
Deep brain measurement through functional MRI simulation.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class fMRIResult:
    """Result of fMRI analysis."""
    audio: np.ndarray
    brain_activation_map: Dict[str, float]
    emotional_centers: Dict[str, float]
    cognitive_load: float


class fMRIInterface:
    """
    fMRI Interface: Measure deep brain activity.
    
    Brain regions analyzed:
    - Auditory cortex: Sound processing
    - Amygdala: Emotional response
    - Hippocampus: Memory formation
    - Prefrontal cortex: Cognitive processing
    - Nucleus accumbens: Reward/pleasure
    - Insula: Emotional awareness
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize fMRI Interface."""
        self.sr = sr
        
        # Brain region frequency sensitivities
        self.region_sensitivities = {
            'auditory_cortex': (100, 8000),    # Primary sound processing
            'amygdala': (200, 2000),           # Emotional frequencies
            'hippocampus': (300, 3000),        # Memory-related
            'prefrontal': (1000, 4000),        # Cognitive processing
            'nucleus_accumbens': (60, 500),    # Bass pleasure
            'insula': (2000, 6000),            # Emotional awareness
        }
        
        logger.info("fMRIInterface initialized")
    
    def analyze(self, audio: np.ndarray) -> Dict[str, float]:
        """
        Analyze brain activation from audio.
        
        Args:
            audio: Input audio
            
        Returns:
            Dict of brain region -> activation level
        """
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        activations = {}
        
        for region, (low_freq, high_freq) in self.region_sensitivities.items():
            mask = (freqs >= low_freq) & (freqs <= high_freq)
            if np.any(mask):
                activation = np.mean(fft[mask]) / (np.mean(fft) + 1e-10)
                activations[region] = min(1.0, activation)
            else:
                activations[region] = 0.0
        
        return activations
    
    def optimize_for_region(
        self,
        audio: np.ndarray,
        target_region: str,
        target_activation: float = 0.8,
    ) -> np.ndarray:
        """
        Optimize audio for specific brain region activation.
        
        Args:
            audio: Input audio
            target_region: Brain region to target
            target_activation: Target activation level
            
        Returns:
            Optimized audio
        """
        if target_region not in self.region_sensitivities:
            return audio
        
        low_freq, high_freq = self.region_sensitivities[target_region]
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Calculate current activation
        mask = (freqs >= low_freq) & (freqs <= high_freq)
        current = np.mean(np.abs(fft[mask])) / (np.mean(np.abs(fft)) + 1e-10)
        
        # Adjust to reach target
        if current > 0:
            boost_factor = target_activation / current
            boost_factor = np.clip(boost_factor, 0.5, 2.0)
            
            fft[mask] *= boost_factor
        
        return np.fft.irfft(fft, len(audio)).astype(np.float32)
    
    def get_emotional_profile(self, audio: np.ndarray) -> Dict[str, float]:
        """Get emotional profile from brain activation."""
        activations = self.analyze(audio)
        
        return {
            'pleasure': activations.get('nucleus_accumbens', 0.5),
            'emotional_intensity': activations.get('amygdala', 0.5),
            'awareness': activations.get('insula', 0.5),
            'memory': activations.get('hippocampus', 0.5),
            'cognitive': activations.get('prefrontal', 0.5),
        }
