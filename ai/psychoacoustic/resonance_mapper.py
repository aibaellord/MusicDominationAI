"""
Psychoacoustic Resonance Mapping
Uses proven psychoacoustic models (Fletcher-Munson, Bark scale, critical bands)
to map listener archetypes to frequency sweet spots and optimize EQ/dynamics.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy import signal


# Fletcher-Munson equal-loudness contours (approximate, 40-80 phons)
# Frequency (Hz) -> relative sensitivity (dB offset from 1kHz reference)
FLETCHER_MUNSON_40PHON = {
    20: -50, 30: -40, 40: -30, 50: -25, 60: -20, 70: -18, 80: -16, 90: -14,
    100: -12, 200: -8, 300: -6, 400: -4, 500: -3, 600: -2, 700: -1.5,
    800: -1, 900: -0.5, 1000: 0, 1500: 1, 2000: 2, 3000: 3, 4000: 4,
    5000: 5, 6000: 4, 7000: 3, 8000: 2, 9000: 0, 10000: -2, 12000: -5,
    15000: -10, 20000: -20
}

FLETCHER_MUNSON_80PHON = {
    20: -30, 30: -20, 40: -15, 50: -12, 60: -10, 70: -8, 80: -7, 90: -6,
    100: -5, 200: -3, 300: -2, 400: -1.5, 500: -1, 600: -0.5, 700: 0,
    800: 0.5, 900: 0.5, 1000: 0, 1500: 0, 2000: 0, 3000: 0, 4000: 0,
    5000: 0, 6000: -1, 7000: -2, 8000: -3, 9000: -4, 10000: -5, 12000: -7,
    15000: -10, 20000: -15
}

# Bark scale critical bands (approximate center frequencies)
BARK_CENTERS = [
    50, 150, 250, 350, 450, 570, 700, 840, 1000, 1170, 1370, 1600, 1850,
    2150, 2500, 2900, 3400, 4000, 4800, 5800, 7000, 8500, 10500, 13500
]


def hz_to_bark(freq_hz: float) -> float:
    """Convert frequency in Hz to Bark scale."""
    return 13.0 * np.arctan(0.00076 * freq_hz) + 3.5 * np.arctan((freq_hz / 7500.0) ** 2)


def bark_to_hz(bark: float) -> float:
    """Convert Bark scale to frequency in Hz."""
    # Inverse approximation
    if bark < 2:
        return 20.0 + (bark - 0.5) * 50.0
    elif bark < 20:
        return 1960.0 * (bark + 0.53) / (26.28 - bark)
    else:
        return 52576.0 / (26.28 - bark) - 0.53


def get_critical_band(freq_hz: float) -> int:
    """Get critical band index for a given frequency."""
    bark = hz_to_bark(freq_hz)
    return int(np.clip(bark, 0, len(BARK_CENTERS) - 1))


# Listener archetypes based on population studies
LISTENER_ARCHETYPES = {
    "young_adult": {
        "age_range": (18, 30),
        "sweet_spots": [60, 200, 800, 2000, 5000, 10000],  # Enhanced bass, clarity
        "sensitivity_curve": "40phon",  # More sensitive to quiet sounds
        "preferred_loudness": -14.0,  # LUFS
    },
    "adult": {
        "age_range": (30, 50),
        "sweet_spots": [80, 250, 1000, 3000, 6000, 12000],
        "sensitivity_curve": "60phon",
        "preferred_loudness": -12.0,
    },
    "mature": {
        "age_range": (50, 70),
        "sweet_spots": [100, 300, 1200, 3500, 7000, 10000],  # Reduced high-end
        "sensitivity_curve": "80phon",
        "preferred_loudness": -10.0,
    },
    "professional": {
        "age_range": (25, 60),
        "sweet_spots": [40, 150, 500, 2000, 5000, 15000],  # Full range
        "sensitivity_curve": "flat",
        "preferred_loudness": -16.0,  # Reference level
    },
    "bass_lover": {
        "age_range": None,
        "sweet_spots": [30, 60, 100, 200, 500, 2000],
        "sensitivity_curve": "bass_boost",
        "preferred_loudness": -12.0,
    },
    "clarity_seeker": {
        "age_range": None,
        "sweet_spots": [200, 500, 1500, 3000, 6000, 10000],
        "sensitivity_curve": "mid_high_boost",
        "preferred_loudness": -14.0,
    }
}


def get_fletcher_munson_curve(phon_level: int = 60) -> Dict[float, float]:
    """Get Fletcher-Munson equal-loudness contour for given phon level."""
    if phon_level <= 50:
        return FLETCHER_MUNSON_40PHON
    else:
        return FLETCHER_MUNSON_80PHON


def compute_resonance_map(
    archetype: str = "professional",
    resonance_alignment_strength: float = 1.0,
    sr: int = 44100,
) -> np.ndarray:
    """
    Compute frequency response map for given archetype.
    
    Args:
        archetype: Listener archetype name
        resonance_alignment_strength: Strength of alignment (0-1)
        sr: Sample rate
        
    Returns:
        Frequency response curve (linear gain per frequency bin)
    """
    if archetype not in LISTENER_ARCHETYPES:
        archetype = "professional"
    
    config = LISTENER_ARCHETYPES[archetype]
    sweet_spots = config["sweet_spots"]
    sensitivity_curve = config["sensitivity_curve"]
    
    # Frequency bins
    n_fft = 2048
    freqs = np.fft.fftfreq(n_fft, 1.0 / sr)[:n_fft // 2]
    freqs = np.abs(freqs)
    
    # Start with flat response
    response = np.ones(len(freqs), dtype=np.float32)
    
    # Apply Fletcher-Munson sensitivity curve
    if sensitivity_curve == "40phon":
        fm_curve = FLETCHER_MUNSON_40PHON
    elif sensitivity_curve == "60phon":
        # Interpolate between 40 and 80
        fm_40 = FLETCHER_MUNSON_40PHON
        fm_80 = FLETCHER_MUNSON_80PHON
        fm_curve = {}
        for f in set(list(fm_40.keys()) + list(fm_80.keys())):
            v40 = fm_40.get(f, 0)
            v80 = fm_80.get(f, 0)
            fm_curve[f] = v40 + (v80 - v40) * 0.5
    elif sensitivity_curve == "80phon":
        fm_curve = FLETCHER_MUNSON_80PHON
    elif sensitivity_curve == "bass_boost":
        # Boost low frequencies
        fm_curve = {f: -5 if f < 200 else 0 for f in FLETCHER_MUNSON_40PHON.keys()}
    elif sensitivity_curve == "mid_high_boost":
        # Boost mid-high frequencies
        fm_curve = {f: 3 if 1000 < f < 8000 else 0 for f in FLETCHER_MUNSON_40PHON.keys()}
    else:  # flat
        fm_curve = {f: 0 for f in FLETCHER_MUNSON_40PHON.keys()}
    
    # Apply sensitivity curve
    for i, freq in enumerate(freqs):
        # Find nearest frequency in curve
        nearest_freq = min(fm_curve.keys(), key=lambda x: abs(x - freq))
        sensitivity_db = fm_curve[nearest_freq]
        # Convert to linear gain (invert: more sensitive = less gain needed)
        response[i] *= 10.0 ** (-sensitivity_db * resonance_alignment_strength / 20.0)
    
    # Boost sweet spots
    for sweet_spot in sweet_spots:
        # Find frequency bin closest to sweet spot
        idx = np.argmin(np.abs(freqs - sweet_spot))
        if idx < len(response):
            # Boost by 1-3 dB depending on strength
            boost_db = 2.0 * resonance_alignment_strength
            response[idx] *= 10.0 ** (boost_db / 20.0)
            
            # Apply gentle rolloff around sweet spot (Gaussian)
            bandwidth_hz = sweet_spot * 0.2  # 20% bandwidth
            for j in range(len(freqs)):
                if j != idx:
                    dist = abs(freqs[j] - sweet_spot)
                    if dist < bandwidth_hz * 2:
                        gain = np.exp(-0.5 * (dist / bandwidth_hz) ** 2)
                        boost = boost_db * gain * resonance_alignment_strength
                        response[j] *= 10.0 ** (boost / 20.0)
    
    return response


def apply_resonance_mapping(
    audio: np.ndarray,
    sr: int,
    archetype: str = "professional",
    resonance_alignment_strength: float = 1.0,
) -> np.ndarray:
    """
    Apply psychoacoustic resonance mapping to audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        archetype: Listener archetype
        resonance_alignment_strength: Strength of alignment (0-1)
        
    Returns:
        Processed audio with optimized frequency response
    """
    if resonance_alignment_strength <= 0:
        return audio
    
    import librosa
    
    if audio.ndim == 1:
        mono = audio
        is_mono = True
    else:
        mono = np.mean(audio, axis=1)
        is_mono = False
    
    # Compute resonance map
    resonance_map = compute_resonance_map(archetype, resonance_alignment_strength, sr)
    
    # Apply via EQ
    n_fft = 2048
    hop_length = 512
    S = librosa.stft(mono, n_fft=n_fft, hop_length=hop_length)
    magnitude = np.abs(S)
    phase = np.angle(S)
    
    # Apply resonance map to magnitude spectrum
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    for i, freq in enumerate(freqs):
        if i < len(resonance_map):
            magnitude[i, :] *= resonance_map[i]
    
    # Reconstruct
    S_processed = magnitude * np.exp(1j * phase)
    processed = librosa.istft(S_processed, hop_length=hop_length)
    
    # Match length
    if len(processed) < len(mono):
        processed = np.pad(processed, (0, len(mono) - len(processed)))
    elif len(processed) > len(mono):
        processed = processed[:len(mono)]
    
    if is_mono:
        return processed.astype(np.float32)
    else:
        # Apply to all channels
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = processed
        return out


def get_optimal_eq_settings(
    archetype: str = "professional",
    resonance_alignment_strength: float = 1.0,
) -> List[Dict]:
    """
    Get optimal EQ settings for given archetype.
    
    Returns:
        List of EQ band settings: [{"freq": Hz, "gain": dB, "q": Q}]
    """
    if archetype not in LISTENER_ARCHETYPES:
        archetype = "professional"
    
    config = LISTENER_ARCHETYPES[archetype]
    sweet_spots = config["sweet_spots"]
    
    eq_bands = []
    for sweet_spot in sweet_spots:
        # Boost sweet spots
        gain_db = 2.0 * resonance_alignment_strength
        eq_bands.append({
            "freq": sweet_spot,
            "gain": gain_db,
            "q": 2.0,  # Moderate Q
        })
    
    return eq_bands

