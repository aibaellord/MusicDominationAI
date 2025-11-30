"""
Harmonic Intelligence Engine
Golden ratio harmonics and intelligent harmonic processing.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2
FIBONACCI = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]


@dataclass
class HarmonicResult:
    """Result of harmonic processing."""
    audio: np.ndarray
    harmonics_enhanced: int
    golden_alignment: float
    harmonic_richness: float
    processing_stages: List[str]
    metadata: Dict[str, Any] = field(default_factory=dict)


class HarmonicIntelligenceEngine:
    """
    Harmonic Intelligence Engine.
    
    Golden ratio harmonics:
    - Harmonics at φ × fundamental
    - Fibonacci-based harmonic series
    - Perfect harmonic balance
    - Natural resonance emulation
    
    COMPETITIVE ADVANTAGES:
    1. Golden Ratio - Harmonics at φ relationships
    2. Fibonacci - Natural harmonic progression
    3. Phase Locking - Perfect harmonic coherence
    4. Natural Resonance - Emulate acoustic spaces
    5. Intelligent Enhancement - Context-aware harmonics
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Harmonic Intelligence Engine."""
        self.sr = sr
        
        logger.info("HarmonicIntelligenceEngine initialized")
    
    def process(
        self,
        audio: np.ndarray,
        mode: str = 'full',
        harmonic_type: str = 'golden',
    ) -> HarmonicResult:
        """
        Process audio with harmonic intelligence.
        
        Args:
            audio: Input audio
            mode: 'light', 'standard', 'full', 'maximum'
            harmonic_type: 'golden', 'fibonacci', 'natural', 'all'
            
        Returns:
            HarmonicResult
        """
        logger.info(f"Starting harmonic processing: mode={mode}, type={harmonic_type}")
        
        stages = []
        current = audio.copy()
        harmonics_enhanced = 0
        
        # Stage 1: Detect fundamental
        fundamental = self._detect_fundamental(current)
        if fundamental > 0:
            stages.append('fundamental_detection')
        
        # Stage 2: Golden ratio harmonics
        if harmonic_type in ['golden', 'all']:
            current, added = self._add_golden_harmonics(current, fundamental)
            harmonics_enhanced += added
            stages.append('golden_harmonics')
        
        # Stage 3: Fibonacci harmonics
        if harmonic_type in ['fibonacci', 'all'] and mode != 'light':
            current, added = self._add_fibonacci_harmonics(current, fundamental)
            harmonics_enhanced += added
            stages.append('fibonacci_harmonics')
        
        # Stage 4: Natural harmonics
        if harmonic_type in ['natural', 'all'] and mode in ['full', 'maximum']:
            current, added = self._add_natural_harmonics(current, fundamental)
            harmonics_enhanced += added
            stages.append('natural_harmonics')
        
        # Stage 5: Harmonic phase coherence
        if mode in ['full', 'maximum']:
            current = self._apply_phase_coherence(current, fundamental)
            stages.append('phase_coherence')
        
        # Stage 6: Harmonic balance
        current = self._balance_harmonics(current)
        stages.append('balance')
        
        # Calculate metrics
        golden_alignment = self._calculate_golden_alignment(current, fundamental)
        harmonic_richness = self._calculate_richness(current)
        
        logger.info(f"Harmonic processing complete: enhanced={harmonics_enhanced}")
        
        return HarmonicResult(
            audio=current.astype(np.float32),
            harmonics_enhanced=harmonics_enhanced,
            golden_alignment=golden_alignment,
            harmonic_richness=harmonic_richness,
            processing_stages=stages,
            metadata={'fundamental': fundamental, 'type': harmonic_type},
        )
    
    def _detect_fundamental(self, audio: np.ndarray) -> float:
        """Detect fundamental frequency."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Look in typical fundamental range
        mask = (freqs > 50) & (freqs < 500)
        if not np.any(mask):
            return 0.0
        
        fund_idx = np.argmax(fft[mask])
        return freqs[mask][fund_idx]
    
    def _add_golden_harmonics(
        self,
        audio: np.ndarray,
        fundamental: float,
    ) -> tuple:
        """Add golden ratio harmonics."""
        if fundamental <= 0:
            return audio, 0
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        fund_idx = np.argmin(np.abs(freqs - fundamental))
        fund_mag = magnitude[fund_idx]
        fund_phase = phase[fund_idx]
        
        added = 0
        
        # Add harmonics at golden ratio multiples
        for power in range(1, 8):
            golden_freq = fundamental * (PHI ** power)
            if golden_freq > self.sr / 2:
                break
            
            idx = np.argmin(np.abs(freqs - golden_freq))
            
            # Golden ratio amplitude decay
            new_mag = fund_mag / (PHI ** power)
            new_phase = fund_phase * power / PHI
            
            # Blend with existing
            current_mag = magnitude[idx]
            magnitude[idx] = np.sqrt((current_mag ** 2 + new_mag ** 2 * 0.3) / 1.3)
            phase[idx] = (phase[idx] + new_phase * 0.3) / 1.3
            
            added += 1
        
        result = np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
        return result, added
    
    def _add_fibonacci_harmonics(
        self,
        audio: np.ndarray,
        fundamental: float,
    ) -> tuple:
        """Add Fibonacci-based harmonics."""
        if fundamental <= 0:
            return audio, 0
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        fund_idx = np.argmin(np.abs(freqs - fundamental))
        fund_mag = magnitude[fund_idx]
        fund_phase = phase[fund_idx]
        
        added = 0
        
        # Add harmonics at Fibonacci ratios
        for i, fib in enumerate(FIBONACCI[2:10]):  # Skip first two 1s
            fib_freq = fundamental * fib / FIBONACCI[i + 1] if FIBONACCI[i + 1] > 0 else fundamental
            if fib_freq > self.sr / 2 or fib_freq < 20:
                continue
            
            idx = np.argmin(np.abs(freqs - fib_freq))
            
            # Fibonacci amplitude
            new_mag = fund_mag / fib
            new_phase = fund_phase * fib / PHI
            
            current_mag = magnitude[idx]
            magnitude[idx] = np.sqrt((current_mag ** 2 + new_mag ** 2 * 0.2) / 1.2)
            
            added += 1
        
        result = np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
        return result, added
    
    def _add_natural_harmonics(
        self,
        audio: np.ndarray,
        fundamental: float,
    ) -> tuple:
        """Add natural harmonic series."""
        if fundamental <= 0:
            return audio, 0
        
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        fund_idx = np.argmin(np.abs(freqs - fundamental))
        fund_mag = magnitude[fund_idx]
        fund_phase = phase[fund_idx]
        
        added = 0
        
        # Natural harmonic series (integer multiples)
        for h in range(2, 16):
            harmonic_freq = fundamental * h
            if harmonic_freq > self.sr / 2:
                break
            
            idx = np.argmin(np.abs(freqs - harmonic_freq))
            
            # Natural decay (1/h)
            new_mag = fund_mag / h
            new_phase = fund_phase * h
            
            current_mag = magnitude[idx]
            if new_mag > current_mag * 0.5:
                magnitude[idx] = max(current_mag, new_mag * 0.5)
                added += 1
        
        result = np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
        return result, added
    
    def _apply_phase_coherence(
        self,
        audio: np.ndarray,
        fundamental: float,
    ) -> np.ndarray:
        """Apply phase coherence to harmonics."""
        if fundamental <= 0:
            return audio
        
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        fund_idx = np.argmin(np.abs(freqs - fundamental))
        fund_phase = phase[fund_idx]
        
        # Lock harmonic phases to fundamental
        for h in range(2, 32):
            harmonic_freq = fundamental * h
            if harmonic_freq > self.sr / 2:
                break
            
            idx = np.argmin(np.abs(freqs - harmonic_freq))
            
            # Ideal phase relationship
            ideal_phase = fund_phase * h
            
            # Blend toward ideal
            phase[idx] = 0.7 * phase[idx] + 0.3 * ideal_phase
        
        return np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
    
    def _balance_harmonics(self, audio: np.ndarray) -> np.ndarray:
        """Balance harmonic content."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Golden ratio balance between low, mid, high harmonics
        low_mask = freqs < 500
        mid_mask = (freqs >= 500) & (freqs < 4000)
        high_mask = freqs >= 4000
        
        low_energy = np.sqrt(np.mean(magnitude[low_mask] ** 2)) if np.any(low_mask) else 0
        mid_energy = np.sqrt(np.mean(magnitude[mid_mask] ** 2)) if np.any(mid_mask) else 0
        high_energy = np.sqrt(np.mean(magnitude[high_mask] ** 2)) if np.any(high_mask) else 0
        
        # Target: golden ratio relationship
        if mid_energy > 0:
            target_low = mid_energy * PHI
            target_high = mid_energy / PHI
            
            if low_energy > 0:
                magnitude[low_mask] *= min(2.0, target_low / low_energy) ** 0.3
            if high_energy > 0:
                magnitude[high_mask] *= min(2.0, target_high / high_energy) ** 0.3
        
        result = np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
        
        # Normalize
        peak = np.max(np.abs(result))
        if peak > 0.95:
            result = result * 0.95 / peak
        
        return result
    
    def _calculate_golden_alignment(
        self,
        audio: np.ndarray,
        fundamental: float,
    ) -> float:
        """Calculate alignment to golden ratio harmonics."""
        if fundamental <= 0:
            return 0.5
        
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        alignment = 0
        count = 0
        
        for power in range(1, 6):
            golden_freq = fundamental * (PHI ** power)
            if golden_freq > self.sr / 2:
                break
            
            idx = np.argmin(np.abs(freqs - golden_freq))
            
            # Check if there's energy at golden frequency
            local_mean = np.mean(fft[max(0, idx-3):idx+3])
            if local_mean > 0:
                alignment += fft[idx] / local_mean
                count += 1
        
        return min(1.0, alignment / count) if count > 0 else 0.5
    
    def _calculate_richness(self, audio: np.ndarray) -> float:
        """Calculate harmonic richness."""
        fft = np.abs(np.fft.rfft(audio))
        
        # Count significant peaks
        threshold = np.mean(fft) * 2
        peaks = 0
        for i in range(1, len(fft) - 1):
            if fft[i] > fft[i-1] and fft[i] > fft[i+1] and fft[i] > threshold:
                peaks += 1
        
        return min(1.0, peaks / 20)

