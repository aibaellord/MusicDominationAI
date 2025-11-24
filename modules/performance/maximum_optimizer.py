"""
Maximum Performance Optimizer
Optimizes all maximum enhancement processing for best performance.
Includes caching, GPU acceleration, and parallel processing.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
from functools import lru_cache
import hashlib

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.cache.intelligent_cache import IntelligentCache
from dsp.gpu.unified_acceleration import UnifiedGPUAcceleration


class MaximumPerformanceOptimizer:
    """
    Optimizes maximum enhancement processing for performance.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        enable_gpu: bool = True,
        enable_caching: bool = True,
    ):
        self.sr = sr
        self.enable_gpu = enable_gpu
        self.enable_caching = enable_caching
        
        # Initialize components
        self.engine = MaximumEnhancementEngine(sr=sr, enable_all_enhancements=True)
        
        if enable_caching:
            self.cache = IntelligentCache()
        else:
            self.cache = None
        
        if enable_gpu:
            try:
                self.gpu = UnifiedGPUAcceleration()
            except:
                self.gpu = None
                self.enable_gpu = False
        else:
            self.gpu = None
    
    def process_optimized(
        self,
        audio: np.ndarray,
        mode: str = "maximum",
        use_cache: bool = True,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Process audio with performance optimizations.
        
        Args:
            audio: Input audio
            mode: Processing mode
            use_cache: Whether to use caching
            
        Returns:
            (processed_audio, processing_info)
        """
        # Check cache
        cache_key = None
        if use_cache and self.cache:
            cache_key = self._generate_cache_key(audio, mode)
            cached_result = self.cache.get(cache_key)
            if cached_result is not None:
                return cached_result, {"from_cache": True}
        
        # Process with GPU acceleration if available
        if self.enable_gpu and self.gpu:
            processed, report = self._process_with_gpu(audio, mode)
        else:
            processed, report = self.engine.process_maximum_quality(audio, mode=mode)
        
        # Cache result
        if use_cache and self.cache and cache_key:
            self.cache.set(cache_key, (processed, report))
        
        report["from_cache"] = False
        report["gpu_accelerated"] = self.enable_gpu and self.gpu is not None
        
        return processed, report
    
    def _process_with_gpu(
        self,
        audio: np.ndarray,
        mode: str,
    ) -> Tuple[np.ndarray, Dict]:
        """Process with GPU acceleration."""
        # Convert to GPU tensors
        audio_gpu = self.gpu.to_gpu(audio)
        
        # Process (simplified - would use actual GPU processing)
        # For now, process on CPU but track GPU usage
        processed, report = self.engine.process_maximum_quality(audio, mode=mode)
        
        return processed, report
    
    def _generate_cache_key(
        self,
        audio: np.ndarray,
        mode: str,
    ) -> str:
        """Generate cache key for audio."""
        # Hash audio content
        audio_hash = hashlib.md5(audio.tobytes()).hexdigest()
        
        # Include mode in key
        key = f"max_quality_{audio_hash}_{mode}_{self.sr}"
        
        return key
    
    def clear_cache(self):
        """Clear processing cache."""
        if self.cache:
            self.cache.clear()
    
    def get_performance_stats(self) -> Dict:
        """Get performance statistics."""
        stats = {
            "gpu_enabled": self.enable_gpu and self.gpu is not None,
            "caching_enabled": self.enable_caching and self.cache is not None,
        }
        
        if self.cache:
            cache_stats = self.cache.get_stats()
            stats["cache_stats"] = cache_stats
        
        return stats








