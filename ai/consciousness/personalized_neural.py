"""
Personalized Neural
Personalize audio to individual neural patterns.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class PersonalizedResult:
    """Result of personalization."""
    audio: np.ndarray
    adaptation_score: float
    profile_used: str


class PersonalizedNeural:
    """
    Personalize audio to individual neural patterns.
    
    - Learn individual preferences
    - Adapt processing to listener
    - Store personalization profiles
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Personalized Neural."""
        self.sr = sr
        
        # Default profiles
        self.profiles = {
            'default': {
                'brightness_pref': 0.5,
                'bass_pref': 0.5,
                'dynamics_pref': 0.5,
                'warmth_pref': 0.5,
            },
            'bass_lover': {
                'brightness_pref': 0.4,
                'bass_pref': 0.8,
                'dynamics_pref': 0.6,
                'warmth_pref': 0.6,
            },
            'clarity_seeker': {
                'brightness_pref': 0.7,
                'bass_pref': 0.4,
                'dynamics_pref': 0.5,
                'warmth_pref': 0.3,
            },
        }
        
        self.current_profile = 'default'
        
        logger.info("PersonalizedNeural initialized")
    
    def personalize(
        self,
        audio: np.ndarray,
        profile_name: Optional[str] = None,
    ) -> PersonalizedResult:
        """
        Personalize audio.
        
        Args:
            audio: Input audio
            profile_name: Profile to use (default if None)
            
        Returns:
            PersonalizedResult
        """
        if profile_name is None:
            profile_name = self.current_profile
        
        if profile_name not in self.profiles:
            profile_name = 'default'
        
        profile = self.profiles[profile_name]
        
        # Apply personalization
        personalized = self._apply_profile(audio, profile)
        
        # Calculate adaptation score
        score = self._calculate_adaptation(personalized, profile)
        
        return PersonalizedResult(
            audio=personalized.astype(np.float32),
            adaptation_score=score,
            profile_used=profile_name,
        )
    
    def learn_preferences(
        self,
        audio_samples: List[np.ndarray],
        ratings: List[float],
        profile_name: str = 'learned',
    ):
        """Learn preferences from rated samples."""
        if len(audio_samples) != len(ratings) or len(ratings) == 0:
            return
        
        # Analyze features of highly rated samples
        features_list = []
        for audio, rating in zip(audio_samples, ratings):
            if rating > 0.7:
                features = self._analyze_features(audio)
                features_list.append(features)
        
        if not features_list:
            return
        
        # Average preferences
        learned_profile = {}
        for key in features_list[0].keys():
            values = [f[key] for f in features_list]
            learned_profile[key + '_pref'] = np.mean(values)
        
        self.profiles[profile_name] = learned_profile
        self.current_profile = profile_name
    
    def _apply_profile(
        self,
        audio: np.ndarray,
        profile: Dict[str, float],
    ) -> np.ndarray:
        """Apply profile to audio."""
        current = audio.copy()
        
        # Apply brightness preference
        if 'brightness_pref' in profile:
            current = self._apply_brightness(current, profile['brightness_pref'])
        
        # Apply bass preference
        if 'bass_pref' in profile:
            current = self._apply_bass(current, profile['bass_pref'])
        
        # Apply dynamics preference
        if 'dynamics_pref' in profile:
            current = self._apply_dynamics(current, profile['dynamics_pref'])
        
        # Apply warmth preference
        if 'warmth_pref' in profile:
            current = self._apply_warmth(current, profile['warmth_pref'])
        
        return current
    
    def _apply_brightness(self, audio: np.ndarray, pref: float) -> np.ndarray:
        """Apply brightness preference."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        boost = 1 + (pref - 0.5) * 0.3 * np.clip((freqs - 4000) / 4000, 0, 1)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _apply_bass(self, audio: np.ndarray, pref: float) -> np.ndarray:
        """Apply bass preference."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        boost = 1 + (pref - 0.5) * 0.3 * np.clip((200 - freqs) / 200, 0, 1)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _apply_dynamics(self, audio: np.ndarray, pref: float) -> np.ndarray:
        """Apply dynamics preference."""
        if pref > 0.5:
            # More dynamic
            threshold = 0.3
            ratio = 1 + (pref - 0.5) * 0.5
            above = np.abs(audio) > threshold
            result = audio.copy()
            result[above] = np.sign(audio[above]) * (
                threshold + (np.abs(audio[above]) - threshold) * ratio
            )
            return np.clip(result, -1, 1)
        else:
            # Less dynamic
            threshold = 0.3
            ratio = 1 + (0.5 - pref) * 2
            above = np.abs(audio) > threshold
            result = audio.copy()
            result[above] = np.sign(audio[above]) * (
                threshold + (np.abs(audio[above]) - threshold) / ratio
            )
            return result
    
    def _apply_warmth(self, audio: np.ndarray, pref: float) -> np.ndarray:
        """Apply warmth preference."""
        if pref > 0.5:
            drive = 1 + (pref - 0.5) * 0.5
            return np.tanh(audio * drive) / np.tanh(drive)
        return audio
    
    def _analyze_features(self, audio: np.ndarray) -> Dict[str, float]:
        """Analyze audio features."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        high = np.sum(fft[freqs > 4000])
        low = np.sum(fft[freqs < 200])
        total = np.sum(fft) + 1e-10
        
        return {
            'brightness': min(1.0, high / total * 5),
            'bass': min(1.0, low / total * 3),
            'dynamics': min(1.0, np.max(np.abs(audio)) / (np.sqrt(np.mean(audio**2)) + 1e-10) / 10),
            'warmth': 0.5,  # Hard to measure directly
        }
    
    def _calculate_adaptation(
        self,
        audio: np.ndarray,
        profile: Dict[str, float],
    ) -> float:
        """Calculate how well audio matches profile."""
        features = self._analyze_features(audio)
        
        errors = []
        if 'brightness_pref' in profile and 'brightness' in features:
            errors.append(abs(features['brightness'] - profile['brightness_pref']))
        if 'bass_pref' in profile and 'bass' in features:
            errors.append(abs(features['bass'] - profile['bass_pref']))
        
        if errors:
            return 1 - np.mean(errors)
        return 0.5
