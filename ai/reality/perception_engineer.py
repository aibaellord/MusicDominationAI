"""
Perception Engineer
Engineer how audio is perceived.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class PerceptionState:
    """State of perception."""
    loudness: float
    brightness: float
    warmth: float
    width: float
    depth: float
    clarity: float
    presence: float


@dataclass
class PerceptionResult:
    """Result of perception engineering."""
    audio: np.ndarray
    target_perception: PerceptionState
    achieved_perception: PerceptionState
    accuracy: float


class PerceptionEngineer:
    """
    Engineer how audio is perceived.
    
    Control:
    - Perceived loudness
    - Perceived brightness
    - Perceived warmth
    - Perceived width
    - Perceived depth
    - Perceived clarity
    - Perceived presence
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Perception Engineer."""
        self.sr = sr
        
        logger.info("PerceptionEngineer initialized")
    
    def engineer_perception(
        self,
        audio: np.ndarray,
        target: PerceptionState,
    ) -> PerceptionResult:
        """
        Engineer audio for target perception.
        
        Args:
            audio: Input audio
            target: Target perception state
            
        Returns:
            PerceptionResult
        """
        current = audio.copy()
        
        # Apply each perception dimension
        current = self._engineer_loudness(current, target.loudness)
        current = self._engineer_brightness(current, target.brightness)
        current = self._engineer_warmth(current, target.warmth)
        current = self._engineer_width(current, target.width)
        current = self._engineer_depth(current, target.depth)
        current = self._engineer_clarity(current, target.clarity)
        current = self._engineer_presence(current, target.presence)
        
        # Measure achieved perception
        achieved = self._analyze_perception(current)
        
        # Calculate accuracy
        accuracy = self._calculate_accuracy(target, achieved)
        
        return PerceptionResult(
            audio=current.astype(np.float32),
            target_perception=target,
            achieved_perception=achieved,
            accuracy=accuracy,
        )
    
    def analyze_perception(self, audio: np.ndarray) -> PerceptionState:
        """Analyze current perception."""
        return self._analyze_perception(audio)
    
    def _analyze_perception(self, audio: np.ndarray) -> PerceptionState:
        """Analyze perception state of audio."""
        if len(audio) == 0:
            return PerceptionState(0, 0, 0, 0, 0, 0, 0)
        
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Loudness (RMS)
        loudness = min(1.0, np.sqrt(np.mean(audio ** 2)) / 0.2)
        
        # Brightness (high frequency content)
        high_energy = np.sum(fft[freqs > 4000]) if np.any(freqs > 4000) else 0
        total_energy = np.sum(fft) + 1e-10
        brightness = min(1.0, high_energy / total_energy * 5)
        
        # Warmth (low-mid content + saturation)
        low_mid_energy = np.sum(fft[(freqs >= 100) & (freqs < 500)])
        warmth = min(1.0, low_mid_energy / total_energy * 3)
        
        # Width (stereo analysis - simplified for mono)
        width = 0.5  # Mono default
        
        # Depth (decay analysis)
        envelope = np.abs(audio)
        decay_rate = np.mean(np.diff(envelope[envelope > 0.1])) if np.any(envelope > 0.1) else 0
        depth = min(1.0, abs(decay_rate) * 10 + 0.5)
        
        # Clarity (phase coherence)
        phase = np.angle(np.fft.rfft(audio))
        phase_diff = np.diff(phase)
        clarity = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        # Presence (mid-high energy)
        presence_energy = np.sum(fft[(freqs >= 2000) & (freqs < 6000)])
        presence = min(1.0, presence_energy / total_energy * 4)
        
        return PerceptionState(
            loudness=loudness,
            brightness=brightness,
            warmth=warmth,
            width=width,
            depth=depth,
            clarity=clarity,
            presence=presence,
        )
    
    def _engineer_loudness(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived loudness."""
        current = np.sqrt(np.mean(audio ** 2)) / 0.2
        if current < 0.01:
            return audio
        
        ratio = (target / current) ** 0.5  # Square root for perceived loudness
        return audio * np.clip(ratio, 0.5, 2.0)
    
    def _engineer_brightness(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived brightness."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Boost/cut high frequencies
        boost = 1 + (target - 0.5) * np.clip((freqs - 4000) / 4000, 0, 1) * 0.5
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _engineer_warmth(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived warmth."""
        if target > 0.5:
            drive = 1 + (target - 0.5) * 0.5
            return np.tanh(audio * drive) / np.tanh(drive)
        else:
            # Reduce warmth
            fft = np.fft.rfft(audio)
            freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
            cut = 1 - (0.5 - target) * np.clip((200 - freqs) / 200, 0, 1) * 0.5
            fft = fft * cut
            return np.fft.irfft(fft, len(audio))
    
    def _engineer_width(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived width (simplified for mono)."""
        # For mono, add subtle decorrelation
        if target > 0.5:
            delay = int(self.sr * 0.01 * (target - 0.5))
            if delay > 0 and delay < len(audio):
                delayed = np.zeros_like(audio)
                delayed[delay:] = audio[:-delay] * 0.2 * (target - 0.5)
                return audio + delayed
        return audio
    
    def _engineer_depth(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived depth."""
        # Add reverb-like effect for depth
        if target > 0.5:
            delays = [int(self.sr * 0.03), int(self.sr * 0.05), int(self.sr * 0.08)]
            result = audio.copy()
            
            for delay in delays:
                if delay < len(audio):
                    delayed = np.zeros_like(audio)
                    delayed[delay:] = audio[:-delay]
                    result += delayed * 0.1 * (target - 0.5)
            
            return result
        return audio
    
    def _engineer_clarity(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived clarity."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Align phases for clarity
        if target > 0.5:
            golden_interval = np.pi / PHI
            aligned = np.round(phase / golden_interval) * golden_interval
            blend = (target - 0.5) * 0.5
            new_phase = (1 - blend) * phase + blend * aligned
            return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(audio))
        
        return audio
    
    def _engineer_presence(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Engineer perceived presence."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Boost presence region
        boost = 1 + (target - 0.5) * np.exp(-((freqs - 3500) / 1500) ** 2) * 0.5
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _calculate_accuracy(
        self,
        target: PerceptionState,
        achieved: PerceptionState,
    ) -> float:
        """Calculate how close achieved is to target."""
        errors = [
            abs(target.loudness - achieved.loudness),
            abs(target.brightness - achieved.brightness),
            abs(target.warmth - achieved.warmth),
            abs(target.width - achieved.width),
            abs(target.depth - achieved.depth),
            abs(target.clarity - achieved.clarity),
            abs(target.presence - achieved.presence),
        ]
        
        avg_error = np.mean(errors)
        return 1 - avg_error

