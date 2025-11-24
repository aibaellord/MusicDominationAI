"""
Latency Optimization
Advanced latency optimization for real-time processing.
"""

from __future__ import annotations

from typing import Dict, Optional
import numpy as np
import time


class AdvancedLatencyOptimizer:
    """
    Advanced latency optimization with adaptive buffering.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        target_latency_ms: float = 10.0,
    ):
        self.sr = sr
        self.target_latency_ms = target_latency_ms
        self.target_samples = int(target_latency_ms * sr / 1000.0)
        
        # Adaptive buffer management
        self.buffer_history = []
        self.latency_history = []
    
    def optimize_buffer_size(
        self,
        current_latency_ms: float,
        current_buffer_size: int,
    ) -> int:
        """
        Optimize buffer size based on current latency.
        
        Args:
            current_latency_ms: Current processing latency
            current_buffer_size: Current buffer size
            
        Returns:
            Optimized buffer size
        """
        # Track history
        self.latency_history.append(current_latency_ms)
        if len(self.latency_history) > 100:
            self.latency_history.pop(0)
        
        # Calculate average latency
        avg_latency = np.mean(self.latency_history) if self.latency_history else current_latency_ms
        
        # Adjust buffer size
        if avg_latency > self.target_latency_ms * 1.2:
            # Latency too high, reduce buffer
            new_size = max(64, int(current_buffer_size * 0.9))
        elif avg_latency < self.target_latency_ms * 0.8:
            # Latency low, can increase buffer for quality
            new_size = min(2048, int(current_buffer_size * 1.1))
        else:
            # Latency good, keep current
            new_size = current_buffer_size
        
        return new_size
    
    def optimize_processing_config(
        self,
        latency_ms: float,
        config: Dict,
    ) -> Dict:
        """
        Optimize processing configuration for latency.
        
        Args:
            latency_ms: Current latency
            config: Current configuration
            
        Returns:
            Optimized configuration
        """
        optimized = config.copy()
        
        # Disable phases based on latency
        if latency_ms > self.target_latency_ms * 2.0:
            # Critical: disable non-essential phases
            optimized["phase3"] = False
            optimized["phase7"] = False
        
        if latency_ms > self.target_latency_ms * 3.0:
            # Very high latency: disable more
            optimized["phase1"] = False
            optimized["phase5"] = False
        
        return optimized
    
    def get_optimal_config(self) -> Dict:
        """Get optimal configuration for target latency."""
        return {
            "buffer_size": self.target_samples,
            "lookahead_samples": self.target_samples * 2,
            "processing_mode": "fast",
            "phases": {
                "phase1": True,  # Keep essential
                "phase2": True,  # Keep essential
                "phase3": False,  # Can disable
                "phase4": True,  # Keep essential
                "phase5": False,  # Can disable
                "phase6": False,  # Requires stems
                "phase7": False,  # Can disable
            },
        }
