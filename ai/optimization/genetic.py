"""
Genetic Algorithms (NSGA-II style stub)
Multi-objective optimization scaffolding for audio parameter search.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Tuple

import numpy as np


def _random_config() -> Dict[str, Any]:
    return {
        "mix_gain": random.uniform(-3.0, 3.0),
        "comp_ratio": random.uniform(1.2, 6.0),
        "comp_threshold": random.uniform(-24.0, -6.0),
        "fractal_eq_scale": random.uniform(0.0, 1.0),
        "reverb_wet": random.uniform(0.0, 0.5),
        "delay_feedback": random.uniform(0.0, 0.8),
    }


def _mutate(cfg: Dict[str, Any], rate: float = 0.2) -> Dict[str, Any]:
    c = dict(cfg)
    for k in c.keys():
        if random.random() < rate:
            if k == "mix_gain":
                c[k] = random.uniform(-3.0, 3.0)
            elif k == "comp_ratio":
                c[k] = random.uniform(1.2, 6.0)
            elif k == "comp_threshold":
                c[k] = random.uniform(-24.0, -6.0)
            elif k == "fractal_eq_scale":
                c[k] = random.uniform(0.0, 1.0)
            elif k == "reverb_wet":
                c[k] = random.uniform(0.0, 0.5)
            elif k == "delay_feedback":
                c[k] = random.uniform(0.0, 0.8)
    return c


def _crossover(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
    c = {}
    for k in a.keys():
        c[k] = a[k] if random.random() < 0.5 else b[k]
    return c


def _dominates(a: List[float], b: List[float]) -> bool:
    """Return True if a Pareto-dominates b (maximize all objectives)."""
    better_or_equal = all(ax >= bx for ax, bx in zip(a, b))
    strictly_better = any(ax > bx for ax, bx in zip(a, b))
    return better_or_equal and strictly_better


def nsga2_optimize(
    evaluate_objectives,
    population_size: int = 32,
    generations: int = 30,
) -> Tuple[Dict[str, Any], List[Tuple[Dict[str, Any], List[float]]]]:
    """
    Basic NSGA-II style loop (highly simplified).
    evaluate_objectives(cfg) -> list of objective values (maximize)
    Returns (best_config, archive)
    """
    pop = [_random_config() for _ in range(population_size)]
    archive: List[Tuple[Dict[str, Any], List[float]]] = []
    best = (None, -1.0)
    for _ in range(generations):
        # Evaluate
        scores = [evaluate_objectives(cfg) for cfg in pop]
        for cfg, sc in zip(pop, scores):
            archive.append((cfg, sc))
            # Use sum of objectives as simple scalarization for best tracking
            s = float(sum(sc))
            if s > best[1]:
                best = (cfg, s)
        # Non-dominated sorting (very simplified)
        fronts: List[List[int]] = [[]]
        dominated_counts = [0] * population_size
        dominates_list = [[] for _ in range(population_size)]
        for i in range(population_size):
            for j in range(population_size):
                if i == j:
                    continue
                if _dominates(scores[i], scores[j]):
                    dominates_list[i].append(j)
                elif _dominates(scores[j], scores[i]):
                    dominated_counts[i] += 1
            if dominated_counts[i] == 0:
                fronts[0].append(i)
        # Breed next population from first front (fallback to random if empty)
        parents_idx = fronts[0] if len(fronts[0]) > 0 else list(range(population_size))
        new_pop: List[Dict[str, Any]] = []
        while len(new_pop) < population_size:
            a, b = random.sample(parents_idx, 2)
            child = _crossover(pop[a], pop[b])
            child = _mutate(child, rate=0.2)
            new_pop.append(child)
        pop = new_pop
    return best[0], archive


