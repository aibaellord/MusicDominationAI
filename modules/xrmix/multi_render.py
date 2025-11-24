"""
Cross-Reality Mixing (XRMix)
Multi-medium optimization for stereo, binaural, ambisonic, car, phone playback.
Automatic multi-render per profile with meta-optimizer.
"""

from __future__ import annotations

import json
import os
from typing import Dict, List, Optional, Tuple

import numpy as np

from dsp.ambisonics.encoder import encode_first_order
from dsp.psychoacoustics import apply_hrtf_stereo


# Render targets
RENDER_TARGETS = ["stereo", "binaural", "ambisonic", "car", "phone"]

# Device profile paths
DEVICE_PROFILES_PATH = "configs/device_profiles.json"


def load_device_profiles() -> Dict:
    """Load device profiles from JSON."""
    if os.path.exists(DEVICE_PROFILES_PATH):
        with open(DEVICE_PROFILES_PATH, 'r') as f:
            return json.load(f)
    return {"profiles": {}, "default": "spotify"}


def get_profile_for_target(render_target: str) -> Dict:
    """Get device profile for render target."""
    profiles = load_device_profiles()
    
    # Map render targets to profiles
    target_map = {
        "stereo": "spotify",
        "binaural": "spotify",  # Use standard profile
        "ambisonic": "spotify",
        "car": "car_stereo",
        "phone": "iphone",
    }
    
    profile_key = target_map.get(render_target, profiles.get("default", "spotify"))
    return profiles["profiles"].get(profile_key, {})


def apply_car_acoustics(
    audio: np.ndarray,
    sr: int,
    profile: Optional[Dict] = None,
) -> np.ndarray:
    """
    Apply car stereo acoustics simulation.
    
    Args:
        audio: Input audio
        sr: Sample rate
        profile: Device profile
        
    Returns:
        Processed audio optimized for car playback
    """
    if audio.ndim == 1:
        audio = np.stack([audio, audio], axis=1)
    
    # Car acoustics characteristics:
    # - Reduced high frequencies (wind noise, road noise)
    # - Enhanced bass (car cabin resonance)
    # - Slight reverb (cabin reflections)
    
    from scipy import signal
    
    # High-frequency rolloff (simulate road noise masking)
    # Apply gentle low-pass filter
    nyquist = sr / 2.0
    cutoff = 12000.0  # Rolloff above 12kHz
    b, a = signal.butter(4, cutoff / nyquist, 'low')
    
    processed = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        processed[:, ch] = signal.filtfilt(b, a, audio[:, ch])
    
    # Enhance bass (cabin resonance around 60-80 Hz)
    # Apply gentle boost
    bass_freq = 70.0
    q = 2.0
    gain_db = 3.0
    
    from dsp.eq import apply_parametric_eq
    processed = apply_parametric_eq(
        processed,
        sr,
        [(bass_freq, gain_db, q)],
    )
    
    # Add slight reverb (cabin reflections)
    # Simplified: add delayed, attenuated copy
    delay_samples = int(0.03 * sr)  # 30ms delay
    reverb_gain = 0.15
    
    reverb = np.zeros_like(processed)
    for ch in range(processed.shape[1]):
        delayed = np.pad(processed[:, ch], (delay_samples, 0), mode='constant')[:len(processed)]
        reverb[:, ch] = processed[:, ch] + delayed * reverb_gain
    
    # Normalize
    max_val = np.max(np.abs(reverb))
    if max_val > 1.0:
        reverb = reverb / max_val
    
    return reverb.astype(np.float32)


def apply_phone_acoustics(
    audio: np.ndarray,
    sr: int,
    profile: Optional[Dict] = None,
) -> np.ndarray:
    """
    Apply phone speaker acoustics simulation.
    
    Args:
        audio: Input audio
        sr: Sample rate
        profile: Device profile
        
    Returns:
        Processed audio optimized for phone playback
    """
    if audio.ndim == 1:
        audio = np.stack([audio, audio], axis=1)
    
    # Phone acoustics characteristics:
    # - Limited frequency response (typically 300Hz - 15kHz)
    # - Reduced bass (small speakers)
    # - Enhanced midrange (voice clarity)
    
    from scipy import signal
    
    # Band-pass filter (phone frequency response)
    low_cutoff = 300.0
    high_cutoff = 15000.0
    nyquist = sr / 2.0
    
    b, a = signal.butter(4, [low_cutoff / nyquist, high_cutoff / nyquist], 'band')
    
    processed = np.zeros_like(audio, dtype=np.float32)
    for ch in range(audio.shape[1]):
        processed[:, ch] = signal.filtfilt(b, a, audio[:, ch])
    
    # Enhance midrange (1-4kHz for voice clarity)
    from dsp.eq import apply_parametric_eq
    processed = apply_parametric_eq(
        processed,
        sr,
        [
            (1000.0, 2.0, 2.0),  # 1kHz boost
            (2500.0, 2.0, 2.0),  # 2.5kHz boost
        ],
    )
    
    # Reduce bass (phone speakers can't reproduce low frequencies well)
    processed = apply_parametric_eq(
        processed,
        sr,
        [
            (100.0, -6.0, 1.0),  # Reduce below 100Hz
            (200.0, -3.0, 1.0),  # Reduce below 200Hz
        ],
    )
    
    return processed.astype(np.float32)


def render_stereo(
    audio: np.ndarray,
    sr: int,
    profile: Optional[Dict] = None,
) -> np.ndarray:
    """
    Render for stereo playback.
    
    Args:
        audio: Input audio
        sr: Sample rate
        profile: Device profile
        
    Returns:
        Stereo audio
    """
    if audio.ndim == 1:
        # Convert mono to stereo
        audio = np.stack([audio, audio], axis=1)
    
    # Apply profile-based processing
    if profile:
        # Apply EQ curve if specified
        # (simplified - would use actual EQ settings from profile)
        pass
    
    return audio.astype(np.float32)


def render_binaural(
    audio: np.ndarray,
    sr: int,
    azimuth_deg: float = 0.0,
    elevation_deg: float = 0.0,
    distance: float = 1.0,
    profile: Optional[Dict] = None,
) -> np.ndarray:
    """
    Render for binaural playback (headphones).
    
    Args:
        audio: Input audio
        sr: Sample rate
        azimuth_deg: Azimuth angle (-180 to 180, 0 = front)
        elevation_deg: Elevation angle (-90 to 90, 0 = horizontal)
        distance: Distance factor
        profile: Device profile
        
    Returns:
        Binaural stereo audio
    """
    # Use HRTF spatialization
    binaural = apply_hrtf_stereo(
        audio,
        sr,
        azimuth_deg=azimuth_deg,
        elevation_deg=elevation_deg,
        distance=distance,
    )
    
    return binaural.astype(np.float32)


def render_ambisonic(
    audio: np.ndarray,
    sr: int,
    azimuth: float = 0.0,
    elevation: float = 0.0,
    distance: float = 1.0,
    order: int = 1,
    profile: Optional[Dict] = None,
) -> np.ndarray:
    """
    Render for ambisonic playback.
    
    Args:
        audio: Input audio
        sr: Sample rate
        azimuth: Azimuth angle in radians
        elevation: Elevation angle in radians
        distance: Distance factor
        order: Ambisonic order (1 = first-order)
        profile: Device profile
        
    Returns:
        Ambisonic audio [W, X, Y, Z, ...]
    """
    if order == 1:
        ambisonic = encode_first_order(
            audio,
            azimuth=azimuth,
            elevation=elevation,
            distance=distance,
        )
    else:
        # Higher-order ambisonics (placeholder)
        # Would use higher-order encoding
        ambisonic = encode_first_order(
            audio,
            azimuth=azimuth,
            elevation=elevation,
            distance=distance,
        )
    
    return ambisonic.astype(np.float32)


def render_for_target(
    audio: np.ndarray,
    sr: int,
    render_target: str,
    **kwargs,
) -> np.ndarray:
    """
    Render audio for specific target.
    
    Args:
        audio: Input audio
        sr: Sample rate
        render_target: One of ["stereo", "binaural", "ambisonic", "car", "phone"]
        **kwargs: Additional parameters (azimuth, elevation, etc.)
        
    Returns:
        Processed audio for target
    """
    profile = get_profile_for_target(render_target)
    
    if render_target == "stereo":
        return render_stereo(audio, sr, profile)
    elif render_target == "binaural":
        azimuth = kwargs.get("azimuth_deg", 0.0)
        elevation = kwargs.get("elevation_deg", 0.0)
        distance = kwargs.get("distance", 1.0)
        return render_binaural(audio, sr, azimuth, elevation, distance, profile)
    elif render_target == "ambisonic":
        azimuth = kwargs.get("azimuth", 0.0)
        elevation = kwargs.get("elevation", 0.0)
        distance = kwargs.get("distance", 1.0)
        order = kwargs.get("order", 1)
        return render_ambisonic(audio, sr, azimuth, elevation, distance, order, profile)
    elif render_target == "car":
        return apply_car_acoustics(audio, sr, profile)
    elif render_target == "phone":
        return apply_phone_acoustics(audio, sr, profile)
    else:
        # Default to stereo
        return render_stereo(audio, sr, profile)


def multi_render(
    audio: np.ndarray,
    sr: int,
    render_targets: List[str],
    **kwargs,
) -> Dict[str, np.ndarray]:
    """
    Render audio for multiple targets.
    
    Args:
        audio: Input audio
        sr: Sample rate
        render_targets: List of render targets
        **kwargs: Additional parameters
        
    Returns:
        Dictionary mapping target -> processed audio
    """
    renders = {}
    
    for target in render_targets:
        if target in RENDER_TARGETS:
            renders[target] = render_for_target(audio, sr, target, **kwargs)
    
    return renders


class MetaOptimizer:
    """
    Meta-optimizer for choosing compromise or generating separate versions.
    """
    
    def __init__(self, strategy: str = "compromise"):
        """
        Args:
            strategy: "compromise" (single optimized version) or "separate" (per target)
        """
        self.strategy = strategy
    
    def optimize(
        self,
        audio: np.ndarray,
        sr: int,
        render_targets: List[str],
        weights: Optional[Dict[str, float]] = None,
    ) -> Dict[str, np.ndarray]:
        """
        Optimize for multiple targets.
        
        Args:
            audio: Input audio
            sr: Sample rate
            render_targets: List of render targets
            weights: Optional weights for each target
            
        Returns:
            Dictionary mapping target -> optimized audio
        """
        if weights is None:
            weights = {target: 1.0 / len(render_targets) for target in render_targets}
        
        if self.strategy == "compromise":
            # Generate single optimized version that works for all targets
            # Weighted average of target-specific processing
            processed = audio.copy()
            
            for target in render_targets:
                target_audio = render_for_target(audio, sr, target)
                weight = weights.get(target, 1.0 / len(render_targets))
                
                # Blend
                processed = (1.0 - weight) * processed + weight * target_audio
            
            # Return same version for all targets
            return {target: processed for target in render_targets}
        
        else:  # separate
            # Generate separate optimized version for each target
            return multi_render(audio, sr, render_targets)


def optimize_for_all_targets(
    audio: np.ndarray,
    sr: int,
    strategy: str = "separate",
    weights: Optional[Dict[str, float]] = None,
) -> Dict[str, np.ndarray]:
    """
    Optimize audio for all render targets.
    
    Args:
        audio: Input audio
        sr: Sample rate
        strategy: "compromise" or "separate"
        weights: Optional weights for each target
        
    Returns:
        Dictionary mapping target -> optimized audio
    """
    optimizer = MetaOptimizer(strategy=strategy)
    return optimizer.optimize(audio, sr, RENDER_TARGETS, weights)

