"""
Chaos Theory Signal Design
Nonlinear dynamics: Lorenz attractor, strange attractors for modulation.
Fractal dimension analysis, Lyapunov exponent for stability prediction.
"""

from __future__ import annotations

from typing import Optional, Tuple

import numpy as np
from scipy.integrate import odeint


def lorenz_attractor(
    n_samples: int,
    dt: float = 0.01,
    sigma: float = 10.0,
    rho: float = 28.0,
    beta: float = 8.0 / 3.0,
    seed: Optional[int] = None,
) -> np.ndarray:
    """
    Generate Lorenz attractor trajectory.
    
    Args:
        n_samples: Number of samples
        dt: Time step
        sigma: Lorenz parameter
        rho: Lorenz parameter
        beta: Lorenz parameter
        seed: Random seed
        
    Returns:
        [n_samples, 3] trajectory (x, y, z)
    """
    if seed is not None:
        np.random.seed(seed)
    
    def lorenz_ode(state, t):
        x, y, z = state
        dxdt = sigma * (y - x)
        dydt = x * (rho - z) - y
        dzdt = x * y - beta * z
        return [dxdt, dydt, dzdt]
    
    # Initial conditions
    initial_state = np.random.randn(3) * 0.1
    
    # Integrate
    t = np.arange(0, n_samples * dt, dt)
    trajectory = odeint(lorenz_ode, initial_state, t)
    
    return trajectory.astype(np.float32)


def compute_fractal_dimension(
    signal: np.ndarray,
    method: str = "box_counting",
) -> float:
    """
    Compute fractal dimension of signal.
    
    Args:
        signal: Input signal
        method: Method ("box_counting" or "correlation")
        
    Returns:
        Fractal dimension
    """
    if method == "box_counting":
        # Simplified box-counting
        signal_norm = (signal - np.min(signal)) / (np.max(signal) - np.min(signal) + 1e-12)
        
        # Count boxes at different scales
        scales = [2, 4, 8, 16, 32]
        counts = []
        
        for scale in scales:
            # Divide signal into boxes
            n_boxes = len(signal) // scale
            boxes = []
            for i in range(n_boxes):
                box = signal_norm[i * scale:(i + 1) * scale]
                if len(box) > 0 and np.max(box) - np.min(box) > 0.1:
                    boxes.append(i)
            counts.append(len(boxes))
        
        # Compute dimension from log-log plot
        if len(counts) > 1 and counts[0] > 0:
            log_scales = np.log(scales)
            log_counts = np.log([max(c, 1) for c in counts])
            
            # Linear fit
            dimension = -np.polyfit(log_scales, log_counts, 1)[0]
            return float(np.clip(dimension, 1.0, 2.0))
    
    return 1.5  # Default


def compute_lyapunov_exponent(
    signal: np.ndarray,
    embedding_dim: int = 3,
    delay: int = 1,
) -> float:
    """
    Compute Lyapunov exponent for stability prediction.
    
    Args:
        signal: Input signal
        embedding_dim: Embedding dimension
        delay: Time delay
        
    Returns:
        Lyapunov exponent
    """
    # Phase space reconstruction
    n_samples = len(signal) - (embedding_dim - 1) * delay
    if n_samples < 10:
        return 0.0
    
    # Create embedded vectors
    embedded = np.zeros((n_samples, embedding_dim))
    for i in range(n_samples):
        for j in range(embedding_dim):
            embedded[i, j] = signal[i + j * delay]
    
    # Compute divergence (simplified)
    distances = []
    for i in range(min(100, n_samples - 1)):
        # Find nearest neighbor
        diff = embedded[i+1:] - embedded[i]
        dist = np.linalg.norm(diff, axis=1)
        if len(dist) > 0:
            distances.append(np.min(dist))
    
    if len(distances) > 1:
        # Estimate exponent from divergence
        lyapunov = np.mean(np.log([max(d, 1e-12) for d in distances]))
        return float(lyapunov)
    
    return 0.0


def apply_chaos_modulation(
    audio: np.ndarray,
    sr: int,
    attractor_type: str = "lorenz",
    modulation_depth: float = 0.1,
) -> np.ndarray:
    """
    Apply chaos-based modulation to audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        attractor_type: Type of attractor
        modulation_depth: Modulation depth
        
    Returns:
        Modulated audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    n_samples = len(mono)
    
    # Generate attractor
    if attractor_type == "lorenz":
        trajectory = lorenz_attractor(n_samples, dt=1.0 / sr)
        # Use x component for modulation
        modulation = trajectory[:, 0]
    else:
        # Default: random walk
        modulation = np.cumsum(np.random.randn(n_samples) * 0.01)
    
    # Normalize modulation
    modulation = (modulation - np.mean(modulation)) / (np.std(modulation) + 1e-12)
    
    # Apply modulation
    processed = mono * (1.0 + modulation_depth * modulation)
    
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


def analyze_chaos_properties(
    audio: np.ndarray,
    sr: int,
) -> Dict:
    """
    Analyze chaos properties of audio.
    
    Args:
        audio: Input audio
        sr: Sample rate
        
    Returns:
        Chaos analysis dictionary
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute fractal dimension
    fractal_dim = compute_fractal_dimension(mono)
    
    # Compute Lyapunov exponent
    lyapunov = compute_lyapunov_exponent(mono)
    
    # Determine stability
    if lyapunov > 0.1:
        stability = "unstable"
    elif lyapunov > 0.0:
        stability = "marginally_stable"
    else:
        stability = "stable"
    
    return {
        "fractal_dimension": float(fractal_dim),
        "lyapunov_exponent": float(lyapunov),
        "stability": stability,
        "complexity": "high" if fractal_dim > 1.7 else "medium" if fractal_dim > 1.5 else "low",
    }

