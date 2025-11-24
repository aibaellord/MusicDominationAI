"""
Multi-Objective Pareto Optimization
Optimizes multiple objectives simultaneously (quality, emotion, engagement).
Finds best trade-offs automatically.
"""

from __future__ import annotations

from typing import Callable, Dict, List, Tuple
import numpy as np


class ParetoMultiObjectiveOptimizer:
    """
    Optimizes multiple objectives using Pareto optimality.
    """
    
    def __init__(self):
        self.phi = 1.61803398875
    
    def optimize(
        self,
        objectives: List[Callable],
        param_ranges: Dict[str, List[float]],
        num_solutions: int = 100,
    ) -> List[Dict]:
        """
        Find Pareto-optimal solutions.
        
        Args:
            objectives: List of objective functions
            param_ranges: Parameter ranges to explore
            num_solutions: Number of solutions to find
            
        Returns:
            List of Pareto-optimal solutions
        """
        from itertools import product
        
        # Generate all parameter combinations
        param_names = list(param_ranges.keys())
        param_values = list(param_ranges.values())
        
        solutions = []
        
        for param_combo in product(*param_values):
            params = dict(zip(param_names, param_combo))
            
            # Evaluate all objectives
            objective_values = [obj(params) for obj in objectives]
            
            solutions.append({
                "params": params,
                "objectives": objective_values,
            })
        
        # Find Pareto front
        pareto_front = self._find_pareto_front(solutions)
        
        # Select top solutions
        pareto_front = sorted(
            pareto_front,
            key=lambda s: sum(s["objectives"]),
            reverse=True
        )[:num_solutions]
        
        return pareto_front
    
    def _find_pareto_front(
        self,
        solutions: List[Dict],
    ) -> List[Dict]:
        """Find Pareto-optimal solutions."""
        pareto = []
        
        for solution in solutions:
            is_dominated = False
            
            for other in solutions:
                if solution == other:
                    continue
                
                # Check if dominated
                if all(
                    other["objectives"][i] >= solution["objectives"][i]
                    for i in range(len(solution["objectives"]))
                ) and any(
                    other["objectives"][i] > solution["objectives"][i]
                    for i in range(len(solution["objectives"]))
                ):
                    is_dominated = True
                    break
            
            if not is_dominated:
                pareto.append(solution)
        
        return pareto








