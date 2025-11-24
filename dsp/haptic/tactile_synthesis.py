"""
Psycho-Tactile Modeling
Generates "felt bass" tactile feedback for haptic actuators.
Low-frequency synthesis with phase-locked harmonics mapped to haptic devices.
"""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np
from scipy import signal


def synthesize_tactile_bass(
    audio: np.ndarray,
    sr: int,
    frequency_range: Tuple[float, float] = (20.0, 200.0),
    phase_lock: bool = True,
) -> np.ndarray:
    """
    Synthesize tactile bass track from audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        frequency_range: Frequency range for tactile synthesis (Hz)
        phase_lock: Whether to phase-lock harmonics
        
    Returns:
        Tactile vibration track
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Extract low-frequency content
    low_freq, high_freq = frequency_range
    nyquist = sr / 2.0
    
    # Band-pass filter
    b, a = signal.butter(4, [low_freq / nyquist, high_freq / nyquist], 'band')
    filtered = signal.filtfilt(b, a, mono)
    
    # Enhance with phase-locked harmonics
    if phase_lock:
        # Generate harmonics
        fundamental = (low_freq + high_freq) / 2.0
        harmonics = [fundamental * (i + 1) for i in range(3)]  # 3 harmonics
        
        enhanced = filtered.copy()
        for harmonic_freq in harmonics:
            if harmonic_freq < nyquist:
                # Generate harmonic tone
                t = np.arange(len(mono)) / sr
                harmonic = np.sin(2.0 * np.pi * harmonic_freq * t)
                
                # Phase-lock to fundamental
                phase_shift = np.angle(np.fft.fft(filtered)[int(fundamental * len(mono) / sr)])
                harmonic = np.roll(harmonic, int(phase_shift * len(mono) / (2 * np.pi)))
                
                # Add harmonic with reduced amplitude
                enhanced += harmonic * 0.3 * np.abs(filtered) / (np.max(np.abs(filtered)) + 1e-12)
        
        filtered = enhanced
    
    # Normalize
    max_val = np.max(np.abs(filtered))
    if max_val > 0:
        filtered = filtered / max_val
    
    return filtered.astype(np.float32)


def map_to_haptic_actuator(
    tactile_signal: np.ndarray,
    actuator_type: str = "phone",
    intensity: float = 1.0,
) -> np.ndarray:
    """
    Map tactile signal to haptic actuator characteristics.
    
    Args:
        tactile_signal: Tactile vibration signal
        actuator_type: Type of actuator ("phone", "controller", "chair")
        intensity: Intensity multiplier (0-1)
        
    Returns:
        Mapped haptic signal
    """
    mapped = tactile_signal.copy()
    
    if actuator_type == "phone":
        # Phone actuators: limited frequency response, prefer 100-200 Hz
        # Apply gentle low-pass and boost mid-range
        from scipy import signal
        sr = 44100  # Assume standard sample rate
        nyquist = sr / 2.0
        
        # Low-pass at 250 Hz
        b, a = signal.butter(4, 250.0 / nyquist, 'low')
        mapped = signal.filtfilt(b, a, mapped)
        
        # Boost 100-200 Hz range
        from dsp.eq import apply_parametric_eq
        mapped = apply_parametric_eq(
            mapped,
            sr,
            [(150.0, 3.0 * intensity, 2.0)],
        )
    
    elif actuator_type == "controller":
        # Game controller: wider frequency response, prefer 50-150 Hz
        from scipy import signal
        sr = 44100
        nyquist = sr / 2.0
        
        # Low-pass at 200 Hz
        b, a = signal.butter(4, 200.0 / nyquist, 'low')
        mapped = signal.filtfilt(b, a, mapped)
        
        # Boost 80-120 Hz range
        from dsp.eq import apply_parametric_eq
        mapped = apply_parametric_eq(
            mapped,
            sr,
            [(100.0, 4.0 * intensity, 2.0)],
        )
    
    elif actuator_type == "chair":
        # Haptic chair: very low frequencies, 20-80 Hz
        from scipy import signal
        sr = 44100
        nyquist = sr / 2.0
        
        # Band-pass 20-80 Hz
        b, a = signal.butter(4, [20.0 / nyquist, 80.0 / nyquist], 'band')
        mapped = signal.filtfilt(b, a, mapped)
        
        # Boost 40-60 Hz range
        from dsp.eq import apply_parametric_eq
        mapped = apply_parametric_eq(
            mapped,
            sr,
            [(50.0, 5.0 * intensity, 2.0)],
        )
    
    # Apply intensity
    mapped = mapped * intensity
    
    # Normalize
    max_val = np.max(np.abs(mapped))
    if max_val > 1.0:
        mapped = mapped / max_val
    
    return mapped.astype(np.float32)


def generate_vibration_track(
    audio: np.ndarray,
    sr: int,
    actuator_type: str = "phone",
    intensity: float = 1.0,
    output_path: Optional[str] = None,
) -> np.ndarray:
    """
    Generate vibration track for haptic playback.
    
    Args:
        audio: Input audio
        sr: Sample rate
        actuator_type: Type of actuator
        intensity: Intensity (0-1)
        output_path: Optional path to save track
        
    Returns:
        Vibration track
    """
    # Synthesize tactile bass
    tactile = synthesize_tactile_bass(audio, sr)
    
    # Map to actuator
    vibration = map_to_haptic_actuator(tactile, actuator_type, intensity)
    
    # Save if path provided
    if output_path:
        try:
            import soundfile as sf
            sf.write(output_path, vibration, sr)
        except ImportError:
            pass  # soundfile not available
    
    return vibration

