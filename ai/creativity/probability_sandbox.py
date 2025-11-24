"""
Creative Probability Sandbox
Controlled randomness: "Chaos dial" (0-1) perturbs parameters within safety bounds.
Generates alt versions labeled by seed for infinite creativity without destroying mix integrity.
"""

from __future__ import annotations

import random
from typing import Dict, List, Optional, Tuple

import numpy as np


class ProbabilitySandbox:
    """
    Creative probability sandbox for safe parameter exploration.
    """
    
    def __init__(self, base_params: Dict):
        """
        Args:
            base_params: Base processing parameters
        """
        self.base_params = base_params.copy()
        self.safety_bounds = self._compute_safety_bounds(base_params)
    
    def _compute_safety_bounds(self, params: Dict) -> Dict:
        """
        Compute safety bounds for each parameter.
        
        Args:
            params: Processing parameters
            
        Returns:
            Dictionary of (min, max) bounds for each parameter
        """
        bounds = {}
        
        # Define safety bounds for common parameters
        default_bounds = {
            "compression_ratio": (1.0, 10.0),
            "compression_threshold": (-30.0, 0.0),
            "eq_gain": (-6.0, 6.0),
            "reverb_amount": (0.0, 0.5),
            "delay_time": (0.0, 1.0),
            "saturation_drive": (0.0, 12.0),
            "limiter_ceiling": (-3.0, 0.0),
        }
        
        for key, value in params.items():
            if isinstance(value, (int, float)):
                if key in default_bounds:
                    bounds[key] = default_bounds[key]
                else:
                    # Default: ±20% of value
                    bounds[key] = (value * 0.8, value * 1.2)
            elif isinstance(value, list):
                # For lists, perturb each element
                bounds[key] = [(v * 0.8, v * 1.2) for v in value]
        
        return bounds
    
    def perturb_parameters(
        self,
        chaos_dial: float = 0.5,
        seed: Optional[int] = None,
    ) -> Dict:
        """
        Perturb parameters within safety bounds.
        
        Args:
            chaos_dial: Chaos level (0-1)
            seed: Random seed for reproducibility
            
        Returns:
            Perturbed parameters
        """
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
        
        perturbed = self.base_params.copy()
        
        for key, value in self.base_params.items():
            if key in self.safety_bounds:
                bounds = self.safety_bounds[key]
                
                if isinstance(bounds, tuple):
                    # Single value parameter
                    min_val, max_val = bounds
                    current = value
                    
                    # Perturb within bounds
                    range_size = max_val - min_val
                    perturbation = chaos_dial * range_size * (random.random() - 0.5) * 0.4
                    new_value = current + perturbation
                    
                    # Clip to bounds
                    perturbed[key] = np.clip(new_value, min_val, max_val)
                
                elif isinstance(bounds, list):
                    # List parameter
                    if isinstance(value, list):
                        perturbed_list = []
                        for i, (v, b) in enumerate(zip(value, bounds)):
                            if isinstance(b, tuple):
                                min_val, max_val = b
                                range_size = max_val - min_val
                                perturbation = chaos_dial * range_size * (random.random() - 0.5) * 0.4
                                new_value = v + perturbation
                                perturbed_list.append(np.clip(new_value, min_val, max_val))
                            else:
                                perturbed_list.append(v)
                        perturbed[key] = perturbed_list
        
        return perturbed
    
    def generate_variants(
        self,
        n_variants: int = 5,
        chaos_dial: float = 0.5,
    ) -> List[Tuple[int, Dict]]:
        """
        Generate multiple parameter variants.
        
        Args:
            n_variants: Number of variants to generate
            chaos_dial: Chaos level (0-1)
            
        Returns:
            List of (seed, parameters) tuples
        """
        variants = []
        
        for i in range(n_variants):
            seed = random.randint(0, 2**31 - 1)
            params = self.perturb_parameters(chaos_dial, seed)
            variants.append((seed, params))
        
        return variants
    
    def compute_parameter_distance(
        self,
        params1: Dict,
        params2: Dict,
    ) -> float:
        """
        Compute distance between parameter sets.
        
        Args:
            params1: First parameter set
            params2: Second parameter set
            
        Returns:
            Distance (0-1)
        """
        distances = []
        
        for key in set(params1.keys()) & set(params2.keys()):
            val1 = params1[key]
            val2 = params2[key]
            
            if isinstance(val1, (int, float)) and isinstance(val2, (int, float)):
                # Normalize by safety bounds
                if key in self.safety_bounds:
                    bounds = self.safety_bounds[key]
                    if isinstance(bounds, tuple):
                        min_val, max_val = bounds
                        range_size = max_val - min_val
                        if range_size > 0:
                            dist = abs(val1 - val2) / range_size
                            distances.append(dist)
        
        if len(distances) > 0:
            return float(np.mean(distances))
        
        return 0.0
    
    def find_similar_variants(
        self,
        target_params: Dict,
        variants: List[Tuple[int, Dict]],
        top_k: int = 3,
    ) -> List[Tuple[int, Dict, float]]:
        """
        Find variants similar to target parameters.
        
        Args:
            target_params: Target parameters
            variants: List of (seed, params) variants
            top_k: Number of top matches
            
        Returns:
            List of (seed, params, distance) tuples
        """
        similarities = []
        
        for seed, params in variants:
            distance = self.compute_parameter_distance(target_params, params)
            similarities.append((seed, params, distance))
        
        # Sort by distance (ascending)
        similarities.sort(key=lambda x: x[2])
        
        return similarities[:top_k]


def create_sandbox_from_config(config: Dict) -> ProbabilitySandbox:
    """
    Create probability sandbox from configuration.
    
    Args:
        config: Processing configuration
        
    Returns:
        ProbabilitySandbox instance
    """
    # Extract parameters from config
    params = {}
    
    if "compression" in config:
        comp = config["compression"]
        params["compression_ratio"] = comp.get("ratio", 2.5)
        params["compression_threshold"] = comp.get("threshold", -12.0)
    
    if "eq" in config:
        eq = config["eq"]
        params["eq_gain"] = eq.get("gain", 0.0)
    
    if "reverb" in config:
        params["reverb_amount"] = config["reverb"].get("wet", 0.0)
    
    if "limiter" in config:
        params["limiter_ceiling"] = config["limiter"].get("ceiling", -0.1)
    
    return ProbabilitySandbox(params)

