"""
Genre-Specific Processing Chains
Optimized processing chains for different music genres.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import numpy as np

from dsp.eq import apply_parametric_eq
from dsp.compression import compress_multiband
from dsp.saturation import adaptive_saturation
from dsp.limiter import limit_audio
from dsp.psychoacoustics import lufs_integrated
from dsp.deessing import adaptive_deess


def process_electronic_dance(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.7,
    target_lufs: float = -6.0,
) -> np.ndarray:
    """
    Electronic/Dance processing: sidechain compression, aggressive limiting, frequency-specific processing.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength (0.0-1.0)
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. Sub-bass enhancement (20-60Hz)
    eq_bands = [{
        "f0": 40.0,
        "q": 1.0,
        "gain_db": 3.0 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. Kick/bass sidechain (simplified: compress low-mids when kick hits)
    # In production, would use actual sidechain trigger
    processed = compress_multiband(
        processed, sr,
        bands=[(60.0, 200.0)],
        ratios=[4.0 + 2.0 * aggressiveness],
        thresholds=[-12.0 - 6.0 * aggressiveness],
    )
    
    # 3. High-frequency presence
    eq_bands = [{
        "f0": 10000.0,
        "q": 0.7,
        "gain_db": 2.0 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 4. Saturation for warmth
    processed = adaptive_saturation(processed, sr, saturation_type="tape", amount=0.3 * aggressiveness)
    
    # 5. Aggressive limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.1, lookahead_ms=5.0)
    
    # 6. Normalize to target LUFS
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_rock_metal(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.6,
    target_lufs: float = -10.0,
) -> np.ndarray:
    """
    Rock/Metal processing: guitar-specific chains, drum enhancement, vocal clarity.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. Guitar presence (2-4kHz)
    eq_bands = [{
        "f0": 3000.0,
        "q": 1.5,
        "gain_db": 2.5 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. Drum enhancement (kick and snare)
    eq_bands = [
        {"f0": 80.0, "q": 2.0, "gain_db": 2.0 * aggressiveness},  # Kick
        {"f0": 200.0, "q": 3.0, "gain_db": 1.5 * aggressiveness},  # Snare body
    ]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 3. Vocal clarity (de-essing)
    processed = adaptive_deess(processed, sr, aggressiveness=0.5 * aggressiveness)
    
    # 4. Multi-band compression for control
    processed = compress_multiband(
        processed, sr,
        bands=[(20.0, 200.0), (200.0, 5000.0), (5000.0, 20000.0)],
        ratios=[3.0, 2.5, 2.0],
        thresholds=[-10.0, -12.0, -15.0],
    )
    
    # 5. Saturation for character
    processed = adaptive_saturation(processed, sr, saturation_type="tube", amount=0.4 * aggressiveness)
    
    # 6. Limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.1)
    
    # 7. Normalize
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_hiphop_rap(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.7,
    target_lufs: float = -8.0,
) -> np.ndarray:
    """
    Hip-Hop/Rap processing: sub-bass enhancement, vocal presence, rhythmic processing.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. Sub-bass boost (20-50Hz)
    eq_bands = [{
        "f0": 35.0,
        "q": 1.2,
        "gain_db": 4.0 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. Vocal presence (1-5kHz)
    eq_bands = [{
        "f0": 2500.0,
        "q": 1.0,
        "gain_db": 3.0 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 3. De-essing for vocals
    processed = adaptive_deess(processed, sr, aggressiveness=0.6 * aggressiveness)
    
    # 4. Low-end compression
    processed = compress_multiband(
        processed, sr,
        bands=[(20.0, 150.0)],
        ratios=[4.0],
        thresholds=[-8.0 - 4.0 * aggressiveness],
    )
    
    # 5. Saturation for warmth
    processed = adaptive_saturation(processed, sr, saturation_type="transformer", amount=0.3 * aggressiveness)
    
    # 6. Aggressive limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.1, lookahead_ms=3.0)
    
    # 7. Normalize
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_jazz(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.3,
    target_lufs: float = -16.0,
) -> np.ndarray:
    """
    Jazz processing: dynamic range preservation, instrument separation.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength (lower for jazz)
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. Gentle EQ for clarity
    eq_bands = [
        {"f0": 5000.0, "q": 1.0, "gain_db": 1.0 * aggressiveness},
    ]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. Light compression (preserve dynamics)
    processed = compress_multiband(
        processed, sr,
        bands=[(20.0, 20000.0)],
        ratios=[1.5 + 0.5 * aggressiveness],
        thresholds=[-18.0],
    )
    
    # 3. Gentle saturation
    processed = adaptive_saturation(processed, sr, saturation_type="tube", amount=0.2 * aggressiveness)
    
    # 4. Soft limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.3, lookahead_ms=10.0)
    
    # 5. Normalize (preserve dynamics)
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_classical(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.1,
    target_lufs: float = -20.0,
) -> np.ndarray:
    """
    Classical processing: minimal processing, natural dynamics.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength (very low for classical)
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # Minimal processing: only gentle limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.5, lookahead_ms=20.0)
    
    # Normalize (preserve all dynamics)
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_pop(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.7,
    target_lufs: float = -9.0,
) -> np.ndarray:
    """
    Pop processing: radio-ready chains, vocal-forward mixing.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. Vocal clarity (2-4kHz)
    eq_bands = [{
        "f0": 3000.0,
        "q": 1.5,
        "gain_db": 3.0 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. De-essing
    processed = adaptive_deess(processed, sr, aggressiveness=0.7 * aggressiveness)
    
    # 3. Multi-band compression
    processed = compress_multiband(
        processed, sr,
        bands=[(20.0, 200.0), (200.0, 5000.0), (5000.0, 20000.0)],
        ratios=[3.5, 3.0, 2.5],
        thresholds=[-10.0, -12.0, -14.0],
    )
    
    # 4. Saturation
    processed = adaptive_saturation(processed, sr, saturation_type="tape", amount=0.4 * aggressiveness)
    
    # 5. Aggressive limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.1, lookahead_ms=5.0)
    
    # 6. Normalize
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_acoustic_folk(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.4,
    target_lufs: float = -14.0,
) -> np.ndarray:
    """
    Acoustic/Folk processing: warmth enhancement, natural reverb.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. Warmth enhancement (low-mids)
    eq_bands = [{
        "f0": 400.0,
        "q": 1.0,
        "gain_db": 2.0 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. Gentle compression
    processed = compress_multiband(
        processed, sr,
        bands=[(20.0, 20000.0)],
        ratios=[2.0],
        thresholds=[-15.0],
    )
    
    # 3. Tape saturation for warmth
    processed = adaptive_saturation(processed, sr, saturation_type="tape", amount=0.3 * aggressiveness)
    
    # 4. Soft limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.2, lookahead_ms=10.0)
    
    # 5. Normalize
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


def process_ambient_experimental(
    audio: np.ndarray,
    sr: int,
    aggressiveness: float = 0.5,
    target_lufs: float = -12.0,
) -> np.ndarray:
    """
    Ambient/Experimental processing: spatial processing, texture enhancement.
    
    Args:
        audio: Input audio
        sr: Sample rate
        aggressiveness: Processing strength
        target_lufs: Target loudness
        
    Returns:
        Processed audio
    """
    processed = audio.copy()
    
    # 1. High-frequency enhancement for texture
    eq_bands = [{
        "f0": 8000.0,
        "q": 0.7,
        "gain_db": 2.5 * aggressiveness,
    }]
    processed = apply_parametric_eq(processed, sr, eq_bands)
    
    # 2. Gentle compression
    processed = compress_multiband(
        processed, sr,
        bands=[(20.0, 20000.0)],
        ratios=[2.5],
        thresholds=[-12.0],
    )
    
    # 3. Saturation for character
    processed = adaptive_saturation(processed, sr, saturation_type="tube", amount=0.4 * aggressiveness)
    
    # 4. Soft limiting
    processed = limit_audio(processed, sr, ceiling_db=-0.2, lookahead_ms=10.0)
    
    # 5. Normalize
    current_lufs = lufs_integrated(processed, sr)
    if current_lufs is not None:
        gain_db = target_lufs - current_lufs
        gain_linear = 10.0 ** (gain_db / 20.0)
        processed = processed * gain_linear
    
    return processed.astype(np.float32)


GENRE_CHAINS = {
    "electronic": process_electronic_dance,
    "dance": process_electronic_dance,
    "edm": process_electronic_dance,
    "rock": process_rock_metal,
    "metal": process_rock_metal,
    "hiphop": process_hiphop_rap,
    "rap": process_hiphop_rap,
    "jazz": process_jazz,
    "classical": process_classical,
    "pop": process_pop,
    "acoustic": process_acoustic_folk,
    "folk": process_acoustic_folk,
    "ambient": process_ambient_experimental,
    "experimental": process_ambient_experimental,
}


def process_by_genre(
    audio: np.ndarray,
    sr: int,
    genre: str,
    aggressiveness: float = 0.6,
    target_lufs: Optional[float] = None,
) -> np.ndarray:
    """
    Process audio using genre-specific chain.
    
    Args:
        audio: Input audio
        sr: Sample rate
        genre: Genre name (e.g., "electronic", "rock", "jazz")
        aggressiveness: Processing strength (0.0-1.0)
        target_lufs: Target loudness (None = genre default)
        
    Returns:
        Processed audio
    """
    genre_lower = genre.lower()
    
    # Find matching chain
    chain_func = None
    for key, func in GENRE_CHAINS.items():
        if key in genre_lower:
            chain_func = func
            break
    
    if chain_func is None:
        # Default: pop processing
        chain_func = process_pop
    
    # Get default target LUFS if not provided
    if target_lufs is None:
        if genre_lower in ["classical", "jazz"]:
            target_lufs = -16.0
        elif genre_lower in ["electronic", "dance", "edm", "hiphop", "rap"]:
            target_lufs = -7.0
        else:
            target_lufs = -12.0
    
    return chain_func(audio, sr, aggressiveness=aggressiveness, target_lufs=target_lufs)

