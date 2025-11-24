"""
Advanced Spatial Audio Mathematics
3D Sound Field: spherical harmonics, HRTF interpolation, binaural rendering.
Mathematically precise spatial audio.
"""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np
from scipy import special
from scipy.interpolate import interp1d


def spherical_harmonics(
    order: int,
    azimuth: np.ndarray,
    elevation: np.ndarray,
) -> np.ndarray:
    """
    Computes spherical harmonics for 3D sound field representation.
    
    Args:
        order: Spherical harmonics order
        azimuth: Azimuth angles (radians)
        elevation: Elevation angles (radians)
        
    Returns:
        Spherical harmonics coefficients [n_harmonics, n_samples]
    """
    n_samples = len(azimuth)
    n_harmonics = (order + 1) ** 2
    
    Y = np.zeros((n_harmonics, n_samples), dtype=complex)
    
    idx = 0
    for n in range(order + 1):
        for m in range(-n, n + 1):
            # Associated Legendre polynomial
            P = special.lpmv(np.abs(m), n, np.sin(elevation))
            
            # Normalization
            norm = np.sqrt(
                (2 * n + 1) * np.math.factorial(n - np.abs(m)) /
                (4 * np.pi * np.math.factorial(n + np.abs(m)))
            )
            
            if m < 0:
                # Negative m
                Y[idx] = norm * P * np.sin(np.abs(m) * azimuth)
            elif m == 0:
                # m = 0
                Y[idx] = norm * P
            else:
                # Positive m
                Y[idx] = norm * P * np.cos(m * azimuth)
            
            idx += 1
    
    return Y


def hrtf_interpolation(
    hrtf_data: np.ndarray,
    azimuth: float,
    elevation: float,
    method: str = "bilinear",
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Interpolates HRTF for arbitrary azimuth/elevation.
    
    Args:
        hrtf_data: HRTF dataset [n_azimuth, n_elevation, n_freq, 2]
        azimuth: Target azimuth (degrees)
        elevation: Target elevation (degrees)
        method: Interpolation method
        
    Returns:
        (left_hrtf, right_hrtf) [n_freq]
    """
    # Normalize angles
    azimuth = np.mod(azimuth, 360.0)
    elevation = np.clip(elevation, -90.0, 90.0)
    
    n_azimuth, n_elevation, n_freq, n_channels = hrtf_data.shape
    
    # Get azimuth/elevation grid
    az_grid = np.linspace(0, 360, n_azimuth)
    el_grid = np.linspace(-90, 90, n_elevation)
    
    if method == "bilinear":
        # Bilinear interpolation
        # Find surrounding points
        az_idx = np.searchsorted(az_grid, azimuth)
        el_idx = np.searchsorted(el_grid, elevation)
        
        # Clamp indices
        az_idx = np.clip(az_idx, 0, n_azimuth - 1)
        el_idx = np.clip(el_idx, 0, n_elevation - 1)
        
        # Get corner points
        az0, az1 = az_grid[az_idx - 1], az_grid[az_idx]
        el0, el1 = el_grid[el_idx - 1], el_grid[el_idx]
        
        # Interpolation weights
        wa = (azimuth - az0) / (az1 - az0) if az1 != az0 else 0.0
        we = (elevation - el0) / (el1 - el0) if el1 != el0 else 0.0
        
        # Bilinear interpolation
        hrtf_interp = np.zeros((n_freq, n_channels), dtype=complex)
        
        for ch in range(n_channels):
            # Corner values
            v00 = hrtf_data[az_idx - 1, el_idx - 1, :, ch]
            v01 = hrtf_data[az_idx - 1, el_idx, :, ch]
            v10 = hrtf_data[az_idx, el_idx - 1, :, ch]
            v11 = hrtf_data[az_idx, el_idx, :, ch]
            
            # Interpolate
            hrtf_interp[:, ch] = (
                (1 - wa) * (1 - we) * v00 +
                (1 - wa) * we * v01 +
                wa * (1 - we) * v10 +
                wa * we * v11
            )
        
        return hrtf_interp[:, 0], hrtf_interp[:, 1]
    
    else:
        # Nearest neighbor
        az_idx = np.argmin(np.abs(az_grid - azimuth))
        el_idx = np.argmin(np.abs(el_grid - elevation))
        
        return hrtf_data[az_idx, el_idx, :, 0], hrtf_data[az_idx, el_idx, :, 1]


def binaural_rendering(
    audio: np.ndarray,
    sr: int,
    azimuth: float,
    elevation: float,
    distance: float = 1.0,
    hrtf_data: Optional[np.ndarray] = None,
) -> np.ndarray:
    """
    Binaural rendering with HRTF.
    
    Args:
        audio: Input audio (mono or stereo)
        sr: Sample rate
        azimuth: Azimuth angle (degrees)
        elevation: Elevation angle (degrees)
        distance: Distance factor
        hrtf_data: HRTF dataset (optional)
        
    Returns:
        Binaural stereo audio
    """
    # Convert to mono if needed
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Apply distance attenuation
    if distance != 1.0:
        # Inverse square law
        gain = 1.0 / (distance ** 2)
        mono = mono * gain
    
    # Get HRTF
    if hrtf_data is not None:
        # Interpolate HRTF
        left_hrtf, right_hrtf = hrtf_interpolation(
            hrtf_data, azimuth, elevation
        )
        
        # Apply HRTF in frequency domain
        n_fft = len(mono)
        audio_fft = np.fft.fft(mono, n=n_fft)
        
        # Pad HRTF to match
        if len(left_hrtf) < n_fft:
            left_hrtf_padded = np.zeros(n_fft, dtype=complex)
            right_hrtf_padded = np.zeros(n_fft, dtype=complex)
            left_hrtf_padded[:len(left_hrtf)] = left_hrtf
            right_hrtf_padded[:len(right_hrtf)] = right_hrtf
        else:
            left_hrtf_padded = left_hrtf[:n_fft]
            right_hrtf_padded = right_hrtf[:n_fft]
        
        # Convolve
        left_fft = audio_fft * left_hrtf_padded
        right_fft = audio_fft * right_hrtf_padded
        
        # IFFT
        left = np.real(np.fft.ifft(left_fft))
        right = np.real(np.fft.ifft(right_fft))
        
        # Stack to stereo
        binaural = np.stack([left, right], axis=1)
    
    else:
        # Simplified binaural (ITD/ILD only)
        # Interaural Time Difference (ITD)
        c = 343.0  # Speed of sound (m/s)
        head_radius = 0.0875  # Average head radius (m)
        
        azimuth_rad = np.deg2rad(azimuth)
        itd = head_radius * (azimuth_rad + np.sin(azimuth_rad)) / c
        
        # Interaural Level Difference (ILD)
        # Simplified: more attenuation for far ear
        ild_db = 3.0 * np.abs(np.sin(azimuth_rad))
        
        # Apply ITD (delay)
        itd_samples = int(itd * sr)
        if azimuth > 0:
            # Right ear delayed
            left = mono
            right = np.pad(mono, (itd_samples, 0))[:len(mono)]
        else:
            # Left ear delayed
            left = np.pad(mono, (itd_samples, 0))[:len(mono)]
            right = mono
        
        # Apply ILD (gain)
        left_gain = 10 ** (-ild_db / 20.0) if azimuth < 0 else 1.0
        right_gain = 10 ** (-ild_db / 20.0) if azimuth > 0 else 1.0
        
        left = left * left_gain
        right = right * right_gain
        
        # Stack to stereo
        binaural = np.stack([left, right], axis=1)
    
    return binaural.astype(np.float32)


def ambisonic_encode(
    audio: np.ndarray,
    azimuth: float,
    elevation: float,
    order: int = 1,
) -> np.ndarray:
    """
    Encodes audio to Ambisonics format.
    
    Args:
        audio: Input audio (mono)
        azimuth: Azimuth angle (degrees)
        elevation: Elevation angle (degrees)
        order: Ambisonics order
        
    Returns:
        Ambisonics channels [n_samples, n_channels]
    """
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)
    
    azimuth_rad = np.deg2rad(azimuth)
    elevation_rad = np.deg2rad(elevation)
    
    # Spherical harmonics
    Y = spherical_harmonics(order, azimuth_rad, elevation_rad)
    
    # Encode
    n_channels = Y.shape[0]
    n_samples = len(audio)
    
    ambisonic = np.zeros((n_samples, n_channels))
    
    for ch in range(n_channels):
        ambisonic[:, ch] = audio * np.real(Y[ch, 0])
    
    return ambisonic.astype(np.float32)

