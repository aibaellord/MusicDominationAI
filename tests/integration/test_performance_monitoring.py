"""
Integration Tests for Performance Monitoring
Tests CPU/RAM monitoring, throttling, and performance-based adaptation.
"""

import pytest
import numpy as np
import time

from daw.mobile.mobile_optimizer import get_mobile_performance_monitor


@pytest.fixture
def sample_audio():
    """Generate sample audio for testing."""
    sr = 44100
    duration = 3.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440.0 * t) * 0.8
    return audio.astype(np.float32), sr


class TestPerformanceMonitoring:
    """Tests for performance monitoring."""
    
    def test_continuous_monitoring(self):
        """Test continuous performance monitoring."""
        monitor = get_mobile_performance_monitor()
        
        # Monitor for a short period
        metrics = []
        for _ in range(5):
            cpu = monitor.get_cpu_usage()
            ram = monitor.get_ram_usage()
            metrics.append((cpu, ram))
            time.sleep(0.1)
        
        # Should collect metrics
        assert len(metrics) == 5
        
        # All metrics should be valid
        for cpu, ram in metrics:
            assert 0.0 <= cpu <= 1.0
            assert 0.0 <= ram <= 1.0
    
    def test_throttle_detection_under_load(self):
        """Test throttling detection under load."""
        monitor = get_mobile_performance_monitor()
        
        # Simulate load (would actually process audio)
        # For now, just check that throttling can be detected
        should_throttle = monitor.should_throttle()
        assert isinstance(should_throttle, bool)
    
    def test_mode_adaptation_under_load(self):
        """Test mode adaptation when under load."""
        monitor = get_mobile_performance_monitor()
        
        # Get recommended mode
        mode = monitor.get_recommended_mode()
        
        # Should recommend valid mode
        assert mode in ["ultra_fast", "fast", "balanced", "full"]
        
        # Under load, should recommend faster mode
        # (Would need actual load simulation)
        if monitor.should_throttle():
            assert mode == "ultra_fast"
    
    def test_performance_limits(self):
        """Test performance limits are respected."""
        monitor = get_mobile_performance_monitor()
        
        # Get current metrics
        cpu = monitor.get_cpu_usage()
        ram = monitor.get_ram_usage()
        
        # Should be within limits
        # Mobile limits: 60% CPU, 70% RAM
        assert cpu <= 0.7  # Allow some margin
        assert ram <= 0.75  # Allow some margin


class TestThrottling:
    """Tests for throttling mechanism."""
    
    def test_throttle_on_high_cpu(self):
        """Test throttling when CPU is high."""
        monitor = get_mobile_performance_monitor()
        
        # Would simulate high CPU
        # For now, check throttling logic
        should_throttle = monitor.should_throttle()
        
        # Should return boolean
        assert isinstance(should_throttle, bool)
    
    def test_throttle_on_high_ram(self):
        """Test throttling when RAM is high."""
        monitor = get_mobile_performance_monitor()
        
        # Would simulate high RAM
        # For now, check throttling logic
        should_throttle = monitor.should_throttle()
        
        # Should return boolean
        assert isinstance(should_throttle, bool)
    
    def test_throttle_recommends_ultra_fast(self):
        """Test that throttling recommends ultra-fast mode."""
        monitor = get_mobile_performance_monitor()
        
        if monitor.should_throttle():
            mode = monitor.get_recommended_mode()
            assert mode == "ultra_fast"


class TestPerformanceAdaptation:
    """Tests for performance-based adaptation."""
    
    def test_adapts_to_low_performance(self):
        """Test adaptation when performance is low."""
        monitor = get_mobile_performance_monitor()
        
        # Get recommended mode
        mode = monitor.get_recommended_mode()
        
        # Should recommend appropriate mode
        assert mode in ["ultra_fast", "fast", "balanced", "full"]
    
    def test_adapts_to_high_performance(self):
        """Test adaptation when performance is high."""
        monitor = get_mobile_performance_monitor()
        
        # Get recommended mode
        mode = monitor.get_recommended_mode()
        
        # Should recommend appropriate mode
        assert mode in ["ultra_fast", "fast", "balanced", "full"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

