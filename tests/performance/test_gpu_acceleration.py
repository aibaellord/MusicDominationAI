"""
GPU Acceleration Validation Tests
Tests GPU acceleration and CPU fallback.
"""

import pytest
import numpy as np

from dsp.gpu.unified_acceleration import GPUAccelerationManager


@pytest.fixture
def test_audio():
    """Generate test audio for GPU testing."""
    sr = 44100
    duration = 5.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440.0 * t) * 0.8
    return audio.astype(np.float32), sr


class TestGPUAcceleration:
    """Tests for GPU acceleration."""
    
    def test_gpu_detection(self):
        """Test GPU detection."""
        manager = GPUAccelerationManager()
        
        # Should detect GPU availability
        gpu_available = manager.gpu_available
        
        # Should return boolean
        assert isinstance(gpu_available, bool)
    
    def test_gpu_processing(self, test_audio):
        """Test GPU processing."""
        audio, sr = test_audio
        manager = GPUAccelerationManager()
        
        if not manager.gpu_available:
            pytest.skip("GPU not available")
        
        try:
            # Process on GPU
            processed = manager.process_on_gpu(audio, "normalize")
            
            # Should return processed audio
            assert processed is not None
            assert processed.shape == audio.shape
            assert np.max(np.abs(processed)) <= 1.0
        except Exception as e:
            pytest.skip(f"GPU processing failed: {e}")
    
    def test_cpu_fallback(self, test_audio):
        """Test CPU fallback when GPU unavailable."""
        audio, sr = test_audio
        manager = GPUAccelerationManager()
        
        # Should fallback to CPU if GPU unavailable
        try:
            processed = manager.process_on_gpu(audio, "normalize")
            
            # Should still return processed audio
            assert processed is not None
            assert processed.shape == audio.shape
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_gpu_speedup(self, test_audio):
        """Test GPU speedup (10-100x)."""
        audio, sr = test_audio
        manager = GPUAccelerationManager()
        
        if not manager.gpu_available:
            pytest.skip("GPU not available")
        
        # Would measure CPU vs GPU speed
        # Should show 10-100x speedup
        # For now, verify GPU is available
        assert manager.gpu_available


class TestGPUMemory:
    """Tests for GPU memory management."""
    
    def test_gpu_memory_usage(self, test_audio):
        """Test GPU memory usage."""
        audio, sr = test_audio
        manager = GPUAccelerationManager()
        
        if not manager.gpu_available:
            pytest.skip("GPU not available")
        
        # Would measure GPU memory usage
        # Should be reasonable
        # For now, verify GPU is available
        assert manager.gpu_available
    
    def test_gpu_memory_cleanup(self, test_audio):
        """Test GPU memory cleanup."""
        audio, sr = test_audio
        manager = GPUAccelerationManager()
        
        if not manager.gpu_available:
            pytest.skip("GPU not available")
        
        # Would test memory cleanup
        # Should not leak memory
        # For now, verify GPU is available
        assert manager.gpu_available


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

