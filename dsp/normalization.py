"""
Audio Normalization
Peak normalization, RMS normalization, and LUFS-based loudness normalization
"""

import numpy as np
from typing import Tuple, Optional
import logging

logger = logging.getLogger(__name__)

def peak_normalize(audio: np.ndarray, target_db: float = -0.1) -> np.ndarray:
    """
    Peak normalize audio to target dB level.
    
    Args:
        audio: Audio array
        target_db: Target peak level in dB (default -0.1 dB)
        
    Returns:
        Normalized audio array
    """
    if len(audio) == 0:
        return audio
    
    peak = np.max(np.abs(audio))
    if peak == 0:
        return audio
    
    target_linear = 10 ** (target_db / 20.0)
    gain = target_linear / peak
    
    return audio * gain

def rms_normalize(audio: np.ndarray, target_rms: float = 0.1) -> np.ndarray:
    """
    RMS normalize audio to target RMS level.
    
    Args:
        audio: Audio array
        target_rms: Target RMS level (default 0.1)
        
    Returns:
        Normalized audio array
    """
    if len(audio) == 0:
        return audio
    
    current_rms = np.sqrt(np.mean(audio ** 2))
    if current_rms == 0:
        return audio
    
    gain = target_rms / current_rms
    
    return audio * gain

def lufs_normalize(audio: np.ndarray, sr: int, target_lufs: float = -14.0) -> np.ndarray:
    """
    Normalize audio to target LUFS (Loudness Units relative to Full Scale).
    
    This is a simplified implementation. For production, use a proper
    LUFS measurement library like pyloudnorm.
    
    Args:
        audio: Audio array
        sr: Sample rate
        target_lufs: Target LUFS level (default -14.0)
        
    Returns:
        Normalized audio array
    """
    try:
        import pyloudnorm as pyln
        
        # Measure current loudness
        meter = pyln.Meter(sr)
        current_lufs = meter.integrated_loudness(audio)
        
        if current_lufs is None or np.isnan(current_lufs):
            logger.warning("Could not measure LUFS, using peak normalization")
            return peak_normalize(audio, target_db=-0.1)
        
        # Calculate gain
        gain_db = target_lufs - current_lufs
        gain_linear = 10 ** (gain_db / 20.0)
        
        return audio * gain_linear
    
    except ImportError:
        logger.warning("pyloudnorm not available, using RMS normalization")
        # Approximate: -14 LUFS ≈ RMS of 0.1
        target_rms = 10 ** ((target_lufs + 23) / 20.0)  # Rough conversion
        return rms_normalize(audio, target_rms=target_rms)

def adaptive_normalize(
    audio: np.ndarray,
    sr: int,
    method: str = "lufs",
    target: Optional[float] = None
) -> Tuple[np.ndarray, dict]:
    """
    Adaptive normalization that chooses method based on audio characteristics.
    
    Args:
        audio: Audio array
        sr: Sample rate
        method: Normalization method ("peak", "rms", "lufs", "adaptive")
        target: Target level (dB for peak, RMS for rms, LUFS for lufs)
        
    Returns:
        Tuple of (normalized_audio, metadata_dict)
    """
    if method == "adaptive":
        # Analyze audio to choose best method
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        crest_factor = peak / (rms + 1e-10)
        
        if crest_factor > 10:  # Very dynamic
            method = "peak"
            target = target or -0.1
        else:  # More consistent
            method = "lufs"
            target = target or -14.0
    
    if method == "peak":
        target = target or -0.1
        normalized = peak_normalize(audio, target_db=target)
    elif method == "rms":
        target = target or 0.1
        normalized = rms_normalize(audio, target_rms=target)
    elif method == "lufs":
        target = target or -14.0
        normalized = lufs_normalize(audio, sr, target_lufs=target)
    else:
        raise ValueError(f"Unknown normalization method: {method}")
    
    metadata = {
        "method": method,
        "target": target,
        "original_peak": float(np.max(np.abs(audio))),
        "normalized_peak": float(np.max(np.abs(normalized))),
        "gain_applied": float(np.max(np.abs(normalized)) / (np.max(np.abs(audio)) + 1e-10))
    }
    
    return normalized, metadata

