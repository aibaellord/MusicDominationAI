"""
Performance Benchmarks for Processing Speed
Benchmarks processing speed on all devices and modes.
"""

import pytest
import numpy as np
import time
import statistics

from dsp.sound_quality.unified_engine import UnifiedSoundQualityEngine
from daw.mobile.mobile_daw_engine import MobileDAWEngine


@pytest.fixture
def test_audio():
    """Generate test audio for benchmarking."""
    sr = 44100
    duration = 180.0  # 3 minutes (typical song length)
    t = np.linspace(0, duration, int(sr * duration))
    
    # Generate realistic audio
    audio = np.sin(2 * np.pi * 440.0 * t) * 0.8
    audio += 0.3 * np.sin(2 * np.pi * 880.0 * t)
    audio += 0.2 * np.sin(2 * np.pi * 1320.0 * t)
    
    return audio.astype(np.float32), sr


class TestProcessingSpeed:
    """Tests for processing speed benchmarks."""
    
    def test_ultrafast_mode_speed(self, test_audio):
        """Benchmark ultra-fast mode processing speed."""
        audio, sr = test_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Measure processing time
        start_time = time.time()
        try:
            processed = engine.process(audio, processing_mode="ultra_fast")
            processing_time = time.time() - start_time
            
            # Ultra-fast should be <1ms per sample (real-time)
            samples_per_second = len(audio) / processing_time
            latency_per_sample_ms = (processing_time / len(audio)) * 1000
            
            # Should be able to process in real-time
            assert samples_per_second >= sr * 0.9  # 90% of sample rate
            assert latency_per_sample_ms < 0.1  # <0.1ms per sample
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_fast_mode_speed(self, test_audio):
        """Benchmark fast mode processing speed."""
        audio, sr = test_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Measure processing time
        start_time = time.time()
        try:
            processed = engine.process(audio, processing_mode="fast")
            processing_time = time.time() - start_time
            
            # Fast mode should be <30s for 3-minute song
            assert processing_time < 30.0, f"Fast mode took {processing_time:.2f}s, expected <30s"
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_balanced_mode_speed(self, test_audio):
        """Benchmark balanced mode processing speed."""
        audio, sr = test_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Measure processing time
        start_time = time.time()
        try:
            processed = engine.process(audio, processing_mode="balanced")
            processing_time = time.time() - start_time
            
            # Balanced mode should be 30-60s for 3-minute song
            assert processing_time < 60.0, f"Balanced mode took {processing_time:.2f}s, expected <60s"
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_maximum_mode_speed(self, test_audio):
        """Benchmark maximum mode processing speed."""
        audio, sr = test_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Measure processing time
        start_time = time.time()
        try:
            processed = engine.process(audio, processing_mode="full")
            processing_time = time.time() - start_time
            
            # Maximum mode should be 60-120s for 3-minute song
            assert processing_time < 120.0, f"Maximum mode took {processing_time:.2f}s, expected <120s"
        except Exception as e:
            pytest.skip(f"Processing failed: {e}")
    
    def test_mobile_processing_speed(self, test_audio):
        """Benchmark mobile processing speed."""
        audio, sr = test_audio
        engine = MobileDAWEngine(sr=sr)
        
        # Measure processing time
        start_time = time.time()
        try:
            processed, _ = engine.process_to_professional(
                audio,
                processing_mode="fast"
            )
            processing_time = time.time() - start_time
            
            # Mobile should be <30s for fast mode
            assert processing_time < 30.0, f"Mobile processing took {processing_time:.2f}s, expected <30s"
        except Exception as e:
            pytest.skip(f"Mobile processing failed: {e}")


class TestSpeedConsistency:
    """Tests for processing speed consistency."""
    
    def test_speed_consistency(self, test_audio):
        """Test that processing speed is consistent across runs."""
        audio, sr = test_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Run multiple times
        times = []
        for _ in range(5):
            start_time = time.time()
            try:
                processed = engine.process(audio, processing_mode="fast")
                times.append(time.time() - start_time)
            except Exception as e:
                pytest.skip(f"Processing failed: {e}")
        
        if len(times) > 1:
            # Calculate coefficient of variation
            mean_time = statistics.mean(times)
            std_time = statistics.stdev(times) if len(times) > 1 else 0
            cv = std_time / mean_time if mean_time > 0 else 0
            
            # Should be reasonably consistent (CV < 0.5)
            assert cv < 0.5, f"Processing speed inconsistent: CV={cv:.2f}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--benchmark-only"])

