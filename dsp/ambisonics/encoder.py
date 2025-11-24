"""
Ambisonics Encoding - 3D Audio Processing
Encode audio to ambisonics format for immersive 3D audio.
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
from scipy import special


def encode_first_order(
    audio: np.ndarray,
    azimuth: float,
    elevation: float,
    distance: float = 1.0,
) -> np.ndarray:
    """
    Encode mono audio to first-order ambisonics (B-format).
    
    Args:
        audio: Input mono audio
        azimuth: Azimuth angle in radians (0 = front, π/2 = right)
        elevation: Elevation angle in radians (0 = horizontal, π/2 = up)
        distance: Distance factor (1.0 = reference)
        
    Returns:
        [W, X, Y, Z] ambisonics channels
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Distance attenuation
    gain = 1.0 / (distance + 1e-10)
    audio_scaled = mono * gain
    
    # First-order encoding coefficients
    # W (omnidirectional)
    w = audio_scaled * (1.0 / np.sqrt(2.0))
    
    # X (front-back)
    x = audio_scaled * np.cos(elevation) * np.cos(azimuth)
    
    # Y (left-right)
    y = audio_scaled * np.cos(elevation) * np.sin(azimuth)
    
    # Z (up-down)
    z = audio_scaled * np.sin(elevation)
    
    # Stack channels
    ambisonics = np.stack([w, x, y, z], axis=0)
    
    return ambisonics.astype(np.float32)


def encode_higher_order(
    audio: np.ndarray,
    azimuth: float,
    elevation: float,
    order: int = 2,
    distance: float = 1.0,
) -> np.ndarray:
    """
    Encode to higher-order ambisonics.
    
    Args:
        audio: Input mono audio
        azimuth: Azimuth angle in radians
        elevation: Elevation angle in radians
        order: Ambisonics order (1, 2, 3, etc.)
        distance: Distance factor
        
    Returns:
        Ambisonics channels (number depends on order)
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Distance attenuation
    gain = 1.0 / (distance + 1e-10)
    audio_scaled = mono * gain
    
    # Compute spherical harmonics
    channels = []
    
    # Order 0 (W)
    channels.append(audio_scaled * (1.0 / np.sqrt(2.0)))
    
    # Higher orders
    for n in range(1, order + 1):
        for m in range(-n, n + 1):
            # Spherical harmonic Y_n^m(azimuth, elevation)
            y_nm = _spherical_harmonic(n, m, azimuth, elevation)
            channels.append(audio_scaled * y_nm)
    
    # Stack channels
    ambisonics = np.stack(channels, axis=0)
    
    return ambisonics.astype(np.float32)


def _spherical_harmonic(n: int, m: int, azimuth: float, elevation: float) -> float:
    """
    Compute spherical harmonic Y_n^m(azimuth, elevation).
    
    Args:
        n: Order
        m: Degree (-n to n)
        azimuth: Azimuth angle
        elevation: Elevation angle
        
    Returns:
        Spherical harmonic value
    """
    # Normalized associated Legendre polynomial
    cos_elev = np.cos(elevation)
    sin_elev = np.sin(elevation)
    
    # Compute P_n^m(cos(elevation))
    if m == 0:
        p_nm = special.lpmn(n, n, cos_elev)[0][n, abs(m)]
    else:
        p_nm = special.lpmn(n, n, cos_elev)[0][n, abs(m)]
    
    # Normalization
    norm = np.sqrt((2 * n + 1) / (4 * np.pi) * np.math.factorial(n - abs(m)) / np.math.factorial(n + abs(m)))
    
    # Azimuthal component
    if m > 0:
        azimuth_component = np.cos(m * azimuth)
    elif m < 0:
        azimuth_component = np.sin(abs(m) * azimuth)
    else:
        azimuth_component = 1.0
    
    # Spherical harmonic
    y_nm = norm * p_nm * azimuth_component
    
    return float(y_nm)


def decode_binaural(
    ambisonics: np.ndarray,
    hrtf_left: Optional[np.ndarray] = None,
    hrtf_right: Optional[np.ndarray] = None,
) -> np.ndarray:
    """
    Decode ambisonics to binaural (headphone) audio.
    
    Args:
        ambisonics: Ambisonics channels [channels, samples]
        hrtf_left: Left HRTF impulse response (optional)
        hrtf_right: Right HRTF impulse response (optional)
        
    Returns:
        [left, right] binaural audio
    """
    # Simplified binaural decoding
    # In production, would use proper HRTF convolution
    
    if ambisonics.shape[0] < 4:
        # Not enough channels for first-order
        return np.stack([ambisonics[0], ambisonics[0]], axis=0)
    
    # First-order B-format decoding
    w = ambisonics[0]  # Omnidirectional
    x = ambisonics[1]   # Front-back
    y = ambisonics[2]   # Left-right
    z = ambisonics[3]   # Up-down
    
    # Simple binaural decoding (simplified)
    # Left = W + Y (left emphasis)
    # Right = W - Y (right emphasis)
    left = w + y * 0.5
    right = w - y * 0.5
    
    # Apply HRTF if available
    if hrtf_left is not None and hrtf_right is not None:
        from scipy import signal
        left = signal.convolve(left, hrtf_left, mode='same')
        right = signal.convolve(right, hrtf_right, mode='same')
    
    return np.stack([left, right], axis=0).astype(np.float32)


def decode_stereo(
    ambisonics: np.ndarray,
    speaker_azimuths: Tuple[float, float] = (-np.pi / 4, np.pi / 4),
) -> np.ndarray:
    """
    Decode ambisonics to stereo.
    
    Args:
        ambisonics: Ambisonics channels
        speaker_azimuths: (left_azimuth, right_azimuth) in radians
        
    Returns:
        [left, right] stereo audio
    """
    if ambisonics.shape[0] < 4:
        return np.stack([ambisonics[0], ambisonics[0]], axis=0)
    
    w = ambisonics[0]
    x = ambisonics[1]
    y = ambisonics[2]
    
    # Decode to speaker positions
    left_az, right_az = speaker_azimuths
    
    # Panning coefficients
    left_gain = 0.5 * (1.0 + np.cos(left_az))
    right_gain = 0.5 * (1.0 + np.cos(right_az))
    
    left = w * left_gain + y * np.sin(left_az)
    right = w * right_gain + y * np.sin(right_az)
    
    return np.stack([left, right], axis=0).astype(np.float32)

