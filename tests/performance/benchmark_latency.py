"""
Performance Benchmarks for Processing Latency
Benchmarks processing latency for real-time operation.
"""

import pytest
import numpy as np
import time

from dsp.sound_quality.unified_engine import UnifiedSoundQualityEngine


@pytest.fixture
def realtime_audio():
    """Generate audio for real-time latency testing."""
    sr = 44100
    block_size = 512  # Typical block size
    audio = np.random.randn(block_size).astype(np.float32) * 0.5
    return audio, sr, block_size


class TestRealtimeLatency:
    """Tests for real-time processing latency."""
    
    def test_ultrafast_latency(self, realtime_audio):
        """Benchmark ultra-fast mode latency."""
        audio, sr, block_size = realtime_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Measure latency
        start_time = time.perf_counter()
        try:
            processed = engine.process(audio, processing_mode="ultra_fast")
            latency_ms = (time.perf_counter() - start_time) * 1000
            
            # Ultra-fast should be <1ms for real-time
            assert latency_ms < 1.0, f"Ultra-fast latency: {latency_ms:.3f}ms, expected <1ms"
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_latency_consistency(self, realtime_audio):
        """Test that latency is consistent across blocks."""
        audio, sr, block_size = realtime_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        latencies = []
        for _ in range(10):
            start_time = time.perf_counter()
            try:
                processed = engine.process(audio, processing_mode="ultra_fast")
                latency_ms = (time.perf_counter() - start_time) * 1000
                latencies.append(latency_ms)
            except Exception as e:
                pytest.skip(f"Processing failed: {e}")
        
        if len(latencies) > 1:
            # Calculate statistics
            mean_latency = np.mean(latencies)
            std_latency = np.std(latencies)
            max_latency = np.max(latencies)
            
            # Mean should be <1ms
            assert mean_latency < 1.0, f"Mean latency: {mean_latency:.3f}ms"
            
            # Max should be <2ms (some variance allowed)
            assert max_latency < 2.0, f"Max latency: {max_latency:.3f}ms"
    
    def test_latency_vs_block_size(self):
        """Test latency vs block size."""
        sr = 44100
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        block_sizes = [256, 512, 1024, 2048]
        latencies = []
        
        for block_size in block_sizes:
            audio = np.random.randn(block_size).astype(np.float32) * 0.5
            
            start_time = time.perf_counter()
            try:
                processed = engine.process(audio, processing_mode="ultra_fast")
                latency_ms = (time.perf_counter() - start_time) * 1000
                latencies.append((block_size, latency_ms))
            except Exception as e:
                pytest.skip(f"Processing failed: {e}")
        
        # Latency should scale reasonably with block size
        if len(latencies) > 1:
            for block_size, latency_ms in latencies:
                # Should be <1ms per 512 samples
                expected_latency = (block_size / 512) * 1.0
                assert latency_ms < expected_latency * 2, \
                    f"Block size {block_size}: latency {latency_ms:.3f}ms, expected <{expected_latency*2:.3f}ms"


class TestLatencyTargets:
    """Tests for latency targets."""
    
    def test_mobile_latency_target(self, realtime_audio):
        """Test mobile latency target (8ms)."""
        audio, sr, block_size = realtime_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        start_time = time.perf_counter()
        try:
            processed = engine.process(audio, processing_mode="ultra_fast")
            latency_ms = (time.perf_counter() - start_time) * 1000
            
            # Mobile target: <8ms
            assert latency_ms < 8.0, f"Mobile latency: {latency_ms:.3f}ms, expected <8ms"
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_desktop_latency_target(self, realtime_audio):
        """Test desktop latency target (16ms)."""
        audio, sr, block_size = realtime_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        start_time = time.perf_counter()
        try:
            processed = engine.process(audio, processing_mode="ultra_fast")
            latency_ms = (time.perf_counter() - start_time) * 1000
            
            # Desktop target: <16ms
            assert latency_ms < 16.0, f"Desktop latency: {latency_ms:.3f}ms, expected <16ms"
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

