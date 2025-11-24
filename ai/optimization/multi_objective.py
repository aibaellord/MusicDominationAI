"""
Multi-objective optimization helpers (Pareto front computation).
"""

from __future__ import annotations

from typing import List, Tuple


def pareto_front(points: List[Tuple[float, ...]]) -> List[int]:
    """
    Return indices of Pareto-optimal points (maximize all objectives).
    """
    n = len(points)
    is_dominated = [False] * n
    for i in range(n):
        if is_dominated[i]:
            continue
        for j in range(n):
            if i == j:
                continue
            if all(points[j][k] >= points[i][k] for k in range(len(points[i]))) and any(
                points[j][k] > points[i][k] for k in range(len(points[i]))
            ):
                is_dominated[i] = True
                break
    return [i for i in range(n) if not is_dominated[i]]


