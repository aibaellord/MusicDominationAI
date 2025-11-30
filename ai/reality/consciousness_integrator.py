"""
Consciousness Integrator
Integrate audio with listener consciousness.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class ConsciousnessState:
    """State of consciousness."""
    awareness_level: float
    emotional_state: str
    cognitive_load: float
    receptivity: float


@dataclass
class IntegrationResult:
    """Result of consciousness integration."""
    audio: np.ndarray
    integration_score: float
    resonance_achieved: float


class ConsciousnessIntegrator:
    """
    Integrate audio with listener consciousness.
    
    - Awareness synchronization
    - Emotional resonance
    - Cognitive optimization
    - Consciousness expansion
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Consciousness Integrator."""
        self.sr = sr
        
        logger.info("ConsciousnessIntegrator initialized")
    
    def integrate(
        self,
        audio: np.ndarray,
        target_state: Optional[ConsciousnessState] = None,
    ) -> IntegrationResult:
        """
        Integrate audio with consciousness.
        
        Args:
            audio: Input audio
            target_state: Target consciousness state
            
        Returns:
            IntegrationResult
        """
        if target_state is None:
            target_state = ConsciousnessState(
                awareness_level=0.8,
                emotional_state='positive',
                cognitive_load=0.3,
                receptivity=0.9,
            )
        
        current = audio.copy()
        
        # Synchronize with awareness
        current = self._synchronize_awareness(current, target_state.awareness_level)
        
        # Optimize for emotional resonance
        current = self._optimize_emotional_resonance(current, target_state.emotional_state)
        
        # Reduce cognitive load
        current = self._optimize_cognitive_load(current, target_state.cognitive_load)
        
        # Enhance receptivity
        current = self._enhance_receptivity(current, target_state.receptivity)
        
        # Calculate integration score
        integration_score = self._calculate_integration_score(current)
        resonance = self._calculate_resonance(current)
        
        return IntegrationResult(
            audio=current.astype(np.float32),
            integration_score=integration_score,
            resonance_achieved=resonance,
        )
    
    def _synchronize_awareness(
        self,
        audio: np.ndarray,
        awareness_level: float,
    ) -> np.ndarray:
        """Synchronize with awareness level."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # High awareness = more high-frequency detail
        # Low awareness = more focus on fundamentals
        
        if awareness_level > 0.5:
            # Enhance details
            detail_boost = 1 + (awareness_level - 0.5) * np.clip((freqs - 2000) / 2000, 0, 1) * 0.3
            fft = fft * detail_boost
        else:
            # Focus on fundamentals
            fundamental_focus = 1 + (0.5 - awareness_level) * np.exp(-((freqs - 500) / 500) ** 2) * 0.3
            fft = fft * fundamental_focus
        
        return np.fft.irfft(fft, len(audio))
    
    def _optimize_emotional_resonance(
        self,
        audio: np.ndarray,
        emotional_state: str,
    ) -> np.ndarray:
        """Optimize for emotional resonance."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        if emotional_state == 'positive':
            # Brightness and clarity
            boost = 1 + 0.15 * np.exp(-((freqs - 3500) / 1500) ** 2)
            fft = fft * boost
        elif emotional_state == 'calm':
            # Warmth and smoothness
            cut = 1 - 0.1 * np.clip((freqs - 5000) / 3000, 0, 1)
            fft = fft * cut
        elif emotional_state == 'energetic':
            # Punch and dynamics
            result = np.fft.irfft(fft, len(audio))
            diff = np.diff(result, prepend=result[0])
            return (result + 0.1 * diff).astype(np.float32)
        
        return np.fft.irfft(fft, len(audio))
    
    def _optimize_cognitive_load(
        self,
        audio: np.ndarray,
        target_load: float,
    ) -> np.ndarray:
        """Optimize cognitive load."""
        # Lower cognitive load = simpler, cleaner audio
        # Higher cognitive load = more complex, detailed audio
        
        if target_load < 0.5:
            # Simplify by smoothing
            simplify_amount = (0.5 - target_load) * 2
            kernel_size = int(3 + simplify_amount * 8)
            kernel = np.hanning(kernel_size) / np.sum(np.hanning(kernel_size))
            return np.convolve(audio, kernel, mode='same')
        
        return audio
    
    def _enhance_receptivity(
        self,
        audio: np.ndarray,
        receptivity: float,
    ) -> np.ndarray:
        """Enhance for receptivity."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Enhance frequencies that promote receptivity
        # (alpha wave entrainment-related frequencies)
        alpha_hz = 10
        
        boost = 1 + receptivity * 0.1 * np.exp(-((freqs - alpha_hz) / 5) ** 2)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _calculate_integration_score(self, audio: np.ndarray) -> float:
        """Calculate consciousness integration score."""
        if len(audio) == 0:
            return 0.0
        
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
        
        return (coherence + golden_score) / 2
    
    def _calculate_resonance(self, audio: np.ndarray) -> float:
        """Calculate consciousness resonance."""
        if len(audio) == 0:
            return 0.0
        
        # Harmonic richness
        fft = np.abs(np.fft.rfft(audio))
        
        if np.sum(fft) == 0:
            return 0.5
        
        # Spectral centroid
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        centroid = np.sum(freqs * fft) / np.sum(fft)
        
        # Optimal centroid for resonance is around 2000-4000 Hz
        if 2000 <= centroid <= 4000:
            return 1.0
        elif centroid < 2000:
            return 0.5 + 0.5 * centroid / 2000
        else:
            return max(0.5, 1.0 - (centroid - 4000) / 10000)

