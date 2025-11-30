"""
EEG Interface
Brain wave measurement and optimization.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class EEGResult:
    """Result of EEG-based optimization."""
    audio: np.ndarray
    alpha_alignment: float
    theta_alignment: float
    beta_alignment: float
    gamma_alignment: float


@dataclass
class BrainWaves:
    """Brain wave measurements."""
    delta: float  # 0.5-4 Hz - Deep sleep
    theta: float  # 4-8 Hz - Drowsiness, creativity
    alpha: float  # 8-12 Hz - Relaxation
    beta: float   # 12-30 Hz - Active thinking
    gamma: float  # 30-100 Hz - Peak performance


class EEGInterface:
    """
    EEG Interface: Measure and optimize for brain activity.
    
    Brain wave bands:
    - Delta (0.5-4 Hz): Deep sleep, healing
    - Theta (4-8 Hz): Creativity, intuition, meditation
    - Alpha (8-12 Hz): Relaxation, calm focus
    - Beta (12-30 Hz): Active thinking, problem-solving
    - Gamma (30-100 Hz): Peak performance, insight
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize EEG Interface."""
        self.sr = sr
        
        # Brain wave frequency bands
        self.bands = {
            'delta': (0.5, 4),
            'theta': (4, 8),
            'alpha': (8, 12),
            'beta': (12, 30),
            'gamma': (30, 100),
        }
        
        logger.info("EEGInterface initialized")
    
    def measure_brain_waves(self, audio: np.ndarray) -> BrainWaves:
        """
        Measure brain wave presence in audio.
        
        Args:
            audio: Input audio
            
        Returns:
            BrainWaves measurement
        """
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        waves = {}
        for band_name, (low, high) in self.bands.items():
            mask = (freqs >= low) & (freqs <= high)
            if np.any(mask):
                waves[band_name] = np.mean(fft[mask]) / (np.mean(fft) + 1e-10)
            else:
                waves[band_name] = 0.0
        
        return BrainWaves(
            delta=min(1.0, waves.get('delta', 0)),
            theta=min(1.0, waves.get('theta', 0)),
            alpha=min(1.0, waves.get('alpha', 0)),
            beta=min(1.0, waves.get('beta', 0)),
            gamma=min(1.0, waves.get('gamma', 0)),
        )
    
    def optimize(
        self,
        audio: np.ndarray,
        target_state: str = 'relaxed_focus',
    ) -> EEGResult:
        """
        Optimize audio for target brain state.
        
        Args:
            audio: Input audio
            target_state: 'relaxed_focus', 'creative', 'energized', 'calm'
            
        Returns:
            EEGResult with optimized audio
        """
        # Target wave profiles
        target_profiles = {
            'relaxed_focus': {'alpha': 1.0, 'theta': 0.5, 'beta': 0.3},
            'creative': {'theta': 1.0, 'alpha': 0.7, 'gamma': 0.3},
            'energized': {'beta': 1.0, 'gamma': 0.5, 'alpha': 0.2},
            'calm': {'alpha': 1.0, 'delta': 0.5, 'theta': 0.7},
        }
        
        profile = target_profiles.get(target_state, target_profiles['relaxed_focus'])
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Enhance target frequencies
        for band_name, target_level in profile.items():
            if band_name in self.bands:
                low, high = self.bands[band_name]
                mask = (freqs >= low) & (freqs <= high)
                if np.any(mask):
                    # Boost based on target
                    boost = 1 + (target_level - 0.5) * 0.2
                    fft[mask] *= boost
        
        result = np.fft.irfft(fft, len(audio))
        
        # Measure alignments
        waves = self.measure_brain_waves(result)
        
        return EEGResult(
            audio=result.astype(np.float32),
            alpha_alignment=waves.alpha,
            theta_alignment=waves.theta,
            beta_alignment=waves.beta,
            gamma_alignment=waves.gamma,
        )
    
    def optimize_for_wave(
        self,
        audio: np.ndarray,
        wave_type: str,
        target_level: float = 0.8,
    ) -> np.ndarray:
        """Optimize for specific brain wave."""
        if wave_type not in self.bands:
            return audio
        
        low, high = self.bands[wave_type]
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        mask = (freqs >= low) & (freqs <= high)
        if np.any(mask):
            current = np.mean(np.abs(fft[mask])) / (np.mean(np.abs(fft)) + 1e-10)
            if current > 0:
                boost = target_level / current
                boost = np.clip(boost, 0.5, 2.0)
                fft[mask] *= boost
        
        return np.fft.irfft(fft, len(audio)).astype(np.float32)
