"""
AuroraMaximus Mobile Optimizer
Mobile-specific optimizations for phones and tablets.
Ensures smooth operation on all mobile devices.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, Optional
import logging
import platform
import psutil

logger = logging.getLogger(__name__)


class MobileOptimizer:
    """
    Mobile-specific optimizer.
    Adapts processing for mobile devices to prevent lag.
    """
    
    def __init__(self):
        self.device_type = self._detect_device()
        self.cpu_cores = psutil.cpu_count()
        self.available_ram_gb = psutil.virtual_memory().total / (1024 ** 3)
        # Calculate performance score first
        self.performance_score = self._calculate_performance_score()
        self.is_low_power = self._is_low_power_device()
        
        logger.info(f"Mobile device detected: {self.device_type}")
        logger.info(f"CPU cores: {self.cpu_cores}, RAM: {self.available_ram_gb:.1f}GB")
        logger.info(f"Low power: {self.is_low_power}, Performance score: {self.performance_score:.2f}")
    
    def _detect_device(self) -> str:
        """Detect device type."""
        system = platform.system()
        
        if system == "Darwin":  # macOS/iOS
            # Check if iOS (would need additional detection)
            return "ios"
        elif system == "Linux":
            # Android
            return "android"
        else:
            return "unknown"
    
    def _is_low_power_device(self) -> bool:
        """Check if device is low power."""
        # Low power if:
        # - RAM < 4GB
        # - CPU cores < 4
        # - Performance score < 0.3
        return (self.available_ram_gb < 4.0 or 
                self.cpu_cores < 4 or 
                self.performance_score < 0.3)
    
    def _calculate_performance_score(self) -> float:
        """Calculate device performance score (0.0-1.0)."""
        score = 0.0
        
        # CPU cores contribution (0-0.4)
        score += min(0.4, (self.cpu_cores / 8.0) * 0.4)
        
        # RAM contribution (0-0.3)
        score += min(0.3, (self.available_ram_gb / 8.0) * 0.3)
        
        # Device type bonus (0-0.3)
        if self.device_type == "ios":
            # iOS devices are generally well-optimized
            score += 0.2
        elif self.device_type == "android":
            score += 0.1
        
        return min(1.0, score)
    
    def get_recommended_mode(self) -> str:
        """Get recommended processing mode for device."""
        if self.is_low_power or self.performance_score < 0.3:
            return "ultra_fast"
        elif self.performance_score < 0.6:
            return "fast"
        elif self.performance_score < 0.8:
            return "balanced"
        else:
            return "full"
    
    def get_max_threads(self) -> int:
        """Get maximum recommended threads."""
        if self.is_low_power:
            return 1
        elif self.performance_score < 0.5:
            return min(2, self.cpu_cores)
        elif self.performance_score < 0.8:
            return min(4, self.cpu_cores)
        else:
            return min(8, self.cpu_cores)
    
    def should_use_gpu(self) -> bool:
        """Check if GPU should be used."""
        # Don't use GPU on low-power devices (battery drain)
        return not self.is_low_power and self.performance_score > 0.5
    
    def should_use_caching(self) -> bool:
        """Check if caching should be used."""
        # Always use caching (saves processing)
        return True
    
    def should_use_parallel(self) -> bool:
        """Check if parallel processing should be used."""
        return self.cpu_cores > 2 and not self.is_low_power
    
    def get_processing_config(self) -> Dict:
        """Get complete processing configuration for device."""
        return {
            "mode": self.get_recommended_mode(),
            "max_threads": self.get_max_threads(),
            "use_gpu": self.should_use_gpu(),
            "use_caching": self.should_use_caching(),
            "use_parallel": self.should_use_parallel(),
            "is_low_power": self.is_low_power,
            "performance_score": self.performance_score,
        }


class MobilePerformanceMonitor:
    """
    Mobile performance monitor.
    Monitors CPU, RAM, and battery to prevent lag.
    """
    
    def __init__(self):
        self.max_cpu_usage = 0.6  # 60% max for mobile (battery conservation)
        self.max_ram_usage = 0.7  # 70% max for mobile
        self.max_latency_ms = 8.0  # 8ms max (120fps for mobile)
    
    def get_cpu_usage(self) -> float:
        """Get current CPU usage."""
        return psutil.cpu_percent(interval=0.1) / 100.0
    
    def get_ram_usage(self) -> float:
        """Get current RAM usage."""
        memory = psutil.virtual_memory()
        return memory.percent / 100.0
    
    def should_throttle(self) -> bool:
        """Check if processing should be throttled."""
        cpu = self.get_cpu_usage()
        ram = self.get_ram_usage()
        
        return (cpu > self.max_cpu_usage or 
                ram > self.max_ram_usage)
    
    def get_recommended_mode(self) -> str:
        """Get recommended mode based on performance."""
        if self.should_throttle():
            return "ultra_fast"
        elif self.get_cpu_usage() > 0.5 or self.get_ram_usage() > 0.6:
            return "fast"
        else:
            return "balanced"


# Global instances
_mobile_optimizer = None
_mobile_performance_monitor = None


def get_mobile_optimizer() -> MobileOptimizer:
    """Get global mobile optimizer instance."""
    global _mobile_optimizer
    if _mobile_optimizer is None:
        _mobile_optimizer = MobileOptimizer()
    return _mobile_optimizer


def get_mobile_performance_monitor() -> MobilePerformanceMonitor:
    """Get global mobile performance monitor instance."""
    global _mobile_performance_monitor
    if _mobile_performance_monitor is None:
        _mobile_performance_monitor = MobilePerformanceMonitor()
    return _mobile_performance_monitor

