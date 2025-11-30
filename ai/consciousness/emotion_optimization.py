"""
Emotion Optimization
Optimize audio for specific emotional responses.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class EmotionOptimizationResult:
    """Result of emotion optimization."""
    audio: np.ndarray
    target_emotion: str
    achieved_score: float
    features_adjusted: List[str]


class EmotionOptimization:
    """
    Optimize audio for emotional response.
    
    Emotions and their audio correlates:
    - Happy: Major mode, bright, uptempo
    - Sad: Minor mode, dark, slow
    - Energetic: High energy, strong transients
    - Calm: Smooth, low dynamics, warm
    - Tense: Dissonance, unpredictable
    - Peaceful: Consonant, predictable, soft
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Emotion Optimization."""
        self.sr = sr
        
        # Emotion profiles
        self.emotion_profiles = {
            'happy': {
                'brightness': 0.7,
                'energy': 0.6,
                'harmonicity': 0.8,
                'dynamics': 0.6,
            },
            'sad': {
                'brightness': 0.3,
                'energy': 0.3,
                'harmonicity': 0.6,
                'dynamics': 0.3,
            },
            'energetic': {
                'brightness': 0.6,
                'energy': 0.9,
                'harmonicity': 0.5,
                'dynamics': 0.8,
            },
            'calm': {
                'brightness': 0.4,
                'energy': 0.3,
                'harmonicity': 0.9,
                'dynamics': 0.2,
            },
            'tense': {
                'brightness': 0.5,
                'energy': 0.7,
                'harmonicity': 0.3,
                'dynamics': 0.7,
            },
            'peaceful': {
                'brightness': 0.5,
                'energy': 0.2,
                'harmonicity': 0.9,
                'dynamics': 0.2,
            },
        }
        
        logger.info("EmotionOptimization initialized")
    
    def optimize(
        self,
        audio: np.ndarray,
        target_emotion: str,
    ) -> EmotionOptimizationResult:
        """
        Optimize for target emotion.
        
        Args:
            audio: Input audio
            target_emotion: Target emotion
            
        Returns:
            EmotionOptimizationResult
        """
        if target_emotion not in self.emotion_profiles:
            target_emotion = 'happy'
        
        profile = self.emotion_profiles[target_emotion]
        features_adjusted = []
        
        current = audio.copy()
        
        # Analyze current features
        current_features = self._analyze_features(current)
        
        # Adjust brightness
        if abs(current_features['brightness'] - profile['brightness']) > 0.1:
            current = self._adjust_brightness(current, profile['brightness'])
            features_adjusted.append('brightness')
        
        # Adjust energy
        if abs(current_features['energy'] - profile['energy']) > 0.1:
            current = self._adjust_energy(current, profile['energy'])
            features_adjusted.append('energy')
        
        # Adjust harmonicity
        if abs(current_features['harmonicity'] - profile['harmonicity']) > 0.1:
            current = self._adjust_harmonicity(current, profile['harmonicity'])
            features_adjusted.append('harmonicity')
        
        # Adjust dynamics
        if abs(current_features['dynamics'] - profile['dynamics']) > 0.1:
            current = self._adjust_dynamics(current, profile['dynamics'])
            features_adjusted.append('dynamics')
        
        # Calculate achieved score
        final_features = self._analyze_features(current)
        score = self._calculate_score(final_features, profile)
        
        return EmotionOptimizationResult(
            audio=current.astype(np.float32),
            target_emotion=target_emotion,
            achieved_score=score,
            features_adjusted=features_adjusted,
        )
    
    def _analyze_features(self, audio: np.ndarray) -> Dict[str, float]:
        """Analyze emotional features."""
        if len(audio) == 0:
            return {'brightness': 0.5, 'energy': 0.5, 'harmonicity': 0.5, 'dynamics': 0.5}
        
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Brightness
        high_energy = np.sum(fft[freqs > 4000])
        total_energy = np.sum(fft) + 1e-10
        brightness = min(1.0, high_energy / total_energy * 5)
        
        # Energy
        rms = np.sqrt(np.mean(audio ** 2))
        energy = min(1.0, rms / 0.2)
        
        # Harmonicity
        phase = np.angle(np.fft.rfft(audio))
        phase_diff = np.diff(phase)
        harmonicity = 1 - min(1, np.std(phase_diff) / np.pi)
        
        # Dynamics
        peak = np.max(np.abs(audio))
        dynamics = min(1.0, (peak / (rms + 1e-10)) / 10)
        
        return {
            'brightness': brightness,
            'energy': energy,
            'harmonicity': harmonicity,
            'dynamics': dynamics,
        }
    
    def _adjust_brightness(
        self,
        audio: np.ndarray,
        target: float,
    ) -> np.ndarray:
        """Adjust brightness."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        current = self._analyze_features(audio)['brightness']
        direction = target - current
        
        boost = 1 + direction * np.clip((freqs - 3000) / 3000, 0, 1) * 0.5
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _adjust_energy(
        self,
        audio: np.ndarray,
        target: float,
    ) -> np.ndarray:
        """Adjust energy level."""
        current_rms = np.sqrt(np.mean(audio ** 2))
        target_rms = target * 0.2
        
        if current_rms > 0:
            gain = target_rms / current_rms
            gain = np.clip(gain, 0.5, 2.0)
            return audio * gain
        
        return audio
    
    def _adjust_harmonicity(
        self,
        audio: np.ndarray,
        target: float,
    ) -> np.ndarray:
        """Adjust harmonicity."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Align phases for higher harmonicity
        golden_interval = np.pi / PHI
        aligned = np.round(phase / golden_interval) * golden_interval
        
        blend = target * 0.3
        new_phase = (1 - blend) * phase + blend * aligned
        
        return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(audio))
    
    def _adjust_dynamics(
        self,
        audio: np.ndarray,
        target: float,
    ) -> np.ndarray:
        """Adjust dynamics."""
        if target < 0.5:
            # Compress
            threshold = 0.3
            ratio = 1 + (0.5 - target) * 4
            above = np.abs(audio) > threshold
            result = audio.copy()
            result[above] = np.sign(audio[above]) * (
                threshold + (np.abs(audio[above]) - threshold) / ratio
            )
            return result
        else:
            # Expand
            threshold = 0.2
            ratio = 1 + (target - 0.5) * 0.5
            above = np.abs(audio) > threshold
            result = audio.copy()
            result[above] = np.sign(audio[above]) * (
                threshold + (np.abs(audio[above]) - threshold) * ratio
            )
            return np.clip(result, -1, 1)
    
    def _calculate_score(
        self,
        features: Dict[str, float],
        profile: Dict[str, float],
    ) -> float:
        """Calculate emotional match score."""
        errors = []
        for key, target in profile.items():
            current = features.get(key, 0.5)
            errors.append(abs(current - target))
        
        return 1 - np.mean(errors)
