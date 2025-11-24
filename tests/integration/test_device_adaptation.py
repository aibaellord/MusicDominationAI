"""
Integration Tests for Device Adaptation
Tests device profiling, performance monitoring, and adaptive processing.
"""

import pytest
import numpy as np

from daw.mobile.mobile_optimizer import get_mobile_optimizer, get_mobile_performance_monitor
from daw.core.device_profiler import DeviceProfiler
from daw.core.performance_monitor import PerformanceMonitor
from daw.core.adaptive_processor import AdaptiveProcessor


@pytest.fixture
def sample_audio():
    """Generate sample audio for testing."""
    sr = 44100
    duration = 3.0  # 3 seconds
    t = np.linspace(0, duration, int(sr * duration))
    
    audio = np.sin(2 * np.pi * 440.0 * t) * 0.8
    return audio.astype(np.float32), sr


class TestDeviceProfiling:
    """Tests for device profiling."""
    
    def test_device_profiler_initialization(self):
        """Test device profiler initialization."""
        # Would test C++ device profiler
        # For now, test mobile optimizer
        optimizer = get_mobile_optimizer()
        assert optimizer is not None
    
    def test_device_capabilities(self):
        """Test device capability detection."""
        optimizer = get_mobile_optimizer()
        config = optimizer.get_processing_config()
        
        # Should have device configuration
        assert "device_type" in config or "mode" in config
        assert "performance_score" in config or "max_threads" in config
    
    def test_performance_score(self):
        """Test performance score calculation."""
        optimizer = get_mobile_optimizer()
        score = optimizer.performance_score
        
        # Should be between 0.0 and 1.0
        assert 0.0 <= score <= 1.0


class TestPerformanceMonitoring:
    """Tests for performance monitoring."""
    
    def test_performance_monitor_initialization(self):
        """Test performance monitor initialization."""
        monitor = get_mobile_performance_monitor()
        assert monitor is not None
    
    def test_cpu_monitoring(self):
        """Test CPU usage monitoring."""
        monitor = get_mobile_performance_monitor()
        cpu_usage = monitor.get_cpu_usage()
        
        # Should return value between 0.0 and 1.0
        assert 0.0 <= cpu_usage <= 1.0
    
    def test_ram_monitoring(self):
        """Test RAM usage monitoring."""
        monitor = get_mobile_performance_monitor()
        ram_usage = monitor.get_ram_usage()
        
        # Should return value between 0.0 and 1.0
        assert 0.0 <= ram_usage <= 1.0
    
    def test_throttle_detection(self):
        """Test throttling detection."""
        monitor = get_mobile_performance_monitor()
        should_throttle = monitor.should_throttle()
        
        # Should return boolean
        assert isinstance(should_throttle, bool)
    
    def test_mode_recommendation(self):
        """Test mode recommendation based on performance."""
        monitor = get_mobile_performance_monitor()
        mode = monitor.get_recommended_mode()
        
        # Should recommend valid mode
        assert mode in ["ultra_fast", "fast", "balanced", "full"]


class TestAdaptiveProcessing:
    """Tests for adaptive processing."""
    
    def test_adaptive_mode_selection(self):
        """Test adaptive mode selection."""
        optimizer = get_mobile_optimizer()
        monitor = get_mobile_performance_monitor()
        
        # Get device mode
        device_mode = optimizer.get_recommended_mode()
        
        # Get performance mode
        perf_mode = monitor.get_recommended_mode()
        
        # Both should be valid
        assert device_mode in ["ultra_fast", "fast", "balanced", "full"]
        assert perf_mode in ["ultra_fast", "fast", "balanced", "full"]
    
    def test_low_power_adaptation(self):
        """Test adaptation for low-power devices."""
        optimizer = get_mobile_optimizer()
        
        if optimizer.is_low_power:
            # Low-power devices should use ultra_fast or fast
            mode = optimizer.get_recommended_mode()
            assert mode in ["ultra_fast", "fast"]
    
    def test_high_performance_adaptation(self):
        """Test adaptation for high-performance devices."""
        optimizer = get_mobile_optimizer()
        
        if optimizer.performance_score > 0.7:
            # High-performance devices can use balanced or full
            mode = optimizer.get_recommended_mode()
            assert mode in ["balanced", "full", "fast"]


class TestDeviceSpecificOptimization:
    """Tests for device-specific optimization."""
    
    def test_mobile_optimization(self):
        """Test mobile-specific optimization."""
        optimizer = get_mobile_optimizer()
        config = optimizer.get_processing_config()
        
        # Should have mobile-specific settings
        assert "use_gpu" in config
        assert "use_caching" in config
        assert "use_parallel" in config
    
    def test_thread_management(self):
        """Test thread management based on device."""
        optimizer = get_mobile_optimizer()
        max_threads = optimizer.get_max_threads()
        
        # Should recommend reasonable number of threads
        assert max_threads > 0
        assert max_threads <= optimizer.cpu_cores * 2
    
    def test_gpu_usage_decision(self):
        """Test GPU usage decision based on device."""
        optimizer = get_mobile_optimizer()
        should_use_gpu = optimizer.should_use_gpu()
        
        # Should return boolean
        assert isinstance(should_use_gpu, bool)
        
        # Low-power devices should not use GPU
        if optimizer.is_low_power:
            assert should_use_gpu is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

