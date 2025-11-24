"""
Saturation and Harmonic Enhancement
Tube, tape, transformer modeling with frequency-dependent distortion.
"""

from __future__ import annotations

from typing import Optional
import numpy as np
from scipy import signal


def tube_saturation(
    audio: np.ndarray,
    drive: float = 1.0,
    bias: float = 0.0,
    asymmetry: float = 0.0,
) -> np.ndarray:
    """
    Tube saturation modeling with asymmetric distortion.
    
    Args:
        audio: Input audio
        drive: Drive amount (0.0-10.0)
        bias: DC bias (0.0-1.0)
        asymmetry: Asymmetric distortion (0.0-1.0)
        
    Returns:
        Saturated audio
    """
    # Apply drive
    driven = audio * (1.0 + drive)
    
    # Add bias
    biased = driven + bias
    
    # Asymmetric tube characteristic
    # Positive: soft clipping, Negative: harder clipping
    positive = np.maximum(biased, 0.0)
    negative = np.minimum(biased, 0.0)
    
    # Soft clipping for positive (tube characteristic)
    positive_clipped = np.tanh(positive * (1.0 + asymmetry))
    
    # Harder clipping for negative
    negative_clipped = np.tanh(negative * (1.0 - asymmetry * 0.5))
    
    # Combine
    saturated = positive_clipped + negative_clipped
    
    # Normalize
    saturated = saturated / (1.0 + drive * 0.1)
    
    return saturated.astype(np.float32)


def tape_saturation(
    audio: np.ndarray,
    sr: int,
    drive: float = 1.0,
    bias: float = 0.0,
    hysteresis: float = 0.1,
    wow_flutter: float = 0.0,
) -> np.ndarray:
    """
    Tape saturation with hysteresis and wow/flutter.
    
    Args:
        audio: Input audio
        sr: Sample rate
        drive: Drive amount
        bias: Tape bias
        hysteresis: Hysteresis amount (memory effect)
        wow_flutter: Wow and flutter amount (0.0-1.0)
        
    Returns:
        Tape-saturated audio
    """
    # Apply drive
    driven = audio * (1.0 + drive)
    
    # Add bias
    biased = driven + bias
    
    # Hysteresis (memory effect)
    if hysteresis > 0:
        # Simple hysteresis model
        output = np.zeros_like(biased)
        state = 0.0
        
        for i in range(len(biased)):
            input_val = biased[i]
            # Hysteresis: output depends on previous state
            if input_val > state:
                # Rising: softer saturation
                output[i] = np.tanh(input_val * (1.0 - hysteresis))
            else:
                # Falling: harder saturation
                output[i] = np.tanh(input_val * (1.0 + hysteresis))
            state = output[i]
        
        saturated = output
    else:
        saturated = np.tanh(biased)
    
    # Wow and flutter (speed variation)
    if wow_flutter > 0:
        # Generate low-frequency modulation
        t = np.arange(len(saturated)) / sr
        modulation = 1.0 + wow_flutter * 0.01 * np.sin(2 * np.pi * 0.5 * t)  # 0.5 Hz wow
        modulation += wow_flutter * 0.005 * np.sin(2 * np.pi * 6.0 * t)  # 6 Hz flutter
        
        # Apply time-varying delay (simplified)
        # In production, would use proper time-stretching
        saturated = saturated * modulation
    
    # Normalize
    saturated = saturated / (1.0 + drive * 0.1)
    
    return saturated.astype(np.float32)


def transformer_saturation(
    audio: np.ndarray,
    drive: float = 1.0,
    frequency_dependent: bool = True,
) -> np.ndarray:
    """
    Transformer saturation with frequency-dependent characteristics.
    
    Args:
        audio: Input audio
        drive: Drive amount
        frequency_dependent: Apply frequency-dependent saturation
        
    Returns:
        Transformer-saturated audio
    """
    if frequency_dependent:
        # Apply different saturation to different frequency bands
        # Low frequencies: more saturation
        # High frequencies: less saturation
        
        # Simple implementation: split into bands
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Low-pass for low frequencies
        sos_lp = signal.butter(4, 500, btype='low', fs=44100, output='sos')
        low = signal.sosfilt(sos_lp, mono)
        
        # High-pass for high frequencies
        sos_hp = signal.butter(4, 500, btype='high', fs=44100, output='sos')
        high = signal.sosfilt(sos_hp, mono)
        
        # Apply different saturation
        low_sat = np.tanh(low * (1.0 + drive * 1.5))  # More saturation for lows
        high_sat = np.tanh(high * (1.0 + drive * 0.5))  # Less saturation for highs
        
        saturated = low_sat + high_sat
        
        # Replicate to original channels if needed
        if audio.ndim > 1:
            saturated = np.stack([saturated] * audio.shape[1], axis=1)
    else:
        # Simple saturation
        driven = audio * (1.0 + drive)
        saturated = np.tanh(driven)
    
    # Normalize
    saturated = saturated / (1.0 + drive * 0.1)
    
    return saturated.astype(np.float32)


def harmonic_enhancement(
    audio: np.ndarray,
    sr: int,
    harmonic_amount: float = 0.2,
    even_odd_ratio: float = 0.5,
) -> np.ndarray:
    """
    Add musical harmonics intelligently.
    
    Args:
        audio: Input audio
        sr: Sample rate
        harmonic_amount: Amount of harmonics to add (0.0-1.0)
        even_odd_ratio: Ratio of even to odd harmonics (0.0-1.0)
        
    Returns:
        Harmonic-enhanced audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Generate harmonics
    harmonics = np.zeros_like(mono)
    
    # Even harmonics (2nd, 4th, 6th)
    even_weight = even_odd_ratio * harmonic_amount
    for n in [2, 4, 6]:
        # Generate nth harmonic
        harmonic = np.sign(mono) * (np.abs(mono) ** (1.0 / n))
        harmonics += harmonic * even_weight / 3.0
    
    # Odd harmonics (3rd, 5th, 7th)
    odd_weight = (1.0 - even_odd_ratio) * harmonic_amount
    for n in [3, 5, 7]:
        # Generate nth harmonic
        harmonic = np.sign(mono) * (np.abs(mono) ** (1.0 / n))
        harmonics += harmonic * odd_weight / 3.0
    
    # Mix with original
    enhanced = mono + harmonics * 0.1  # Scale down harmonics
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        enhanced = np.stack([enhanced] * audio.shape[1], axis=1)
    
    return enhanced.astype(np.float32)


def adaptive_saturation(
    audio: np.ndarray,
    sr: int,
    saturation_type: str = "auto",
    amount: float = 0.5,
) -> np.ndarray:
    """
    Adaptive saturation that selects best type based on content.
    
    Args:
        audio: Input audio
        sr: Sample rate
        saturation_type: "auto", "tube", "tape", "transformer"
        amount: Saturation amount (0.0-1.0)
        
    Returns:
        Saturated audio
    """
    if saturation_type == "auto":
        # Analyze audio to select best type
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Analyze frequency content
        fft = np.fft.rfft(mono)
        freqs = np.fft.rfftfreq(len(mono), 1.0 / sr)
        magnitude = np.abs(fft)
        
        low_energy = np.sum(magnitude[freqs < 200])
        mid_energy = np.sum(magnitude[(freqs >= 200) & (freqs < 5000)])
        high_energy = np.sum(magnitude[freqs >= 5000])
        total_energy = low_energy + mid_energy + high_energy
        
        if low_energy / total_energy > 0.4:
            # Bass-heavy: use transformer
            saturation_type = "transformer"
        elif mid_energy / total_energy > 0.5:
            # Mid-heavy: use tube
            saturation_type = "tube"
        else:
            # Balanced: use tape
            saturation_type = "tape"
    
    drive = amount * 5.0  # Scale to 0-5
    
    if saturation_type == "tube":
        return tube_saturation(audio, drive=drive)
    elif saturation_type == "tape":
        return tape_saturation(audio, sr, drive=drive)
    elif saturation_type == "transformer":
        return transformer_saturation(audio, drive=drive)
    else:
        return tube_saturation(audio, drive=drive)  # Default

