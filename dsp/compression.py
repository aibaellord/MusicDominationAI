"""
Audio Compression
Multi-band compression, adaptive compression, and dynamic range control
"""

import numpy as np
from scipy import signal
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class Compressor:
    """
    Audio compressor with configurable attack, release, ratio, and threshold.
    """
    
    def __init__(
        self,
        threshold: float = -12.0,
        ratio: float = 4.0,
        attack: float = 0.003,
        release: float = 0.1,
        makeup_gain: float = 0.0,
        knee: float = 2.0
    ):
        self.threshold = threshold
        self.ratio = ratio
        self.attack = attack
        self.release = release
        self.makeup_gain = makeup_gain
        self.knee = knee
    
    def process(self, audio: np.ndarray, sr: int) -> np.ndarray:
        """
        Apply compression to audio.
        
        Args:
            audio: Audio array
            sr: Sample rate
            
        Returns:
            Compressed audio
        """
        # Convert threshold to linear
        threshold_linear = 10 ** (self.threshold / 20.0)
        
        # Envelope follower
        attack_coeff = np.exp(-1.0 / (self.attack * sr))
        release_coeff = np.exp(-1.0 / (self.release * sr))
        
        envelope = np.zeros_like(audio)
        envelope[0] = abs(audio[0])
        
        for i in range(1, len(audio)):
            input_level = abs(audio[i])
            if input_level > envelope[i-1]:
                envelope[i] = input_level + (envelope[i-1] - input_level) * attack_coeff
            else:
                envelope[i] = input_level + (envelope[i-1] - input_level) * release_coeff
        
        # Compression curve with soft knee
        gain_reduction = np.ones_like(envelope)
        
        for i in range(len(envelope)):
            if envelope[i] > threshold_linear:
                # Calculate compression
                over_threshold = envelope[i] - threshold_linear
                
                # Soft knee
                if self.knee > 0:
                    knee_start = threshold_linear * (1.0 - self.knee / 20.0)
                    if envelope[i] < knee_start + threshold_linear:
                        # In knee region
                        knee_ratio = (envelope[i] - knee_start) / (threshold_linear * self.knee / 10.0)
                        knee_ratio = np.clip(knee_ratio, 0.0, 1.0)
                        effective_ratio = 1.0 + (self.ratio - 1.0) * knee_ratio
                    else:
                        effective_ratio = self.ratio
                else:
                    effective_ratio = self.ratio
                
                # Calculate gain reduction
                compressed_level = threshold_linear + over_threshold / effective_ratio
                gain_reduction[i] = compressed_level / (envelope[i] + 1e-10)
            else:
                gain_reduction[i] = 1.0
        
        # Apply gain reduction
        compressed = audio * gain_reduction
        
        # Apply makeup gain
        if self.makeup_gain > 0:
            compressed = compressed * (10 ** (self.makeup_gain / 20.0))
        
        return compressed

class MultiBandCompressor:
    """
    Multi-band compressor with configurable crossover frequencies.
    """
    
    def __init__(
        self,
        crossover_freqs: list = [200, 2000, 8000],
        sr: int = 48000,
        **compressor_params
    ):
        self.crossover_freqs = crossover_freqs
        self.sr = sr
        self.compressors = [Compressor(**compressor_params) for _ in range(len(crossover_freqs) + 1)]
    
    def process(self, audio: np.ndarray) -> np.ndarray:
        """
        Apply multi-band compression.
        
        Args:
            audio: Audio array
            
        Returns:
            Compressed audio
        """
        # Split into bands using Butterworth filters
        bands = []
        prev_freq = 0
        
        for i, freq in enumerate(self.crossover_freqs):
            # Low-pass for this band
            sos = signal.butter(4, freq / (self.sr / 2), btype='low', output='sos')
            low_band = signal.sosfilt(sos, audio)
            
            # High-pass for next band
            if i > 0:
                sos_high = signal.butter(4, prev_freq / (self.sr / 2), btype='high', output='sos')
                band = signal.sosfilt(sos_high, low_band)
            else:
                band = low_band
            
            # Compress band
            compressed_band = self.compressors[i].process(band, self.sr)
            bands.append(compressed_band)
            prev_freq = freq
        
        # Final high band
        if len(self.crossover_freqs) > 0:
            sos_high = signal.butter(4, self.crossover_freqs[-1] / (self.sr / 2), btype='high', output='sos')
            high_band = signal.sosfilt(sos_high, audio)
        else:
            high_band = audio
        
        compressed_high = self.compressors[-1].process(high_band, self.sr)
        bands.append(compressed_high)
        
        # Sum bands
        output = np.sum(bands, axis=0)
        
        # Normalize to prevent overs
        peak = np.max(np.abs(output))
        if peak > 1.0:
            output = output / peak
        
        return output

def compress_multiband(
    audio: np.ndarray,
    sr: int,
    bands: list = [(20.0, 200.0), (200.0, 5000.0), (5000.0, 20000.0)],
    ratios: list = [4.0, 3.0, 2.0],
    thresholds: list = [-12.0, -15.0, -18.0],
    attack: float = 0.003,
    release: float = 0.1,
) -> np.ndarray:
    """
    Multi-band compression with configurable bands.
    
    Args:
        audio: Input audio
        sr: Sample rate
        bands: List of (low_freq, high_freq) tuples
        ratios: Compression ratios per band
        thresholds: Thresholds per band (dB)
        attack: Attack time (seconds)
        release: Release time (seconds)
        
    Returns:
        Compressed audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    from scipy import signal
    
    # Split into bands
    band_audio = []
    for low_freq, high_freq in bands:
        # Band-pass filter
        sos = signal.butter(4, [low_freq / (sr / 2.0), high_freq / (sr / 2.0)], btype='band', output='sos')
        band = signal.sosfilt(sos, mono)
        band_audio.append(band)
    
    # Compress each band
    compressed_bands = []
    for i, (band, ratio, threshold) in enumerate(zip(band_audio, ratios, thresholds)):
        compressor = Compressor(
            threshold=threshold,
            ratio=ratio,
            attack=attack,
            release=release,
        )
        compressed = compressor.process(band, sr)
        compressed_bands.append(compressed)
    
    # Sum bands
    output = np.sum(compressed_bands, axis=0)
    
    # Normalize
    peak = np.max(np.abs(output))
    if peak > 1.0:
        output = output / peak
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        output = np.stack([output] * audio.shape[1], axis=1)
    
    return output.astype(np.float32)


def adaptive_compress(
    audio: np.ndarray,
    sr: int,
    config: Dict[str, Any]
) -> np.ndarray:
    """
    Apply adaptive compression based on configuration.
    
    Args:
        audio: Audio array
        sr: Sample rate
        config: Configuration dictionary with compression parameters
        
    Returns:
        Compressed audio
    """
    ratio = config.get("comp_ratio", 4.0)
    threshold = config.get("comp_threshold", -12.0)
    attack = config.get("comp_attack", 0.003)
    release = config.get("comp_release", 0.1)
    
    if config.get("multiband", False):
        crossover_freqs = config.get("crossover_freqs", [200, 2000, 8000])
        compressor = MultiBandCompressor(
            crossover_freqs=crossover_freqs,
            sr=sr,
            threshold=threshold,
            ratio=ratio,
            attack=attack,
            release=release
        )
        return compressor.process(audio)
    else:
        compressor = Compressor(
            threshold=threshold,
            ratio=ratio,
            attack=attack,
            release=release
        )
        return compressor.process(audio, sr)

