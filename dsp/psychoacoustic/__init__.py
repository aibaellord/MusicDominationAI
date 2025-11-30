"""
Psychoacoustic Mastery Engine
Perfect perceptual optimization based on human hearing.

This module provides:
- Equal Loudness Processing: Perfect loudness perception
- Masking Optimization: Use masking for efficiency
- Critical Band Processing: Process in perceptual bands
- Temporal Masking: Optimize temporal perception
- Spectral Masking: Optimize spectral perception
- Loudness Normalization: Perceptually accurate levels
- Perceptual EQ: Frequency response for perception
- Psychoacoustic Compression: Perceptually transparent dynamics

NO COMPETITOR HAS COMPLETE PSYCHOACOUSTIC MASTERY.
"""

from .equal_loudness import EqualLoudnessProcessor
from .critical_bands import CriticalBandProcessor
from .masking_optimizer import MaskingOptimizer
from .temporal_masking import TemporalMaskingProcessor
from .spectral_masking import SpectralMaskingProcessor
from .loudness_normalization import LoudnessNormalizer
from .perceptual_eq import PerceptualEQ
from .psychoacoustic_engine import PsychoacousticMasteryEngine

__all__ = [
    'EqualLoudnessProcessor',
    'CriticalBandProcessor',
    'MaskingOptimizer',
    'TemporalMaskingProcessor',
    'SpectralMaskingProcessor',
    'LoudnessNormalizer',
    'PerceptualEQ',
    'PsychoacousticMasteryEngine',
]

