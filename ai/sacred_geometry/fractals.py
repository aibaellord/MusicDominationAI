"""
Fractal Patterns
Fractal EQ/reverb/delay patterns and motif scaffolding.
"""

from __future__ import annotations

from typing import List

import numpy as np


def fractal_sequence(base: float, ratio: float, count: int) -> List[float]:
    """
    Generate a self-similar sequence using multiplicative ratio.
    """
    seq = [base]
    v = base
    for _ in range(max(count - 1, 0)):
        v *= ratio
        seq.append(v)
    return seq


def fractal_grid(width: int, height: int, iterations: int = 50) -> np.ndarray:
    """
    Simple Mandelbrot-like fractal grid for visualization purposes.
    """
    x = np.linspace(-2.0, 1.0, width)
    y = np.linspace(-1.5, 1.5, height)
    C = x[None, :] + 1j * y[:, None]
    Z = np.zeros_like(C)
    M = np.full(C.shape, True, dtype=bool)
    for i in range(iterations):
        Z[M] = Z[M] * Z[M] + C[M]
        M[np.abs(Z) > 2.0] = False
    return (~M).astype(np.float32)


