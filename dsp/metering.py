"""
Advanced Metering
K-meter, VU meters, phase correlation, spectral balance, dynamic range.
"""

from __future__ import annotations

from typing import Optional, Tuple, Dict, Any
import numpy as np
import librosa

from dsp.psychoacoustics import lufs_integrated, lufs_momentary, lufs_short_term


def k_meter(
    audio: np.ndarray,
    sr: int,
    window_ms: float = 400.0,
) -> Dict[str, float]:
    """
    K-metering (K-12, K-14, K-20) for broadcast/streaming compliance.
    
    Returns:
        Dict with K-12, K-14, K-20 readings
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute momentary LUFS
    momentary = lufs_momentary(mono, sr)
    
    if momentary is None:
        return {"k12": 0.0, "k14": 0.0, "k20": 0.0}
    
    # K-meter readings (relative to reference)
    k12 = momentary + 12.0  # K-12 reading
    k14 = momentary + 14.0  # K-14 reading
    k20 = momentary + 20.0  # K-20 reading
    
    return {
        "k12": float(k12),
        "k14": float(k14),
        "k20": float(k20),
        "momentary_lufs": float(momentary),
    }


def vu_meter(
    audio: np.ndarray,
    sr: int,
    integration_time: float = 0.3,
) -> float:
    """
    VU meter reading (average level over integration time).
    
    Returns:
        VU reading in dB
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Integration window
    window_samples = int(integration_time * sr)
    num_windows = len(mono) // window_samples
    
    if num_windows == 0:
        rms = np.sqrt(np.mean(mono ** 2))
    else:
        rms_values = []
        for i in range(num_windows):
            start = i * window_samples
            end = start + window_samples
            segment = mono[start:end]
            rms = np.sqrt(np.mean(segment ** 2))
            rms_values.append(rms)
        rms = np.mean(rms_values)
    
    # VU reference: 0 VU = +4 dBu = 1.228V RMS
    # For digital: 0 VU ≈ -18 dBFS (varies by standard)
    vu_db = 20.0 * np.log10(rms + 1e-10) + 18.0  # Offset to match VU scale
    
    return float(vu_db)


def phase_correlation(
    audio: np.ndarray,
    sr: int,
    window_ms: float = 100.0,
) -> np.ndarray:
    """
    Phase correlation meter (stereo correlation).
    
    Returns:
        Correlation values per window (-1 to 1, 1 = mono, 0 = uncorrelated, -1 = out of phase)
    """
    if audio.ndim < 2 or audio.shape[1] < 2:
        # Mono or insufficient channels
        return np.array([1.0], dtype=np.float32)
    
    left = audio[:, 0]
    right = audio[:, 1]
    
    window_samples = int(window_ms * sr / 1000.0)
    num_windows = len(left) // window_samples
    
    correlations = []
    
    for i in range(num_windows):
        start = i * window_samples
        end = start + window_samples
        left_seg = left[start:end]
        right_seg = right[start:end]
        
        # Normalize
        left_norm = left_seg - np.mean(left_seg)
        right_norm = right_seg - np.mean(right_seg)
        
        # Compute correlation
        if np.std(left_norm) > 0 and np.std(right_norm) > 0:
            corr = np.corrcoef(left_norm, right_norm)[0, 1]
            correlations.append(float(corr))
        else:
            correlations.append(1.0)  # Default to mono
    
    return np.array(correlations, dtype=np.float32)


def spectral_balance(
    audio: np.ndarray,
    sr: int,
    bands: list = [(20.0, 200.0), (200.0, 2000.0), (2000.0, 8000.0), (8000.0, 20000.0)],
) -> Dict[str, float]:
    """
    Spectral balance analysis across frequency bands.
    
    Returns:
        Dict with energy per band (dB)
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute spectrum
    fft = np.fft.rfft(mono)
    freqs = np.fft.rfftfreq(len(mono), 1.0 / sr)
    magnitude = np.abs(fft)
    
    # Compute energy per band
    band_energies = {}
    
    for i, (low_freq, high_freq) in enumerate(bands):
        mask = (freqs >= low_freq) & (freqs < high_freq)
        energy = np.sum(magnitude[mask] ** 2)
        energy_db = 10.0 * np.log10(energy + 1e-10)
        band_energies[f"band_{i}_{int(low_freq)}-{int(high_freq)}hz"] = float(energy_db)
    
    # Total energy
    total_energy = np.sum(magnitude ** 2)
    total_energy_db = 10.0 * np.log10(total_energy + 1e-10)
    band_energies["total"] = float(total_energy_db)
    
    return band_energies


def dynamic_range(
    audio: np.ndarray,
    sr: int,
    window_ms: float = 100.0,
) -> Dict[str, float]:
    """
    Dynamic range measurement.
    
    Returns:
        Dict with peak, RMS, and dynamic range
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Peak level
    peak = np.max(np.abs(mono))
    peak_db = 20.0 * np.log10(peak + 1e-10)
    
    # RMS level
    rms = np.sqrt(np.mean(mono ** 2))
    rms_db = 20.0 * np.log10(rms + 1e-10)
    
    # Dynamic range (peak - RMS)
    dynamic_range_db = peak_db - rms_db
    
    # Windowed analysis
    window_samples = int(window_ms * sr / 1000.0)
    num_windows = len(mono) // window_samples
    
    if num_windows > 0:
        window_peaks = []
        window_rms = []
        
        for i in range(num_windows):
            start = i * window_samples
            end = start + window_samples
            segment = mono[start:end]
            window_peaks.append(np.max(np.abs(segment)))
            window_rms.append(np.sqrt(np.mean(segment ** 2)))
        
        avg_peak = np.mean(window_peaks)
        avg_rms = np.mean(window_rms)
        avg_peak_db = 20.0 * np.log10(avg_peak + 1e-10)
        avg_rms_db = 20.0 * np.log10(avg_rms + 1e-10)
        avg_dynamic_range_db = avg_peak_db - avg_rms_db
    else:
        avg_peak_db = peak_db
        avg_rms_db = rms_db
        avg_dynamic_range_db = dynamic_range_db
    
    return {
        "peak_db": float(peak_db),
        "rms_db": float(rms_db),
        "dynamic_range_db": float(dynamic_range_db),
        "avg_peak_db": float(avg_peak_db),
        "avg_rms_db": float(avg_rms_db),
        "avg_dynamic_range_db": float(avg_dynamic_range_db),
    }


def harmonic_analyzer(
    audio: np.ndarray,
    sr: int,
) -> Dict[str, Any]:
    """
    Harmonic content analysis.
    
    Returns:
        Dict with harmonic content information
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Detect fundamental frequency
    f0, voiced_flag, voiced_probs = librosa.pyin(
        mono,
        fmin=80.0,
        fmax=1000.0,
        frame_length=2048,
        hop_length=512,
    )
    
    # Compute spectrum
    fft = np.fft.rfft(mono)
    freqs = np.fft.rfftfreq(len(mono), 1.0 / sr)
    magnitude = np.abs(fft)
    
    # Find harmonics
    avg_f0 = np.nanmean(f0[f0 > 0])
    
    if np.isnan(avg_f0) or avg_f0 <= 0:
        return {
            "fundamental_hz": 0.0,
            "harmonic_energy": 0.0,
            "harmonic_ratio": 0.0,
        }
    
    # Find harmonic peaks
    harmonic_freqs = [avg_f0 * n for n in range(1, 11)]  # Up to 10th harmonic
    harmonic_energies = []
    
    for hf in harmonic_freqs:
        if hf < sr / 2:
            # Find nearest frequency bin
            idx = np.argmin(np.abs(freqs - hf))
            if idx < len(magnitude):
                harmonic_energies.append(magnitude[idx] ** 2)
    
    total_harmonic_energy = np.sum(harmonic_energies)
    total_energy = np.sum(magnitude ** 2)
    harmonic_ratio = total_harmonic_energy / (total_energy + 1e-10)
    
    return {
        "fundamental_hz": float(avg_f0),
        "harmonic_energy": float(total_harmonic_energy),
        "harmonic_ratio": float(harmonic_ratio),
    }


def comprehensive_metering(
    audio: np.ndarray,
    sr: int,
) -> Dict[str, Any]:
    """
    Comprehensive metering suite.
    
    Returns:
        Dict with all meter readings
    """
    meters = {}
    
    # K-meter
    meters["k_meter"] = k_meter(audio, sr)
    
    # VU meter
    meters["vu"] = vu_meter(audio, sr)
    
    # Phase correlation
    if audio.ndim >= 2 and audio.shape[1] >= 2:
        corr = phase_correlation(audio, sr)
        meters["phase_correlation"] = {
            "mean": float(np.mean(corr)),
            "min": float(np.min(corr)),
            "max": float(np.max(corr)),
        }
    
    # Spectral balance
    meters["spectral_balance"] = spectral_balance(audio, sr)
    
    # Dynamic range
    meters["dynamic_range"] = dynamic_range(audio, sr)
    
    # Harmonic analysis
    meters["harmonics"] = harmonic_analyzer(audio, sr)
    
    # LUFS
    meters["lufs"] = {
        "integrated": lufs_integrated(audio, sr),
        "momentary": lufs_momentary(audio, sr),
        "short_term": lufs_short_term(audio, sr),
    }
    
    # Peak and RMS
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    peak = np.max(np.abs(mono))
    rms = np.sqrt(np.mean(mono ** 2))
    
    meters["peak"] = {
        "linear": float(peak),
        "db": float(20.0 * np.log10(peak + 1e-10)),
    }
    meters["rms"] = {
        "linear": float(rms),
        "db": float(20.0 * np.log10(rms + 1e-10)),
    }
    
    return meters

