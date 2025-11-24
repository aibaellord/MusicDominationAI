"""
Adaptive Resonance Mapping
Small-world graph theory on frequency bands for self-organizing resonance clusters.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components


def create_frequency_graph(
    n_bands: int = 32,
    connection_prob: float = 0.3,
) -> sparse.csr_matrix:
    """
    Create small-world graph for frequency bands.
    
    Args:
        n_bands: Number of frequency bands
        connection_prob: Connection probability
        
    Returns:
        Adjacency matrix
    """
    # Create small-world network (Watts-Strogatz model)
    # Start with ring lattice
    adj = np.zeros((n_bands, n_bands), dtype=np.float32)
    
    k = max(2, int(n_bands * connection_prob))  # Average degree
    
    for i in range(n_bands):
        for j in range(1, k // 2 + 1):
            adj[i, (i + j) % n_bands] = 1.0
            adj[(i + j) % n_bands, i] = 1.0
    
    # Rewire with probability
    rewire_prob = 0.1
    for i in range(n_bands):
        for j in range(1, k // 2 + 1):
            if np.random.random() < rewire_prob:
                # Remove edge
                adj[i, (i + j) % n_bands] = 0.0
                adj[(i + j) % n_bands, i] = 0.0
                
                # Add random edge
                new_j = np.random.randint(0, n_bands)
                if new_j != i:
                    adj[i, new_j] = 1.0
                    adj[new_j, i] = 1.0
    
    return sparse.csr_matrix(adj)


def find_resonance_clusters(
    frequency_magnitudes: np.ndarray,
    graph: sparse.csr_matrix,
) -> List[List[int]]:
    """
    Find resonance clusters using graph community detection.
    
    Args:
        frequency_magnitudes: Magnitude per frequency band
        graph: Frequency band graph
        
    Returns:
        List of cluster indices
    """
    # Weight graph by frequency magnitudes
    weighted_graph = graph.copy()
    for i in range(graph.shape[0]):
        for j in range(graph.shape[1]):
            if graph[i, j] > 0:
                # Weight by geometric mean of magnitudes
                weight = np.sqrt(frequency_magnitudes[i] * frequency_magnitudes[j])
                weighted_graph[i, j] = weight
    
    # Find connected components (simplified community detection)
    n_components, labels = connected_components(
        csgraph=weighted_graph,
        directed=False,
        return_labels=True,
    )
    
    # Group by cluster
    clusters = [[] for _ in range(n_components)]
    for i, label in enumerate(labels):
        clusters[label].append(i)
    
    return clusters


def apply_adaptive_resonance(
    audio: np.ndarray,
    sr: int,
    n_bands: int = 32,
) -> np.ndarray:
    """
    Apply adaptive resonance mapping.
    
    Args:
        audio: Input audio
        sr: Sample rate
        n_bands: Number of frequency bands
        
    Returns:
        Processed audio
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Compute spectrogram
    n_fft = 2048
    hop_length = 512
    S = librosa.stft(mono, n_fft=n_fft, hop_length=hop_length)
    magnitude = np.abs(S)
    
    # Create frequency graph
    graph = create_frequency_graph(n_bands=n_fft // 2)
    
    # Process each time frame
    processed_magnitude = magnitude.copy()
    
    for t in range(magnitude.shape[1]):
        freq_mags = magnitude[:, t]
        
        # Find resonance clusters
        clusters = find_resonance_clusters(freq_mags, graph)
        
        # Enhance clusters
        for cluster in clusters:
            if len(cluster) > 1:
                # Compute cluster energy
                cluster_energy = np.sum(freq_mags[cluster])
                
                # Boost cluster if significant
                if cluster_energy > np.mean(freq_mags) * 1.5:
                    boost = 1.2
                    for idx in cluster:
                        processed_magnitude[idx, t] *= boost
    
    # Reconstruct
    phase = np.angle(S)
    S_processed = processed_magnitude * np.exp(1j * phase)
    processed = librosa.istft(S_processed, hop_length=hop_length)
    
    # Match length
    if len(processed) < len(mono):
        processed = np.pad(processed, (0, len(mono) - len(processed)))
    elif len(processed) > len(mono):
        processed = processed[:len(mono)]
    
    if is_mono:
        return processed.astype(np.float32)
    else:
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = processed
        return out

