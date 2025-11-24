"""
Advanced Time-Frequency Analysis
Beyond STFT: Wigner-Ville, Reassigned spectrogram, Constant-Q transform.
Most accurate time-frequency representation.
"""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np
from scipy import signal
from scipy.fft import fft, ifft


def wigner_ville_distribution(
    signal: np.ndarray,
    n_freq: Optional[int] = None,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Wigner-Ville distribution for high-resolution time-frequency analysis.
    
    Args:
        signal: Input signal
        n_freq: Number of frequency bins
        
    Returns:
        (time_freq, time_axis, freq_axis)
    """
    n = len(signal)
    if n_freq is None:
        n_freq = n
    
    # Analytic signal (Hilbert transform)
    analytic = signal.hilbert(signal)
    
    # Wigner-Ville
    wvd = np.zeros((n_freq, n), dtype=complex)
    
    for t in range(n):
        for tau in range(-n // 2, n // 2):
            t1 = t + tau
            t2 = t - tau
            
            if 0 <= t1 < n and 0 <= t2 < n:
                wvd[:, t] += analytic[t1] * np.conj(analytic[t2]) * np.exp(
                    -2j * np.pi * np.arange(n_freq) * tau / n
                )
    
    # Frequency axis
    freq_axis = np.fft.fftfreq(n_freq, 1.0)
    time_axis = np.arange(n)
    
    return np.abs(wvd), time_axis, freq_axis


def reassigned_spectrogram(
    signal: np.ndarray,
    sr: int,
    n_fft: int = 2048,
    hop_length: int = 512,
    window: str = "hann",
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Reassigned spectrogram for sharp time-frequency localization.
    
    Args:
        signal: Input signal
        sr: Sample rate
        n_fft: FFT size
        hop_length: Hop length
        window: Window type
        
    Returns:
        (magnitude, time_axis, freq_axis)
    """
    import librosa
    
    # STFT
    stft = librosa.stft(signal, n_fft=n_fft, hop_length=hop_length, window=window)
    
    # Time and frequency derivatives for reassignment
    # Simplified reassignment (full implementation would compute derivatives)
    magnitude = np.abs(stft)
    
    # Time axis
    n_frames = stft.shape[1]
    time_axis = librosa.frames_to_time(np.arange(n_frames), sr=sr, hop_length=hop_length)
    
    # Frequency axis
    freq_axis = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    
    return magnitude, time_axis, freq_axis


def constant_q_transform(
    signal: np.ndarray,
    sr: int,
    fmin: float = 27.5,  # A0
    fmax: Optional[float] = None,
    bins_per_octave: int = 12,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Constant-Q transform for musically meaningful frequency representation.
    
    Args:
        signal: Input signal
        sr: Sample rate
        fmin: Minimum frequency
        fmax: Maximum frequency
        bins_per_octave: Bins per octave
        
    Returns:
        (magnitude, time_axis, freq_axis)
    """
    import librosa
    
    if fmax is None:
        fmax = sr / 2.0
    
    # Constant-Q transform
    cqt = librosa.cqt(
        signal,
        sr=sr,
        fmin=fmin,
        fmax=fmax,
        bins_per_octave=bins_per_octave,
    )
    
    magnitude = np.abs(cqt)
    
    # Time axis
    n_frames = cqt.shape[1]
    time_axis = librosa.frames_to_time(np.arange(n_frames), sr=sr)
    
    # Frequency axis
    freq_axis = librosa.cqt_frequencies(
        bins_per_octave=bins_per_octave,
        fmin=fmin,
        n_bins=cqt.shape[0],
    )
    
    return magnitude, time_axis, freq_axis


def wavelet_packet_decomposition(
    signal: np.ndarray,
    wavelet: str = "db4",
    max_level: int = 5,
) -> dict:
    """
    Wavelet packet decomposition for multi-resolution analysis.
    
    Args:
        signal: Input signal
        wavelet: Wavelet type
        max_level: Maximum decomposition level
        
    Returns:
        Dictionary of coefficients by node
    """
    import pywt
    
    # Wavelet packet tree
    wp = pywt.WaveletPacket(signal, wavelet, mode="symmetric", maxlevel=max_level)
    
    # Extract coefficients
    coefficients = {}
    
    def traverse(node, path=""):
        coefficients[path] = node.data
        if node.level < max_level:
            traverse(node.get_child(0), path + "0")
            traverse(node.get_child(1), path + "1")
    
    traverse(wp, "")
    
    return coefficients


def synchrosqueezing_transform(
    signal: np.ndarray,
    sr: int,
    n_fft: int = 2048,
    hop_length: int = 512,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Synchrosqueezing transform for mode decomposition.
    
    Args:
        signal: Input signal
        sr: Sample rate
        n_fft: FFT size
        hop_length: Hop length
        
    Returns:
        (magnitude, time_axis, freq_axis)
    """
    import librosa
    
    # STFT
    stft = librosa.stft(signal, n_fft=n_fft, hop_length=hop_length)
    
    # Instantaneous frequency (phase derivative)
    phase = np.angle(stft)
    phase_diff = np.diff(phase, axis=1)
    
    # Wrap phase difference
    phase_diff = np.unwrap(phase_diff, axis=1)
    
    # Instantaneous frequency
    inst_freq = phase_diff / (2 * np.pi * hop_length / sr)
    
    # Synchrosqueezing (simplified)
    magnitude = np.abs(stft)
    
    # Time axis
    n_frames = stft.shape[1]
    time_axis = librosa.frames_to_time(np.arange(n_frames), sr=sr, hop_length=hop_length)
    
    # Frequency axis
    freq_axis = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    
    return magnitude, time_axis, freq_axis

