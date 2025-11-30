"""
Valence-Arousal Neural
Neural mapping of valence and arousal dimensions.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class ValenceArousalResult:
    """Result of valence-arousal optimization."""
    audio: np.ndarray
    valence: float  # -1 (negative) to 1 (positive)
    arousal: float  # 0 (calm) to 1 (excited)
    accuracy: float


class ValenceArousalNeural:
    """
    Neural valence-arousal mapping.
    
    Valence-Arousal Model:
    - Valence: Positive vs negative emotion
    - Arousal: Calm vs excited state
    
    Quadrants:
    - High valence, high arousal: Excited, happy
    - High valence, low arousal: Relaxed, content
    - Low valence, high arousal: Angry, anxious
    - Low valence, low arousal: Sad, depressed
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Valence-Arousal Neural."""
        self.sr = sr
        
        # Audio features that influence V-A
        self.valence_features = {
            'brightness': 0.3,      # High frequencies = positive
            'harmonic_ratio': 0.3,  # Harmonicity = positive
            'major_mode': 0.4,      # Major key = positive
        }
        
        self.arousal_features = {
            'energy': 0.4,         # RMS energy
            'tempo': 0.3,          # Tempo/rhythm energy
            'spectral_flux': 0.3,  # Spectral change rate
        }
        
        logger.info("ValenceArousalNeural initialized")
    
    def analyze(self, audio: np.ndarray) -> tuple:
        """
        Analyze valence and arousal.
        
        Args:
            audio: Input audio
            
        Returns:
            Tuple of (valence, arousal)
        """
        if len(audio) == 0:
            return 0.0, 0.5
        
        valence = self._analyze_valence(audio)
        arousal = self._analyze_arousal(audio)
        
        return valence, arousal
    
    def optimize(
        self,
        audio: np.ndarray,
        target_valence: float = 0.5,
        target_arousal: float = 0.5,
    ) -> ValenceArousalResult:
        """
        Optimize for target valence and arousal.
        
        Args:
            audio: Input audio
            target_valence: Target valence (-1 to 1)
            target_arousal: Target arousal (0 to 1)
            
        Returns:
            ValenceArousalResult
        """
        current_v, current_a = self.analyze(audio)
        
        # Optimize valence
        optimized = self._optimize_valence(audio, current_v, target_valence)
        
        # Optimize arousal
        optimized = self._optimize_arousal(optimized, current_a, target_arousal)
        
        # Measure final state
        final_v, final_a = self.analyze(optimized)
        
        # Calculate accuracy
        v_accuracy = 1 - abs(final_v - target_valence) / 2
        a_accuracy = 1 - abs(final_a - target_arousal)
        accuracy = (v_accuracy + a_accuracy) / 2
        
        return ValenceArousalResult(
            audio=optimized.astype(np.float32),
            valence=final_v,
            arousal=final_a,
            accuracy=accuracy,
        )
    
    def _analyze_valence(self, audio: np.ndarray) -> float:
        """Analyze emotional valence."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        valence = 0.0
        
        # Brightness (high frequency content)
        if len(fft) > 0:
            high_energy = np.sum(fft[freqs > 4000])
            total_energy = np.sum(fft) + 1e-10
            brightness = high_energy / total_energy
            valence += (brightness * 2 - 0.3) * self.valence_features['brightness']
        
        # Harmonic ratio
        phase = np.angle(np.fft.rfft(audio))
        phase_diff = np.diff(phase)
        harmonicity = 1 - min(1, np.std(phase_diff) / np.pi)
        valence += (harmonicity - 0.5) * 2 * self.valence_features['harmonic_ratio']
        
        # Mode (simplified)
        # Major mode indicators: strong presence at 4th and 5th intervals
        valence += 0.1 * self.valence_features['major_mode']  # Default slight positive
        
        return np.clip(valence, -1, 1)
    
    def _analyze_arousal(self, audio: np.ndarray) -> float:
        """Analyze arousal level."""
        arousal = 0.0
        
        # Energy
        rms = np.sqrt(np.mean(audio ** 2))
        arousal += min(1, rms / 0.2) * self.arousal_features['energy']
        
        # Tempo indicator (transient rate)
        diff = np.abs(np.diff(audio))
        threshold = np.mean(diff) + np.std(diff)
        transient_rate = np.sum(diff > threshold) / len(audio) * self.sr
        arousal += min(1, transient_rate / 10) * self.arousal_features['tempo']
        
        # Spectral flux
        window_size = min(1024, len(audio) // 4)
        if window_size > 64:
            flux = 0
            prev_fft = None
            for i in range(0, len(audio) - window_size, window_size):
                current_fft = np.abs(np.fft.rfft(audio[i:i+window_size]))
                if prev_fft is not None:
                    flux += np.sum(np.abs(current_fft - prev_fft))
                prev_fft = current_fft
            flux /= (len(audio) // window_size)
            arousal += min(1, flux / 10) * self.arousal_features['spectral_flux']
        
        return np.clip(arousal, 0, 1)
    
    def _optimize_valence(
        self,
        audio: np.ndarray,
        current: float,
        target: float,
    ) -> np.ndarray:
        """Optimize valence."""
        if abs(target - current) < 0.1:
            return audio
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Adjust brightness
        direction = 1 if target > current else -1
        boost = 1 + direction * 0.1 * np.clip((freqs - 4000) / 4000, 0, 1)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _optimize_arousal(
        self,
        audio: np.ndarray,
        current: float,
        target: float,
    ) -> np.ndarray:
        """Optimize arousal."""
        if abs(target - current) < 0.1:
            return audio
        
        # Adjust energy level
        direction = target - current
        
        if direction > 0:
            # Increase arousal: enhance transients, boost energy
            diff = np.diff(audio, prepend=audio[0])
            return (audio + 0.1 * direction * diff).astype(np.float32)
        else:
            # Decrease arousal: smooth
            kernel = np.hanning(5) / np.sum(np.hanning(5))
            return np.convolve(audio, kernel, mode='same').astype(np.float32)
