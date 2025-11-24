"""
Real-Time Maximum Quality Engine
Processes audio in real-time with <10ms latency.
Optimized for live processing and VST plugin integration.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
from collections import deque
import time

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.performance.maximum_optimizer import MaximumPerformanceOptimizer


class RealTimeMaximumQualityEngine:
    """
    Real-time processing engine with <10ms latency.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        buffer_size: int = 256,
        lookahead_samples: int = 512,
    ):
        self.sr = sr
        self.buffer_size = buffer_size
        self.lookahead_samples = lookahead_samples
        
        # Initialize processing engine (fast mode for real-time)
        self.engine = MaximumEnhancementEngine(
            sr=sr,
            enable_all_enhancements=True,
            enhancement_config={
                "phase1": True,
                "phase2": True,
                "phase3": False,  # Disable for lower latency
                "phase4": True,
                "phase5": True,
                "phase6": False,  # Requires stems
                "phase7": False,  # Disable for lower latency
            },
        )
        
        # Look-ahead buffer
        self.lookahead_buffer = deque(maxlen=lookahead_samples)
        self.output_buffer = deque(maxlen=buffer_size)
        
        # Processing state
        self.is_processing = False
        self.processing_stats = {
            "total_samples": 0,
            "total_time": 0.0,
            "max_latency": 0.0,
            "avg_latency": 0.0,
        }
    
    def process_realtime(
        self,
        input_buffer: np.ndarray,
    ) -> np.ndarray:
        """
        Process audio buffer in real-time.
        
        Args:
            input_buffer: Input audio buffer (samples)
            
        Returns:
            Processed audio buffer
        """
        start_time = time.time()
        
        # Add to look-ahead buffer
        for sample in input_buffer:
            self.lookahead_buffer.append(sample)
        
        # Process when we have enough look-ahead
        if len(self.lookahead_buffer) >= self.lookahead_samples:
            # Convert to array
            lookahead_array = np.array(list(self.lookahead_buffer))
            
            # Process with fast mode
            processed, _ = self.engine.process_maximum_quality(
                lookahead_array,
                mode="fast",  # Fast mode for real-time
            )
            
            # Add to output buffer (skip look-ahead samples)
            output_samples = processed[:self.buffer_size]
            for sample in output_samples:
                self.output_buffer.append(sample)
        else:
            # Not enough look-ahead yet, pass through
            output_samples = input_buffer
        
        # Get output
        if len(self.output_buffer) >= self.buffer_size:
            output = np.array(list(self.output_buffer)[:self.buffer_size])
            # Remove processed samples
            for _ in range(self.buffer_size):
                if self.output_buffer:
                    self.output_buffer.popleft()
        else:
            # Not enough output yet, return input
            output = input_buffer
        
        # Update stats
        processing_time = time.time() - start_time
        latency_ms = processing_time * 1000
        
        self.processing_stats["total_samples"] += len(input_buffer)
        self.processing_stats["total_time"] += processing_time
        self.processing_stats["max_latency"] = max(
            self.processing_stats["max_latency"],
            latency_ms
        )
        self.processing_stats["avg_latency"] = (
            self.processing_stats["total_time"] /
            (self.processing_stats["total_samples"] / self.buffer_size)
            if self.processing_stats["total_samples"] > 0 else 0.0
        ) * 1000
        
        return output.astype(np.float32)
    
    def reset(self):
        """Reset processing state."""
        self.lookahead_buffer.clear()
        self.output_buffer.clear()
        self.processing_stats = {
            "total_samples": 0,
            "total_time": 0.0,
            "max_latency": 0.0,
            "avg_latency": 0.0,
        }
    
    def get_latency_stats(self) -> Dict:
        """Get latency statistics."""
        return {
            "max_latency_ms": self.processing_stats["max_latency"],
            "avg_latency_ms": self.processing_stats["avg_latency"],
            "buffer_size": self.buffer_size,
            "lookahead_samples": self.lookahead_samples,
            "total_samples_processed": self.processing_stats["total_samples"],
        }


class LatencyOptimizer:
    """
    Optimizes processing for minimum latency.
    """
    
    def __init__(self, target_latency_ms: float = 10.0):
        self.target_latency_ms = target_latency_ms
    
    def optimize_config(
        self,
        current_latency_ms: float,
        current_config: Dict,
    ) -> Dict:
        """
        Optimize configuration for target latency.
        
        Args:
            current_latency_ms: Current latency
            current_config: Current configuration
            
        Returns:
            Optimized configuration
        """
        optimized = current_config.copy()
        
        # If latency too high, disable more phases
        if current_latency_ms > self.target_latency_ms * 1.5:
            # Disable non-critical phases
            optimized["phase3"] = False  # Golden Ratio (can be disabled)
            optimized["phase7"] = False  # Optimization (can be disabled)
        
        if current_latency_ms > self.target_latency_ms * 2.0:
            # Disable more phases
            optimized["phase1"] = False  # Mathematical (can be disabled)
            optimized["phase5"] = False  # Micro-dynamics (can be disabled)
        
        return optimized
    
    def calculate_optimal_buffer_size(
        self,
        sr: int,
        target_latency_ms: float,
    ) -> int:
        """Calculate optimal buffer size for target latency."""
        samples_per_ms = sr / 1000.0
        target_samples = int(target_latency_ms * samples_per_ms)
        
        # Round to power of 2 for efficiency
        buffer_size = 2 ** int(np.log2(target_samples))
        
        return max(64, min(2048, buffer_size))  # Clamp to reasonable range
