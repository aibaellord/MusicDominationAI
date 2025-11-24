"""
Graceful Degradation
Gracefully degrades functionality when resources are limited.
"""

from __future__ import annotations

from typing import Dict, List, Optional
import numpy as np


class GracefulDegradation:
    """
    Manages graceful degradation of features.
    """
    
    def __init__(self):
        self.degradation_levels = {
            "full": {
                "phases": [1, 2, 3, 4, 5, 6, 7],
                "gpu": True,
                "caching": True,
            },
            "high": {
                "phases": [1, 2, 4, 5],
                "gpu": True,
                "caching": True,
            },
            "medium": {
                "phases": [1, 2, 5],
                "gpu": False,
                "caching": True,
            },
            "low": {
                "phases": [1, 2],
                "gpu": False,
                "caching": False,
            },
            "minimal": {
                "phases": [2],  # Only phase coherence
                "gpu": False,
                "caching": False,
            },
        }
        
        self.current_level = "full"
    
    def determine_degradation_level(
        self,
        available_memory_mb: float,
        cpu_usage: float,
        gpu_available: bool,
    ) -> str:
        """
        Determine appropriate degradation level.
        
        Args:
            available_memory_mb: Available memory in MB
            cpu_usage: Current CPU usage (0-100)
            gpu_available: Whether GPU is available
            
        Returns:
            Degradation level name
        """
        # Determine level based on resources
        if available_memory_mb < 500 or cpu_usage > 90:
            return "minimal"
        elif available_memory_mb < 1000 or cpu_usage > 75:
            return "low"
        elif available_memory_mb < 2000 or cpu_usage > 60:
            return "medium"
        elif not gpu_available:
            return "high"
        else:
            return "full"
    
    def get_config_for_level(self, level: str) -> Dict:
        """Get configuration for degradation level."""
        return self.degradation_levels.get(level, self.degradation_levels["full"])
    
    def adapt_processing(
        self,
        audio: np.ndarray,
        base_processing_func: callable,
        available_resources: Dict,
    ) -> np.ndarray:
        """
        Adapt processing based on available resources.
        
        Args:
            audio: Input audio
            base_processing_func: Base processing function
            available_resources: Available resources dict
            
        Returns:
            Processed audio
        """
        # Determine degradation level
        level = self.determine_degradation_level(
            available_resources.get("memory_mb", 2000),
            available_resources.get("cpu_usage", 0),
            available_resources.get("gpu_available", False),
        )
        
        self.current_level = level
        
        # Get config for level
        config = self.get_config_for_level(level)
        
        # Adapt processing
        # (In production, would configure engine based on level)
        processed = base_processing_func(audio, **config)
        
        return processed

