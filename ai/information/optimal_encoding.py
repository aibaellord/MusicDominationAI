"""
Information-Theoretic Compression
Shannon entropy, Kolmogorov complexity for optimal encoding.
Compress audio features while preserving perceptual quality.
Information bottleneck principle for feature selection.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy.stats import entropy


def compute_shannon_entropy(signal: np.ndarray, bins: int = 256) -> float:
    """
    Compute Shannon entropy of signal.
    
    Args:
        signal: Input signal
        bins: Number of bins for histogram
        
    Returns:
        Entropy in bits
    """
    # Normalize to [0, 1]
    signal_norm = (signal - np.min(signal)) / (np.max(signal) - np.min(signal) + 1e-12)
    
    # Compute histogram
    hist, _ = np.histogram(signal_norm, bins=bins, range=(0, 1))
    hist = hist / (np.sum(hist) + 1e-12)  # Normalize to probabilities
    
    # Compute entropy
    entropy_val = -np.sum(hist * np.log2(hist + 1e-12))
    return float(entropy_val)


def estimate_kolmogorov_complexity(
    signal: np.ndarray,
    method: str = "compression",
) -> float:
    """
    Estimate Kolmogorov complexity (simplified).
    
    Args:
        signal: Input signal
        method: Estimation method
        
    Returns:
        Estimated complexity
    """
    if method == "compression":
        # Use compression ratio as proxy
        try:
            import zlib
            signal_bytes = signal.tobytes()
            compressed = zlib.compress(signal_bytes)
            ratio = len(compressed) / len(signal_bytes)
            return float(ratio)
        except ImportError:
            # Fallback: use variance as proxy
            return float(np.var(signal))
    
    return float(np.var(signal))


def apply_information_bottleneck(
    features: Dict,
    target_bits: int = 64,
) -> Dict:
    """
    Apply information bottleneck principle for feature selection.
    
    Args:
        features: Feature dictionary
        target_bits: Target number of bits
        
    Returns:
        Selected features
    """
    # Compute entropy for each feature
    feature_entropies = {}
    
    for key, value in features.items():
        if isinstance(value, (int, float)):
            # Single value: low entropy
            feature_entropies[key] = 0.0
        elif isinstance(value, np.ndarray):
            # Array: compute entropy
            feature_entropies[key] = compute_shannon_entropy(value)
        elif isinstance(value, list):
            # List: convert to array
            arr = np.array(value)
            feature_entropies[key] = compute_shannon_entropy(arr)
        else:
            feature_entropies[key] = 0.0
    
    # Select features with highest entropy (most informative)
    sorted_features = sorted(
        feature_entropies.items(),
        key=lambda x: x[1],
        reverse=True,
    )
    
    # Select top features to reach target bits
    selected = {}
    total_bits = 0.0
    
    for key, entropy_val in sorted_features:
        if total_bits + entropy_val <= target_bits:
            selected[key] = features[key]
            total_bits += entropy_val
    
    return selected


def compress_features(
    features: Dict,
    compression_ratio: float = 0.5,
) -> Dict:
    """
    Compress features while preserving perceptual quality.
    
    Args:
        features: Feature dictionary
        compression_ratio: Compression ratio (0-1)
        
    Returns:
        Compressed features
    """
    compressed = {}
    
    for key, value in features.items():
        if isinstance(value, np.ndarray):
            # Downsample array
            n_samples = len(value)
            target_samples = int(n_samples * compression_ratio)
            
            if target_samples > 0:
                from scipy import signal
                compressed_value = signal.resample(value, target_samples)
                compressed[key] = compressed_value
            else:
                compressed[key] = value
        elif isinstance(value, list):
            # Downsample list
            n_samples = len(value)
            target_samples = int(n_samples * compression_ratio)
            if target_samples > 0:
                indices = np.linspace(0, n_samples - 1, target_samples, dtype=int)
                compressed[key] = [value[i] for i in indices]
            else:
                compressed[key] = value
        else:
            # Keep as-is
            compressed[key] = value
    
    return compressed


def optimal_encoding(
    audio_features: Dict,
    target_compression: float = 0.5,
    preserve_quality: bool = True,
) -> Tuple[Dict, float]:
    """
    Optimal encoding using information theory.
    
    Args:
        audio_features: Audio features
        target_compression: Target compression ratio
        preserve_quality: Whether to preserve perceptual quality
        
    Returns:
        (encoded_features, compression_ratio)
    """
    # Apply information bottleneck
    selected = apply_information_bottleneck(audio_features, target_bits=64)
    
    # Compress selected features
    compressed = compress_features(selected, compression_ratio=target_compression)
    
    # Compute actual compression ratio
    original_size = sum(
        len(v) if isinstance(v, (list, np.ndarray)) else 1
        for v in audio_features.values()
    )
    compressed_size = sum(
        len(v) if isinstance(v, (list, np.ndarray)) else 1
        for v in compressed.values()
    )
    
    if original_size > 0:
        actual_ratio = compressed_size / original_size
    else:
        actual_ratio = 1.0
    
    return compressed, actual_ratio

