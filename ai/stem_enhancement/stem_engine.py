"""
Stem Enhancement Engine
Individual stem processing and enhancement.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class StemProfile:
    """Profile for a specific stem type."""
    name: str
    eq_curve: Dict[str, float]
    compression: Dict[str, float]
    saturation: float
    stereo_width: float
    enhancement_areas: List[Tuple[float, float]]  # Frequency ranges to enhance


@dataclass
class EnhancedStem:
    """Enhanced stem result."""
    audio: np.ndarray
    stem_type: str
    enhancements_applied: List[str]
    quality_improvement: float


class StemEnhancementEngine:
    """
    Stem Enhancement Engine.
    
    Individual stem processing:
    - Vocals: Clarity, presence, de-ess
    - Drums: Punch, attack, separation
    - Bass: Warmth, sub, definition
    - Other: Balance, clarity, space
    
    COMPETITIVE ADVANTAGES:
    1. Stem-Aware - Understand each stem type
    2. Optimal Processing - Per-stem settings
    3. Quality Enhancement - Improve each stem
    4. Mix Integration - Work together
    5. AI Detection - Auto-identify stems
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Stem Enhancement Engine."""
        self.sr = sr
        
        # Stem profiles
        self.profiles = {
            'vocals': StemProfile(
                name='vocals',
                eq_curve={'80': -3, '250': -2, '3000': 3, '8000': 2, '12000': 1},
                compression={'ratio': 3.0, 'threshold': 0.3, 'attack': 0.01, 'release': 0.1},
                saturation=0.05,
                stereo_width=0.9,
                enhancement_areas=[(2000, 5000), (8000, 12000)],
            ),
            'drums': StemProfile(
                name='drums',
                eq_curve={'60': 3, '150': -2, '400': -3, '3000': 2, '8000': 1},
                compression={'ratio': 4.0, 'threshold': 0.4, 'attack': 0.001, 'release': 0.05},
                saturation=0.1,
                stereo_width=1.2,
                enhancement_areas=[(40, 100), (2000, 5000)],
            ),
            'bass': StemProfile(
                name='bass',
                eq_curve={'40': 2, '80': 3, '200': -1, '800': -2, '2000': 1},
                compression={'ratio': 4.0, 'threshold': 0.35, 'attack': 0.005, 'release': 0.1},
                saturation=0.08,
                stereo_width=0.8,
                enhancement_areas=[(40, 100), (500, 1000)],
            ),
            'other': StemProfile(
                name='other',
                eq_curve={'200': -1, '500': 0, '2000': 1, '6000': 1},
                compression={'ratio': 2.0, 'threshold': 0.4, 'attack': 0.01, 'release': 0.15},
                saturation=0.03,
                stereo_width=1.1,
                enhancement_areas=[(1000, 4000)],
            ),
        }
        
        logger.info("StemEnhancementEngine initialized")
    
    def enhance(
        self,
        audio: np.ndarray,
        stem_type: str,
        mode: str = 'full',
        custom_profile: Optional[StemProfile] = None,
    ) -> EnhancedStem:
        """
        Enhance a stem.
        
        Args:
            audio: Stem audio
            stem_type: Type of stem
            mode: Processing mode
            custom_profile: Optional custom profile
            
        Returns:
            EnhancedStem
        """
        logger.info(f"Enhancing {stem_type} stem: mode={mode}")
        
        # Get profile
        profile = custom_profile or self.profiles.get(stem_type, self.profiles['other'])
        
        enhancements = []
        current = audio.copy()
        quality_before = self._estimate_quality(current)
        
        # Stage 1: EQ
        current = self._apply_eq(current, profile)
        enhancements.append('eq')
        
        # Stage 2: Compression
        if mode != 'light':
            current = self._apply_compression(current, profile)
            enhancements.append('compression')
        
        # Stage 3: Saturation
        if profile.saturation > 0:
            current = self._apply_saturation(current, profile)
            enhancements.append('saturation')
        
        # Stage 4: Enhancement areas
        if mode in ['full', 'maximum']:
            current = self._enhance_areas(current, profile)
            enhancements.append('enhancement')
        
        # Stage 5: Stem-specific processing
        if stem_type == 'vocals':
            current = self._process_vocals(current, mode)
            enhancements.append('vocal_processing')
        elif stem_type == 'drums':
            current = self._process_drums(current, mode)
            enhancements.append('drum_processing')
        elif stem_type == 'bass':
            current = self._process_bass(current, mode)
            enhancements.append('bass_processing')
        
        quality_after = self._estimate_quality(current)
        improvement = quality_after - quality_before
        
        logger.info(f"Stem enhancement complete: improvement={improvement:.3f}")
        
        return EnhancedStem(
            audio=current.astype(np.float32),
            stem_type=stem_type,
            enhancements_applied=enhancements,
            quality_improvement=improvement,
        )
    
    def enhance_all_stems(
        self,
        stems: Dict[str, np.ndarray],
        mode: str = 'full',
    ) -> Dict[str, EnhancedStem]:
        """Enhance all stems."""
        enhanced = {}
        
        for stem_type, audio in stems.items():
            enhanced[stem_type] = self.enhance(audio, stem_type, mode)
        
        return enhanced
    
    def _apply_eq(
        self,
        audio: np.ndarray,
        profile: StemProfile,
    ) -> np.ndarray:
        """Apply EQ curve."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        eq = np.ones_like(freqs)
        
        for freq_str, gain_db in profile.eq_curve.items():
            freq = float(freq_str)
            gain_linear = 10 ** (gain_db / 20)
            bandwidth = freq * 0.5
            eq += (gain_linear - 1) * np.exp(-((freqs - freq) / bandwidth) ** 2)
        
        return np.fft.irfft(fft * eq, len(audio))
    
    def _apply_compression(
        self,
        audio: np.ndarray,
        profile: StemProfile,
    ) -> np.ndarray:
        """Apply compression."""
        result = audio.copy()
        
        threshold = profile.compression['threshold']
        ratio = profile.compression['ratio']
        
        # Envelope
        window = 256
        envelope = np.sqrt(np.convolve(audio ** 2, np.ones(window) / window, mode='same'))
        
        # Gain reduction
        gain = np.ones_like(envelope)
        above = envelope > threshold
        
        if np.any(above):
            excess = envelope[above] - threshold
            gain[above] = (threshold + excess / ratio) / (envelope[above] + 1e-10)
        
        # Smooth gain
        gain = np.convolve(gain, np.ones(64) / 64, mode='same')
        
        return result * gain
    
    def _apply_saturation(
        self,
        audio: np.ndarray,
        profile: StemProfile,
    ) -> np.ndarray:
        """Apply saturation."""
        amount = profile.saturation
        return np.tanh(audio * (1 + amount * 3)) / np.tanh(1 + amount * 3)
    
    def _enhance_areas(
        self,
        audio: np.ndarray,
        profile: StemProfile,
    ) -> np.ndarray:
        """Enhance specific frequency areas."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        enhancement = np.ones_like(freqs)
        
        for low, high in profile.enhancement_areas:
            center = (low + high) / 2
            width = (high - low) / 2
            boost = 1.1 + 0.1 * np.exp(-((freqs - center) / width) ** 2)
            enhancement *= boost
        
        return np.fft.irfft(fft * enhancement, len(audio))
    
    def _process_vocals(
        self,
        audio: np.ndarray,
        mode: str,
    ) -> np.ndarray:
        """Vocal-specific processing."""
        result = audio.copy()
        
        # De-ess (reduce sibilance)
        fft = np.fft.rfft(result)
        freqs = np.fft.rfftfreq(len(result), 1/self.sr)
        
        # Sibilance range (5-8kHz)
        sibilance_mask = (freqs >= 5000) & (freqs < 8000)
        sibilance_level = np.mean(np.abs(fft[sibilance_mask]))
        overall_level = np.mean(np.abs(fft))
        
        if sibilance_level > overall_level * 1.5:
            # Reduce sibilance
            reduction = np.ones_like(freqs)
            reduction[sibilance_mask] = 0.7
            fft = fft * reduction
            result = np.fft.irfft(fft, len(result))
        
        return result
    
    def _process_drums(
        self,
        audio: np.ndarray,
        mode: str,
    ) -> np.ndarray:
        """Drum-specific processing."""
        result = audio.copy()
        
        # Transient enhancement
        diff = np.abs(np.diff(result, prepend=result[0]))
        threshold = np.mean(diff) + 2 * np.std(diff)
        transients = diff > threshold
        
        # Boost transients
        expansion = int(self.sr * 0.003)  # 3ms
        for i in np.where(transients)[0]:
            end = min(len(result), i + expansion)
            result[i:end] *= 1.1
        
        return np.clip(result, -1, 1)
    
    def _process_bass(
        self,
        audio: np.ndarray,
        mode: str,
    ) -> np.ndarray:
        """Bass-specific processing."""
        result = audio.copy()
        
        # Sub-bass enhancement
        fft = np.fft.rfft(result)
        freqs = np.fft.rfftfreq(len(result), 1/self.sr)
        
        # Boost sub (30-60Hz)
        sub_boost = 1 + 0.15 * np.exp(-((freqs - 45) / 15) ** 2)
        
        return np.fft.irfft(fft * sub_boost, len(result))
    
    def _estimate_quality(self, audio: np.ndarray) -> float:
        """Estimate audio quality."""
        rms = np.sqrt(np.mean(audio ** 2))
        peak = np.max(np.abs(audio))
        crest = peak / (rms + 1e-10)
        
        # Good quality = balanced crest factor
        crest_score = 1 - abs(crest - 6) / 10
        
        # Good RMS
        rms_score = 1 if 0.05 <= rms <= 0.3 else 0.7
        
        return (crest_score + rms_score) / 2

