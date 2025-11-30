"""
Brain Response Analyzer
Analyze brain responses to audio.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class BrainResponse:
    """Brain response analysis result."""
    quality: float
    valence: float  # Positive/negative emotion (-1 to 1)
    arousal: float  # Calm/excited (0 to 1)
    engagement: float  # Attention level (0 to 1)
    memory_encoding: float  # Memorability (0 to 1)


class BrainResponseAnalyzer:
    """
    Analyze brain responses to audio.
    
    Based on:
    - Spectral features -> emotional valence
    - Temporal dynamics -> arousal
    - Harmonic content -> engagement
    - Novelty/familiarity -> memory encoding
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Brain Response Analyzer."""
        self.sr = sr
        
        logger.info("BrainResponseAnalyzer initialized")
    
    def analyze(self, audio: np.ndarray) -> BrainResponse:
        """
        Analyze brain response to audio.
        
        Args:
            audio: Input audio
            
        Returns:
            BrainResponse with analysis results
        """
        if len(audio) == 0:
            return BrainResponse(0.5, 0, 0.5, 0.5, 0.5)
        
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Quality: Phase coherence + spectral balance
        quality = self._analyze_quality(audio, fft, freqs)
        
        # Valence: Spectral features (major/minor mode indicators)
        valence = self._analyze_valence(fft, freqs)
        
        # Arousal: Energy and dynamics
        arousal = self._analyze_arousal(audio, fft)
        
        # Engagement: Harmonic richness and complexity
        engagement = self._analyze_engagement(fft, freqs)
        
        # Memory encoding: Novelty and distinctiveness
        memory_encoding = self._analyze_memory(audio, fft, freqs)
        
        return BrainResponse(
            quality=quality,
            valence=valence,
            arousal=arousal,
            engagement=engagement,
            memory_encoding=memory_encoding,
        )
    
    def _analyze_quality(
        self,
        audio: np.ndarray,
        fft: np.ndarray,
        freqs: np.ndarray,
    ) -> float:
        """Analyze perceived quality."""
        # Phase coherence
        phase = np.angle(np.fft.rfft(audio))
        phase_diff = np.diff(phase)
        coherence = 1.0 - min(1.0, np.std(phase_diff) / np.pi)
        
        # Spectral balance
        if len(fft) >= 4:
            low = np.mean(fft[freqs < 200])
            mid = np.mean(fft[(freqs >= 200) & (freqs < 4000)])
            high = np.mean(fft[freqs >= 4000])
            
            total = low + mid + high
            if total > 0:
                balance = 1.0 - np.std([low, mid, high]) / (np.mean([low, mid, high]) + 1e-10)
            else:
                balance = 0.5
        else:
            balance = 0.5
        
        return (coherence + balance) / 2
    
    def _analyze_valence(
        self,
        fft: np.ndarray,
        freqs: np.ndarray,
    ) -> float:
        """Analyze emotional valence."""
        # Major mode = positive (more high frequencies, bright)
        # Minor mode = negative (more low frequencies, dark)
        
        if len(fft) < 4:
            return 0.0
        
        low_energy = np.sum(fft[freqs < 300])
        high_energy = np.sum(fft[freqs > 3000])
        total_energy = np.sum(fft) + 1e-10
        
        # High frequency ratio -> positive valence
        high_ratio = high_energy / total_energy
        low_ratio = low_energy / total_energy
        
        # Map to -1 to 1
        valence = (high_ratio - low_ratio) * 2
        
        return np.clip(valence, -1, 1)
    
    def _analyze_arousal(
        self,
        audio: np.ndarray,
        fft: np.ndarray,
    ) -> float:
        """Analyze arousal level."""
        # High energy and dynamics = high arousal
        
        rms = np.sqrt(np.mean(audio ** 2))
        
        # Dynamic range
        peak = np.max(np.abs(audio))
        dynamic_range = peak / (rms + 1e-10)
        
        # Transient energy
        diff = np.abs(np.diff(audio))
        transient_energy = np.mean(diff) / (rms + 1e-10)
        
        # Combine
        arousal = (
            min(1.0, rms / 0.2) * 0.4 +
            min(1.0, dynamic_range / 10) * 0.3 +
            min(1.0, transient_energy * 5) * 0.3
        )
        
        return np.clip(arousal, 0, 1)
    
    def _analyze_engagement(
        self,
        fft: np.ndarray,
        freqs: np.ndarray,
    ) -> float:
        """Analyze engagement level."""
        # Harmonic richness = high engagement
        
        # Find peaks
        peaks = 0
        for i in range(1, len(fft) - 1):
            if fft[i] > fft[i-1] and fft[i] > fft[i+1]:
                if fft[i] > np.mean(fft):
                    peaks += 1
        
        # Spectral complexity
        spectral_std = np.std(fft) / (np.mean(fft) + 1e-10)
        
        # Combine
        engagement = (
            min(1.0, peaks / 20) * 0.5 +
            min(1.0, spectral_std) * 0.5
        )
        
        return np.clip(engagement, 0, 1)
    
    def _analyze_memory(
        self,
        audio: np.ndarray,
        fft: np.ndarray,
        freqs: np.ndarray,
    ) -> float:
        """Analyze memory encoding potential."""
        # Distinctive features = memorable
        
        # Presence of golden ratio harmonics
        golden_score = 0
        peaks = []
        for i in range(1, len(fft) - 1):
            if fft[i] > fft[i-1] and fft[i] > fft[i+1]:
                if freqs[i] > 50:
                    peaks.append(freqs[i])
        
        if len(peaks) >= 2:
            for i in range(len(peaks) - 1):
                ratio = peaks[i+1] / (peaks[i] + 1e-10)
                if abs(ratio - PHI) < 0.1 or abs(ratio - 1/PHI) < 0.1:
                    golden_score += 1
            golden_score = min(1.0, golden_score / (len(peaks) - 1))
        
        # Novelty (spectral flatness)
        spectral_flatness = np.exp(np.mean(np.log(fft + 1e-10))) / (np.mean(fft) + 1e-10)
        
        memory = (golden_score * 0.6 + (1 - spectral_flatness) * 0.4)
        
        return np.clip(memory, 0, 1)
