"""
Golden Ratio and Fractal Integration in DSP
Applies sacred geometry principles to audio processing parameters.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, Any, List, Optional
import math

# Golden Ratio constant
PHI = (1 + math.sqrt(5)) / 2  # ≈ 1.618


def golden_ratio_timing(duration: float, num_points: int = 10) -> np.ndarray:
    """
    Generate timing points based on Golden Ratio.
    
    Args:
        duration: Total duration in seconds
        num_points: Number of timing points
        
    Returns:
        Array of timing points in seconds
    """
    points = []
    current = 0.0
    
    for i in range(num_points):
        points.append(current)
        # Next point is at golden ratio fraction
        segment = duration / (PHI ** (i + 1))
        current += segment
        if current >= duration:
            break
    
    return np.array(points)


def fractal_eq_bands(
    base_freq: float = 1000.0,
    num_bands: int = 8,
    scale_factor: float = PHI,
) -> List[Dict[str, float]]:
    """
    Generate EQ bands using fractal/Golden Ratio spacing.
    
    Args:
        base_freq: Base frequency (Hz)
        num_bands: Number of bands
        scale_factor: Scaling factor (default: Golden Ratio)
        
    Returns:
        List of EQ band dictionaries
    """
    bands = []
    current_freq = base_freq
    
    for i in range(num_bands):
        # Alternate above and below base
        if i % 2 == 0:
            freq = base_freq * (scale_factor ** (i // 2))
        else:
            freq = base_freq / (scale_factor ** ((i + 1) // 2))
        
        bands.append({
            "f0": float(freq),
            "q": float(PHI),  # Golden Ratio Q
            "gain_db": 0.0,  # To be set by optimizer
        })
    
    return bands


def golden_ratio_reverb_taps(
    max_delay: float = 0.1,
    num_taps: int = 8,
) -> List[float]:
    """
    Generate reverb delay taps using Golden Ratio spacing.
    
    Args:
        max_delay: Maximum delay time in seconds
        num_taps: Number of taps
        
    Returns:
        List of delay times in seconds
    """
    taps = []
    for i in range(num_taps):
        # Golden ratio spacing
        delay = max_delay / (PHI ** i)
        taps.append(delay)
    
    return sorted(taps)


def fractal_compression_bands(
    num_bands: int = 4,
    crossover_base: float = 200.0,
) -> List[float]:
    """
    Generate compression crossover frequencies using fractal spacing.
    
    Args:
        num_bands: Number of bands
        crossover_base: Base crossover frequency
        
    Returns:
        List of crossover frequencies
    """
    crossovers = []
    current = crossover_base
    
    for i in range(num_bands - 1):
        crossovers.append(current)
        current *= PHI  # Golden ratio spacing
    
    return crossovers


def apply_golden_ratio_modulation(
    audio: np.ndarray,
    sr: int,
    base_rate: float = 1.0,
    depth: float = 0.1,
) -> np.ndarray:
    """
    Apply Golden Ratio-based modulation (chorus/flanger).
    
    Args:
        audio: Input audio
        sr: Sample rate
        base_rate: Base modulation rate (Hz)
        depth: Modulation depth
        
    Returns:
        Modulated audio
    """
    t = np.arange(len(audio)) / sr
    # Golden ratio modulation rate
    rate = base_rate * PHI
    # LFO with golden ratio phase relationships
    lfo = np.sin(2 * np.pi * rate * t) * depth
    
    # Apply modulation (simplified - would use proper delay line in production)
    modulated = audio * (1.0 + lfo)
    return modulated.astype(np.float32)


def golden_ratio_gain_automation(
    duration: float,
    sr: int,
    base_gain: float = 1.0,
    variation: float = 0.1,
) -> np.ndarray:
    """
    Generate gain automation curve using Golden Ratio timing.
    
    Args:
        duration: Duration in seconds
        sr: Sample rate
        base_gain: Base gain
        variation: Gain variation amount
        
    Returns:
        Gain automation curve
    """
    num_samples = int(duration * sr)
    timing_points = golden_ratio_timing(duration, num_points=20)
    
    # Create gain curve
    gain_curve = np.ones(num_samples, dtype=np.float32) * base_gain
    
    for i, t_point in enumerate(timing_points):
        sample_idx = int(t_point * sr)
        if sample_idx < num_samples:
            # Golden ratio-based gain variation
            gain_variation = variation * math.sin(2 * np.pi * i / PHI)
            gain_curve[sample_idx:] += gain_variation
    
    return gain_curve


def integrate_golden_ratio_into_config(
    base_config: Dict[str, Any],
    audio_duration: float,
    sr: int = 44100,
) -> Dict[str, Any]:
    """
    Integrate Golden Ratio and fractal patterns into processing configuration.
    
    Args:
        base_config: Base configuration
        audio_duration: Audio duration in seconds
        sr: Sample rate
        
    Returns:
        Enhanced configuration with Golden Ratio parameters
    """
    enhanced = base_config.copy()
    
    # Add Golden Ratio EQ bands if not present
    if "eq_bands" not in enhanced or not enhanced["eq_bands"]:
        enhanced["eq_bands"] = fractal_eq_bands(
            base_freq=1000.0,
            num_bands=8,
        )
    
    # Add Golden Ratio reverb taps
    if "reverb_taps" not in enhanced:
        enhanced["reverb_taps"] = golden_ratio_reverb_taps(
            max_delay=0.1,
            num_taps=8,
        )
    
    # Add fractal compression bands
    if "multiband" in enhanced and enhanced.get("multiband"):
        if "crossover_freqs" not in enhanced:
            enhanced["crossover_freqs"] = fractal_compression_bands(
                num_bands=4,
                crossover_base=200.0,
            )
    
    # Add Golden Ratio modulation
    if "modulation_enabled" not in enhanced:
        enhanced["modulation_enabled"] = True
        enhanced["modulation_rate"] = 1.0 * PHI  # Golden ratio rate
        enhanced["modulation_depth"] = 0.1
    
    # Add gain automation
    if "gain_automation" not in enhanced:
        enhanced["gain_automation"] = golden_ratio_gain_automation(
            duration=audio_duration,
            sr=sr,
            base_gain=1.0,
            variation=0.05,
        ).tolist()
    
    return enhanced

