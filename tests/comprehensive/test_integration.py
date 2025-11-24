"""
Comprehensive Integration Tests
Tests integration between all systems.
"""

import pytest
import numpy as np
from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator
from modules.performance.maximum_optimizer import MaximumPerformanceOptimizer
from modules.monitoring.advanced_metrics import AdvancedMetricsCollector
from modules.processing.batch_processor import AdvancedBatchProcessor


def test_end_to_end_pipeline():
    """Test complete end-to-end pipeline."""
    # Generate test audio
    sr = 44100
    duration = 3.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
    
    # Initialize orchestrator
    orchestrator = MaximumQualityOrchestrator(sr=sr)
    
    # Process
    processed, report = orchestrator.process_complete_pipeline(audio, mode="maximum")
    
    # Verify
    assert processed is not None
    assert len(processed) == len(audio)
    assert report["final_metrics"]["overall_quality_score"] > 0.7


def test_performance_optimizer_integration():
    """Test performance optimizer integration."""
    sr = 44100
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, 2, int(sr * 2))).astype(np.float32)
    
    optimizer = MaximumPerformanceOptimizer(sr=sr, enable_gpu=False, enable_caching=True)
    processed, report = optimizer.process_optimized(audio, mode="maximum")
    
    assert processed is not None
    assert "from_cache" in report


def test_monitoring_integration():
    """Test monitoring integration."""
    collector = AdvancedMetricsCollector()
    
    # Simulate multiple processings
    for i in range(10):
        collector.record_processing(
            audio_length=2.0,
            processing_time=1.0 + i * 0.1,
            mode="maximum",
            quality_metrics={"quality_score": 0.9 + i * 0.01},
            enhancement_report={"phases": {}},
        )
    
    report = collector.get_comprehensive_report()
    assert report["total_processings"] == 10
    assert "performance" in report
    assert "quality" in report








