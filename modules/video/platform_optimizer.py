"""
Video Platform Optimization
Optimizes audio for different video platforms.
"""

from __future__ import annotations

from typing import Dict, Optional
import numpy as np

from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator


class VideoPlatformOptimizer:
    """
    Optimizes audio for video platforms.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.orchestrator = MaximumQualityOrchestrator(sr=sr)
        
        # Platform specifications
        self.platform_specs = {
            "youtube": {
                "target_lufs": -14.0,
                "max_true_peak": -1.0,
                "sample_rate": 44100,
                "bit_depth": 16,
            },
            "tiktok": {
                "target_lufs": -16.0,
                "max_true_peak": -1.0,
                "sample_rate": 44100,
                "bit_depth": 16,
            },
            "instagram": {
                "target_lufs": -14.0,
                "max_true_peak": -1.0,
                "sample_rate": 44100,
                "bit_depth": 16,
            },
            "facebook": {
                "target_lufs": -14.0,
                "max_true_peak": -1.0,
                "sample_rate": 44100,
                "bit_depth": 16,
            },
        }
    
    def optimize_for_platform(
        self,
        audio: np.ndarray,
        platform: str,
    ) -> np.ndarray:
        """
        Optimize audio for specific platform.
        
        Args:
            audio: Input audio
            platform: Platform name (youtube, tiktok, instagram, facebook)
            
        Returns:
            Optimized audio
        """
        if platform not in self.platform_specs:
            raise ValueError(f"Unknown platform: {platform}")
        
        spec = self.platform_specs[platform]
        
        # Process with maximum quality
        processed, report = self.orchestrator.process_complete_pipeline(
            audio,
            mode="maximum",
        )
        
        # Apply platform-specific normalization
        from dsp.normalization import adaptive_normalize
        
        normalized, _ = adaptive_normalize(
            processed,
            self.sr,
            method="lufs",
            target=spec["target_lufs"],
        )
        
        # Apply true-peak limiting
        from dsp.limiter import brickwall_limiter
        
        limited = brickwall_limiter(
            normalized,
            self.sr,
            threshold_db=spec["max_true_peak"],
            oversample=4,
        )
        
        return limited.astype(np.float32)
    
    def get_platform_spec(self, platform: str) -> Dict:
        """Get platform specification."""
        return self.platform_specs.get(platform, {})
