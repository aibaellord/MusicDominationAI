"""
Unit Tests for Mobile Optimizer
Tests mobile device detection, optimization, and performance monitoring.
"""

import pytest
import numpy as np
from unittest.mock import Mock, patch

# Import mobile optimizer
from daw.mobile.mobile_optimizer import (
    MobileOptimizer,
    MobilePerformanceMonitor,
    get_mobile_optimizer,
    get_mobile_performance_monitor
)


class TestMobileOptimizer:
    """Tests for MobileOptimizer."""
    
    def test_device_detection(self):
        """Test device type detection."""
        optimizer = MobileOptimizer()
        
        # Should detect a device type
        assert optimizer.device_type in ["ios", "android", "unknown"]
    
    def test_cpu_cores_detection(self):
        """Test CPU cores detection."""
        optimizer = MobileOptimizer()
        
        # Should detect at least 1 CPU core
        assert optimizer.cpu_cores > 0
        assert optimizer.cpu_cores < 128  # Reasonable maximum
    
    def test_ram_detection(self):
        """Test RAM detection."""
        optimizer = MobileOptimizer()
        
        # Should detect RAM (at least 1GB)
        assert optimizer.available_ram_gb > 0
        assert optimizer.available_ram_gb < 128  # Reasonable maximum
    
    def test_performance_score(self):
        """Test performance score calculation."""
        optimizer = MobileOptimizer()
        
        # Performance score should be between 0.0 and 1.0
        assert 0.0 <= optimizer.performance_score <= 1.0
    
    def test_low_power_detection(self):
        """Test low-power device detection."""
        optimizer = MobileOptimizer()
        
        # Should determine if low power
        assert isinstance(optimizer.is_low_power, bool)
    
    def test_recommended_mode(self):
        """Test recommended processing mode."""
        optimizer = MobileOptimizer()
        mode = optimizer.get_recommended_mode()
        
        # Should recommend a valid mode
        assert mode in ["ultra_fast", "fast", "balanced", "full"]
    
    def test_max_threads(self):
        """Test maximum threads recommendation."""
        optimizer = MobileOptimizer()
        max_threads = optimizer.get_max_threads()
        
        # Should recommend at least 1 thread
        assert max_threads > 0
        # Should not exceed CPU cores significantly
        assert max_threads <= optimizer.cpu_cores * 2
    
    def test_gpu_usage(self):
        """Test GPU usage recommendation."""
        optimizer = MobileOptimizer()
        should_use_gpu = optimizer.should_use_gpu()
        
        # Should return boolean
        assert isinstance(should_use_gpu, bool)
    
    def test_caching_recommendation(self):
        """Test caching recommendation."""
        optimizer = MobileOptimizer()
        should_cache = optimizer.should_use_caching()
        
        # Should always recommend caching
        assert should_cache is True
    
    def test_parallel_processing(self):
        """Test parallel processing recommendation."""
        optimizer = MobileOptimizer()
        should_parallel = optimizer.should_use_parallel()
        
        # Should return boolean
        assert isinstance(should_parallel, bool)
    
    def test_processing_config(self):
        """Test complete processing configuration."""
        optimizer = MobileOptimizer()
        config = optimizer.get_processing_config()
        
        # Should return a dictionary
        assert isinstance(config, dict)
        
        # Should have required keys
        assert "mode" in config
        assert "max_threads" in config
        assert "use_gpu" in config
        assert "use_caching" in config
        assert "use_parallel" in config
        assert "is_low_power" in config
        assert "performance_score" in config
        
        # Mode should be valid
        assert config["mode"] in ["ultra_fast", "fast", "balanced", "full"]


class TestMobilePerformanceMonitor:
    """Tests for MobilePerformanceMonitor."""
    
    def test_cpu_usage(self):
        """Test CPU usage monitoring."""
        monitor = MobilePerformanceMonitor()
        cpu_usage = monitor.get_cpu_usage()
        
        # Should return value between 0.0 and 1.0
        assert 0.0 <= cpu_usage <= 1.0
    
    def test_ram_usage(self):
        """Test RAM usage monitoring."""
        monitor = MobilePerformanceMonitor()
        ram_usage = monitor.get_ram_usage()
        
        # Should return value between 0.0 and 1.0
        assert 0.0 <= ram_usage <= 1.0
    
    def test_throttle_detection(self):
        """Test throttling detection."""
        monitor = MobilePerformanceMonitor()
        should_throttle = monitor.should_throttle()
        
        # Should return boolean
        assert isinstance(should_throttle, bool)
    
    def test_recommended_mode(self):
        """Test recommended mode based on performance."""
        monitor = MobilePerformanceMonitor()
        mode = monitor.get_recommended_mode()
        
        # Should recommend a valid mode
        assert mode in ["ultra_fast", "fast", "balanced", "full"]


class TestGlobalInstances:
    """Tests for global optimizer instances."""
    
    def test_get_mobile_optimizer(self):
        """Test getting mobile optimizer instance."""
        optimizer = get_mobile_optimizer()
        
        # Should return MobileOptimizer instance
        assert isinstance(optimizer, MobileOptimizer)
        
        # Should return same instance on subsequent calls
        optimizer2 = get_mobile_optimizer()
        assert optimizer is optimizer2
    
    def test_get_mobile_performance_monitor(self):
        """Test getting mobile performance monitor instance."""
        monitor = get_mobile_performance_monitor()
        
        # Should return MobilePerformanceMonitor instance
        assert isinstance(monitor, MobilePerformanceMonitor)
        
        # Should return same instance on subsequent calls
        monitor2 = get_mobile_performance_monitor()
        assert monitor is monitor2

