"""
Performance Tests
Comprehensive performance testing.
"""

import pytest
import numpy as np
import time
from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator


def test_processing_speed_fast_mode():
    """Test processing speed in fast mode."""
    sr = 44100
    duration = 10.0  # 10 seconds
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
    
    engine = MaximumEnhancementEngine(sr=sr)
    
    start_time = time.time()
    processed, _ = engine.process_maximum_quality(audio, mode="fast")
    processing_time = time.time() - start_time
    
    # Should process 10 seconds in <30 seconds (3x real-time)
    assert processing_time < 30.0, f"Processing too slow: {processing_time}s"
    
    # Calculate speed
    speed = duration / processing_time
    assert speed > 0.33, f"Processing speed too low: {speed}x real-time"


def test_processing_speed_maximum_mode():
    """Test processing speed in maximum mode."""
    sr = 44100
    duration = 5.0  # 5 seconds
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
    
    engine = MaximumEnhancementEngine(sr=sr)
    
    start_time = time.time()
    processed, _ = engine.process_maximum_quality(audio, mode="maximum")
    processing_time = time.time() - start_time
    
    # Should process 5 seconds in <60 seconds (12x real-time)
    assert processing_time < 60.0, f"Processing too slow: {processing_time}s"


def test_memory_usage():
    """Test memory usage."""
    import psutil
    import os
    
    process = psutil.Process(os.getpid())
    initial_memory = process.memory_info().rss / 1024 / 1024  # MB
    
    sr = 44100
    duration = 30.0
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
    
    engine = MaximumEnhancementEngine(sr=sr)
    processed, _ = engine.process_maximum_quality(audio, mode="maximum")
    
    final_memory = process.memory_info().rss / 1024 / 1024  # MB
    memory_increase = final_memory - initial_memory
    
    # Memory increase should be reasonable (<2GB for 30s audio)
    assert memory_increase < 2000, f"Memory usage too high: {memory_increase}MB"


def test_concurrent_processing():
    """Test concurrent processing."""
    from concurrent.futures import ThreadPoolExecutor
    
    sr = 44100
    duration = 2.0
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
    
    def process_audio():
        engine = MaximumEnhancementEngine(sr=sr)
        processed, _ = engine.process_maximum_quality(audio, mode="fast")
        return processed is not None
    
    # Process 5 concurrent requests
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(lambda _: process_audio(), range(5)))
    
    # All should succeed
    assert all(results), "Concurrent processing failed"








