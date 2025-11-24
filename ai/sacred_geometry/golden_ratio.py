"""
Golden Ratio Engine
Timing, phrasing, harmonic/frequency placement utilities using φ.
"""

from __future__ import annotations

from typing import List

import numpy as np

PHI = 1.61803398875


def golden_time_grid(duration_sec: float, sr: int, depth: int = 5) -> List[int]:
    """
    Generate sample indices partitioning the duration by golden sections recursively.
    """
    total = int(duration_sec * sr)
    points = set([0, total])

    def split(a: int, b: int, d: int):
        if d <= 0 or b - a < 2:
            return
        length = b - a
        cut = a + int(length / PHI)
        points.add(cut)
        split(a, cut, d - 1)
        split(cut, b, d - 1)

    split(0, total, depth)
    return sorted(points)


def golden_freq_series(base_hz: float, count: int = 8) -> List[float]:
    """
    Generate a sequence of frequencies around base_hz using φ multipliers.
    """
    freqs = [base_hz]
    f = base_hz
    for _ in range(count // 2):
        f *= PHI
        freqs.append(f)
    f = base_hz
    for _ in range(count // 2):
        f /= PHI
        freqs.append(f)
    freqs = [float(x) for x in freqs if x > 20.0]
    return sorted(freqs)


def golden_phrase_lengths(bars: int, depth: int = 3) -> List[int]:
    """
    Split total bars into golden sub-phrases recursively.
    """
    points = set([0, bars])

    def split(a: int, b: int, d: int):
        if d <= 0 or b - a < 2:
            return
        length = b - a
        cut = a + max(int(length / PHI), 1)
        points.add(cut)
        split(a, cut, d - 1)
        split(cut, b, d - 1)

    split(0, bars, depth)
    pts = sorted(points)
    lens = [pts[i + 1] - pts[i] for i in range(len(pts) - 1)]
    return lens


