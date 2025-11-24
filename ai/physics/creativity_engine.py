"""
Creativity Physics Engine
Treats composition as energy transfer: potential energy = harmonic tension,
kinetic energy = rhythmic density. Enforces conservation laws for emotionally satisfying structure.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np


def compute_harmonic_tension(
    audio: np.ndarray,
    sr: int,
) -> np.ndarray:
    """
    Compute harmonic tension (potential energy) over time.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Tension values over time
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Extract chroma features (harmonic content)
    chroma = librosa.feature.chroma_stft(y=mono, sr=sr)
    
    # Compute tension as dissonance/consonance
    # Dissonant intervals create more tension
    dissonant_intervals = [1, 6, 11]  # Semitones (minor 2nd, tritone, minor 7th)
    
    tensions = []
    for t in range(chroma.shape[1]):
        chroma_frame = chroma[:, t]
        
        # Find active pitches
        active_pitches = np.where(chroma_frame > np.mean(chroma_frame))[0]
        
        # Compute interval tensions
        tension = 0.0
        for i, pitch1 in enumerate(active_pitches):
            for pitch2 in active_pitches[i+1:]:
                interval = abs(pitch1 - pitch2) % 12
                if interval in dissonant_intervals:
                    tension += chroma_frame[pitch1] * chroma_frame[pitch2] * 2.0
                else:
                    tension += chroma_frame[pitch1] * chroma_frame[pitch2] * 0.5
        
        tensions.append(tension)
    
    return np.array(tensions, dtype=np.float32)


def compute_rhythmic_density(
    audio: np.ndarray,
    sr: int,
) -> np.ndarray:
    """
    Compute rhythmic density (kinetic energy) over time.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Density values over time
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Extract onset strength
    onset_frames = librosa.onset.onset_strength(y=mono, sr=sr)
    
    # Compute density as onset rate
    window_size = int(0.5 * sr / 512)  # 0.5 second windows
    density = []
    
    for i in range(0, len(onset_frames), window_size):
        window = onset_frames[i:i+window_size]
        density.append(np.sum(window > np.mean(onset_frames)))
    
    # Interpolate to match audio length
    from scipy.interpolate import interp1d
    density_times = np.linspace(0, len(mono) / sr, len(density))
    audio_times = np.linspace(0, len(mono) / sr, len(mono))
    
    if len(density) > 1:
        interp_func = interp1d(density_times, density, kind='linear', fill_value='extrapolate')
        density_interp = interp_func(audio_times)
    else:
        density_interp = np.ones(len(mono)) * (density[0] if len(density) > 0 else 0.0)
    
    return density_interp.astype(np.float32)


def enforce_energy_conservation(
    tension: np.ndarray,
    density: np.ndarray,
    target_balance: float = 0.5,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Enforce energy conservation: adjust tension and density to maintain balance.
    
    Args:
        tension: Harmonic tension (potential energy)
        density: Rhythmic density (kinetic energy)
        target_balance: Target balance (0-1, 0.5 = equal)
        
    Returns:
        (adjusted_tension, adjusted_density)
    """
    # Normalize to [0, 1]
    tension_norm = (tension - np.min(tension)) / (np.max(tension) - np.min(tension) + 1e-12)
    density_norm = (density - np.min(density)) / (np.max(density) - np.min(density) + 1e-12)
    
    # Compute total energy
    total_energy = tension_norm + density_norm
    
    # Adjust to maintain balance
    target_tension = total_energy * target_balance
    target_density = total_energy * (1.0 - target_balance)
    
    # Compute adjustments
    tension_adjustment = target_tension - tension_norm
    density_adjustment = target_density - density_norm
    
    # Apply adjustments (smooth)
    from scipy import signal
    b, a = signal.butter(3, 0.1, 'low')
    tension_adjustment = signal.filtfilt(b, a, tension_adjustment)
    density_adjustment = signal.filtfilt(b, a, density_adjustment)
    
    adjusted_tension = tension_norm + tension_adjustment * 0.5
    adjusted_density = density_norm + density_adjustment * 0.5
    
    # Denormalize
    adjusted_tension = adjusted_tension * (np.max(tension) - np.min(tension)) + np.min(tension)
    adjusted_density = adjusted_density * (np.max(density) - np.min(density)) + np.min(density)
    
    return adjusted_tension.astype(np.float32), adjusted_density.astype(np.float32)


def apply_energy_balance(
    audio: np.ndarray,
    sr: int,
    target_balance: float = 0.5,
    strength: float = 0.5,
) -> np.ndarray:
    """
    Apply energy balance to audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        target_balance: Target tension/density balance
        strength: Adjustment strength
        
    Returns:
        Processed audio
    """
    if strength <= 0:
        return audio
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Compute energy components
    tension = compute_harmonic_tension(mono, sr)
    density = compute_rhythmic_density(mono, sr)
    
    # Enforce conservation
    adjusted_tension, adjusted_density = enforce_energy_conservation(
        tension, density, target_balance
    )
    
    # Create gain envelope based on energy balance
    # When tension is high, reduce gain slightly (release tension)
    # When density is high, boost gain slightly (add energy)
    
    gain_envelope = np.ones(len(mono), dtype=np.float32)
    
    # Interpolate energy to audio length
    from scipy.interpolate import interp1d
    energy_times = np.linspace(0, len(mono) / sr, len(tension))
    audio_times = np.linspace(0, len(mono) / sr, len(mono))
    
    if len(tension) > 1:
        interp_tension = interp1d(energy_times, adjusted_tension, kind='linear', fill_value='extrapolate')
        interp_density = interp1d(energy_times, adjusted_density, kind='linear', fill_value='extrapolate')
        
        tension_interp = interp_tension(audio_times)
        density_interp = interp_density(audio_times)
        
        # Normalize
        tension_norm = (tension_interp - np.min(tension_interp)) / (np.max(tension_interp) - np.min(tension_interp) + 1e-12)
        density_norm = (density_interp - np.min(density_interp)) / (np.max(density_interp) - np.min(density_interp) + 1e-12)
        
        # Apply gain adjustments
        # High tension → slight reduction (release)
        # High density → slight boost (add energy)
        gain_envelope = 1.0 + strength * (density_norm * 0.1 - tension_norm * 0.05)
    
    # Smooth envelope
    from scipy import signal
    b, a = signal.butter(3, 0.05, 'low')
    gain_envelope = signal.filtfilt(b, a, gain_envelope)
    
    # Apply gain
    processed = mono * gain_envelope
    
    # Normalize
    max_val = np.max(np.abs(processed))
    if max_val > 1.0:
        processed = processed / max_val
    
    if is_mono:
        return processed.astype(np.float32)
    else:
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = processed
        return out


def analyze_energy_balance(
    audio: np.ndarray,
    sr: int,
) -> Dict:
    """
    Analyze energy balance of composition.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Analysis dictionary
    """
    tension = compute_harmonic_tension(audio, sr)
    density = compute_rhythmic_density(audio, sr)
    
    # Compute statistics
    mean_tension = np.mean(tension)
    mean_density = np.mean(density)
    total_energy = mean_tension + mean_density
    
    # Balance ratio
    if total_energy > 0:
        balance = mean_tension / total_energy
    else:
        balance = 0.5
    
    # Conservation check
    energy_variance = np.var(tension + density)
    is_conserved = energy_variance < np.mean(tension + density) * 0.1
    
    return {
        "mean_tension": float(mean_tension),
        "mean_density": float(mean_density),
        "total_energy": float(total_energy),
        "balance": float(balance),
        "is_conserved": bool(is_conserved),
        "energy_variance": float(energy_variance),
        "recommendation": "balanced" if 0.4 <= balance <= 0.6 else "adjust_balance",
    }

