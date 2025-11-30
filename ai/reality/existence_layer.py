"""
Existence Layer
Operate at the existence level of audio.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class ExistenceState:
    """State of audio existence."""
    being: float  # 0-1 how strongly the audio "exists"
    coherence: float  # 0-1 internal coherence
    harmony: float  # 0-1 harmonic alignment
    presence: float  # 0-1 consciousness presence
    transcendence: float  # 0-1 transcendence level


@dataclass
class ExistenceResult:
    """Result of existence layer processing."""
    audio: np.ndarray
    state: ExistenceState
    elevation: float  # How much existence was elevated


class ExistenceLayer:
    """
    Operate at the existence level.
    
    Beyond physical processing - at the level where
    audio comes into being.
    
    - Strengthen existence
    - Enhance coherence
    - Optimize harmony
    - Elevate presence
    - Achieve transcendence
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Existence Layer."""
        self.sr = sr
        
        logger.info("ExistenceLayer initialized")
    
    def process(
        self,
        audio: np.ndarray,
        target_state: Optional[ExistenceState] = None,
    ) -> ExistenceResult:
        """
        Process at existence level.
        
        Args:
            audio: Input audio
            target_state: Target existence state
            
        Returns:
            ExistenceResult
        """
        if target_state is None:
            target_state = ExistenceState(
                being=0.95,
                coherence=0.95,
                harmony=0.95,
                presence=0.95,
                transcendence=0.95,
            )
        
        # Analyze current state
        current_state = self._analyze_existence(audio)
        
        # Elevate each dimension
        current = audio.copy()
        
        current = self._elevate_being(current, target_state.being)
        current = self._elevate_coherence(current, target_state.coherence)
        current = self._elevate_harmony(current, target_state.harmony)
        current = self._elevate_presence(current, target_state.presence)
        current = self._elevate_transcendence(current, target_state.transcendence)
        
        # Analyze final state
        final_state = self._analyze_existence(current)
        
        # Calculate elevation
        initial_avg = np.mean([
            current_state.being, current_state.coherence, current_state.harmony,
            current_state.presence, current_state.transcendence
        ])
        final_avg = np.mean([
            final_state.being, final_state.coherence, final_state.harmony,
            final_state.presence, final_state.transcendence
        ])
        elevation = final_avg - initial_avg
        
        return ExistenceResult(
            audio=current.astype(np.float32),
            state=final_state,
            elevation=elevation,
        )
    
    def _analyze_existence(self, audio: np.ndarray) -> ExistenceState:
        """Analyze existence state of audio."""
        if len(audio) == 0:
            return ExistenceState(0, 0, 0, 0, 0)
        
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Being: Overall energy/presence
        rms = np.sqrt(np.mean(audio ** 2))
        being = min(1.0, rms / 0.15)
        
        # Coherence: Phase coherence
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        # Harmony: Harmonic alignment
        peaks = []
        for i in range(1, len(magnitude) - 1):
            if magnitude[i] > magnitude[i-1] and magnitude[i] > magnitude[i+1]:
                if freqs[i] > 50 and magnitude[i] > np.mean(magnitude):
                    peaks.append(freqs[i])
        
        harmony = 0.5
        if len(peaks) >= 2:
            # Check for harmonic relationships
            harmonic_count = 0
            for i in range(len(peaks)):
                for j in range(i + 1, len(peaks)):
                    ratio = peaks[j] / (peaks[i] + 1e-10)
                    if abs(ratio - round(ratio)) < 0.1 and round(ratio) <= 8:
                        harmonic_count += 1
            harmony = min(1.0, harmonic_count / (len(peaks) * (len(peaks) - 1) / 2 + 1) + 0.5)
        
        # Presence: Mid-high energy
        presence_energy = np.sum(magnitude[(freqs >= 2000) & (freqs < 6000)])
        total_energy = np.sum(magnitude) + 1e-10
        presence = min(1.0, presence_energy / total_energy * 4)
        
        # Transcendence: Golden ratio presence
        transcendence = 0.5
        if len(peaks) >= 2:
            golden_count = 0
            for i in range(len(peaks) - 1):
                ratio = peaks[i+1] / (peaks[i] + 1e-10)
                if abs(ratio - PHI) < 0.1 or abs(ratio - 1/PHI) < 0.1:
                    golden_count += 1
            transcendence = min(1.0, golden_count / (len(peaks) - 1) + 0.5)
        
        return ExistenceState(
            being=being,
            coherence=coherence,
            harmony=harmony,
            presence=presence,
            transcendence=transcendence,
        )
    
    def _elevate_being(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Elevate being (strengthen existence)."""
        current = np.sqrt(np.mean(audio ** 2)) / 0.15
        if current < 0.01:
            return audio
        
        ratio = (target / current) ** 0.5
        return audio * np.clip(ratio, 0.8, 1.2)
    
    def _elevate_coherence(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Elevate phase coherence."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Smooth phase transitions
        kernel_size = 5
        smoothed = np.convolve(phase, np.ones(kernel_size)/kernel_size, mode='same')
        
        blend = target * 0.3
        new_phase = (1 - blend) * phase + blend * smoothed
        
        return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(audio))
    
    def _elevate_harmony(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Elevate harmonic alignment."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Find fundamental
        fund_mask = (freqs > 50) & (freqs < 500)
        if np.any(fund_mask):
            fund_idx = np.argmax(magnitude[fund_mask])
            fundamental = freqs[fund_mask][fund_idx]
        else:
            return audio
        
        # Enhance harmonics
        enhanced = magnitude.copy()
        for h in range(2, 16):
            harmonic_freq = fundamental * h
            if harmonic_freq > self.sr / 2:
                break
            
            idx = np.argmin(np.abs(freqs - harmonic_freq))
            enhanced[idx] *= (1 + (target - 0.5) * 0.1)
        
        return np.fft.irfft(enhanced * np.exp(1j * phase), len(audio))
    
    def _elevate_presence(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Elevate presence."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        boost = 1 + (target - 0.5) * 0.3 * np.exp(-((freqs - 3500) / 1500) ** 2)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _elevate_transcendence(self, audio: np.ndarray, target: float) -> np.ndarray:
        """Elevate transcendence."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Align phases to golden ratio intervals
        golden_interval = np.pi / PHI
        aligned = np.round(phase / golden_interval) * golden_interval
        
        blend = (target - 0.5) * 0.5
        new_phase = (1 - blend) * phase + blend * aligned
        
        # Enhance golden ratio frequency relationships
        for base_freq in [100, 200, 440]:
            for mult in [PHI, PHI**2]:
                target_freq = base_freq * mult
                idx = np.argmin(np.abs(freqs - target_freq))
                if idx < len(magnitude):
                    magnitude[idx] *= (1 + (target - 0.5) * 0.05)
        
        return np.fft.irfft(magnitude * np.exp(1j * new_phase), len(audio))

