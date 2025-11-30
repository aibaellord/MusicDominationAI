"""
Spectral Intelligence Engine
AI-powered spectral processing.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class SpectralResult:
    """Result of spectral processing."""
    audio: np.ndarray
    spectral_balance: float
    spectral_clarity: float
    spectral_richness: float
    processing_stages: List[str]


class SpectralIntelligenceEngine:
    """
    Spectral Intelligence Engine.
    
    AI-powered spectral processing:
    - Balance: Perfect frequency distribution
    - Clarity: Clean spectral image
    - Enhancement: Intelligent EQ
    - Restoration: Fix spectral issues
    
    COMPETITIVE ADVANTAGES:
    1. AI Analysis - Understand spectral content
    2. Auto Balance - Perfect spectrum automatically
    3. Clarity - Remove muddiness/harshness
    4. Enhancement - Context-aware EQ
    5. Golden Ratio - Optimal frequency relationships
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Spectral Intelligence Engine."""
        self.sr = sr
        
        # Frequency bands for analysis
        self.bands = {
            'sub': (20, 60),
            'bass': (60, 200),
            'low_mid': (200, 500),
            'mid': (500, 2000),
            'high_mid': (2000, 6000),
            'high': (6000, 12000),
            'air': (12000, 20000),
        }
        
        # Golden ratio target for band relationships
        self.golden_targets = {
            'sub': 1.0 / (PHI ** 4),
            'bass': 1.0 / (PHI ** 2),
            'low_mid': 1.0 / PHI,
            'mid': 1.0,
            'high_mid': 1.0 / PHI,
            'high': 1.0 / (PHI ** 2),
            'air': 1.0 / (PHI ** 3),
        }
        
        logger.info("SpectralIntelligenceEngine initialized")
    
    def process(
        self,
        audio: np.ndarray,
        mode: str = 'full',
        target_balance: str = 'golden',
    ) -> SpectralResult:
        """
        Process spectral content.
        
        Args:
            audio: Input audio
            mode: 'light', 'standard', 'full', 'maximum'
            target_balance: 'golden', 'flat', 'warm', 'bright'
            
        Returns:
            SpectralResult
        """
        logger.info(f"Processing spectral: mode={mode}, balance={target_balance}")
        
        stages = []
        current = audio.copy()
        
        # Stage 1: Analyze spectrum
        analysis = self._analyze_spectrum(current)
        stages.append('analysis')
        
        # Stage 2: Remove problems
        current = self._remove_problems(current, analysis)
        stages.append('problem_removal')
        
        # Stage 3: Balance spectrum
        current = self._balance_spectrum(current, target_balance)
        stages.append('balance')
        
        # Stage 4: Enhance clarity
        if mode != 'light':
            current = self._enhance_clarity(current)
            stages.append('clarity')
        
        # Stage 5: Add richness
        if mode in ['full', 'maximum']:
            current = self._add_richness(current)
            stages.append('richness')
        
        # Stage 6: Final polish
        if mode == 'maximum':
            current = self._final_polish(current)
            stages.append('polish')
        
        # Calculate metrics
        balance = self._calculate_balance(current)
        clarity = self._calculate_clarity(current)
        richness = self._calculate_richness(current)
        
        logger.info(f"Spectral processing complete: balance={balance:.3f}")
        
        return SpectralResult(
            audio=current.astype(np.float32),
            spectral_balance=balance,
            spectral_clarity=clarity,
            spectral_richness=richness,
            processing_stages=stages,
        )
    
    def _analyze_spectrum(self, audio: np.ndarray) -> Dict[str, float]:
        """Analyze spectral content."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        analysis = {}
        
        for band_name, (low, high) in self.bands.items():
            mask = (freqs >= low) & (freqs < high)
            if np.any(mask):
                analysis[band_name] = np.mean(fft[mask])
            else:
                analysis[band_name] = 0.0
        
        # Normalize
        total = sum(analysis.values()) + 1e-10
        for key in analysis:
            analysis[key] /= total
        
        return analysis
    
    def _remove_problems(
        self,
        audio: np.ndarray,
        analysis: Dict[str, float],
    ) -> np.ndarray:
        """Remove spectral problems."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Remove muddiness (250-400Hz buildup)
        mud_mask = (freqs >= 250) & (freqs < 400)
        if np.any(mud_mask):
            fft[mud_mask] *= 0.85
        
        # Remove harshness (2-4kHz peaks)
        harsh_mask = (freqs >= 2500) & (freqs < 4000)
        if np.any(harsh_mask):
            fft[harsh_mask] *= 0.9
        
        # Remove boxiness (400-600Hz)
        box_mask = (freqs >= 400) & (freqs < 600)
        if np.any(box_mask):
            fft[box_mask] *= 0.92
        
        return np.fft.irfft(fft, len(audio))
    
    def _balance_spectrum(
        self,
        audio: np.ndarray,
        target: str,
    ) -> np.ndarray:
        """Balance spectrum to target."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Get target profile
        if target == 'golden':
            targets = self.golden_targets
        elif target == 'warm':
            targets = {k: v * (1.2 if k in ['bass', 'low_mid'] else 0.9) 
                      for k, v in self.golden_targets.items()}
        elif target == 'bright':
            targets = {k: v * (1.2 if k in ['high_mid', 'high', 'air'] else 0.9) 
                      for k, v in self.golden_targets.items()}
        else:  # flat
            targets = {k: 1.0 for k in self.bands}
        
        # Apply balance
        for band_name, (low, high) in self.bands.items():
            mask = (freqs >= low) & (freqs < high)
            if not np.any(mask):
                continue
            
            current_level = np.mean(magnitude[mask])
            target_level = targets.get(band_name, 1.0) * np.mean(magnitude)
            
            if current_level > 0:
                gain = (target_level / current_level) ** 0.5  # Gentle adjustment
                gain = np.clip(gain, 0.7, 1.4)
                magnitude[mask] *= gain
        
        return np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
    
    def _enhance_clarity(self, audio: np.ndarray) -> np.ndarray:
        """Enhance spectral clarity."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Presence boost (2-5kHz)
        presence = 1 + 0.1 * np.exp(-((freqs - 3500) / 1500) ** 2)
        
        # Air boost (10kHz+)
        air = 1 + 0.08 * np.clip((freqs - 10000) / 5000, 0, 1)
        
        fft = fft * presence * air
        
        return np.fft.irfft(fft, len(audio))
    
    def _add_richness(self, audio: np.ndarray) -> np.ndarray:
        """Add spectral richness."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Add subtle harmonic enhancement
        enhanced = magnitude.copy()
        
        for i in range(1, len(magnitude)):
            harmonic_idx = int(i * PHI)
            if harmonic_idx < len(enhanced):
                enhanced[harmonic_idx] += magnitude[i] * 0.02
        
        return np.fft.irfft(enhanced * np.exp(1j * phase), len(audio))
    
    def _final_polish(self, audio: np.ndarray) -> np.ndarray:
        """Final spectral polish."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Smooth magnitude
        kernel = np.hanning(5) / np.sum(np.hanning(5))
        smoothed = np.convolve(magnitude, kernel, mode='same')
        
        # Gentle blend
        polished = 0.9 * magnitude + 0.1 * smoothed
        
        return np.fft.irfft(polished * np.exp(1j * phase), len(audio))
    
    def _calculate_balance(self, audio: np.ndarray) -> float:
        """Calculate spectral balance."""
        analysis = self._analyze_spectrum(audio)
        
        # Compare to golden ratio target
        errors = []
        for band_name, value in analysis.items():
            target = self.golden_targets.get(band_name, 1.0)
            # Normalize target
            target_sum = sum(self.golden_targets.values())
            target /= target_sum
            errors.append(abs(value - target))
        
        return 1 - np.mean(errors) * 5  # Scale error to 0-1
    
    def _calculate_clarity(self, audio: np.ndarray) -> float:
        """Calculate spectral clarity."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Clarity = presence to mud ratio
        presence = np.mean(fft[(freqs >= 2000) & (freqs < 5000)])
        mud = np.mean(fft[(freqs >= 200) & (freqs < 400)])
        
        if mud > 0:
            ratio = presence / mud
            return min(1.0, ratio / 2)
        return 0.5
    
    def _calculate_richness(self, audio: np.ndarray) -> float:
        """Calculate spectral richness."""
        fft = np.abs(np.fft.rfft(audio))
        
        # Count significant peaks
        threshold = np.mean(fft) * 2
        peaks = 0
        for i in range(1, len(fft) - 1):
            if fft[i] > fft[i-1] and fft[i] > fft[i+1] and fft[i] > threshold:
                peaks += 1
        
        return min(1.0, peaks / 30)

