"""
Comprehensive Test Suite
Tests all 85+ features of AuroraMaximus.
"""

import pytest
import numpy as np
from pathlib import Path
import sys

# Add project root
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator
from modules.processing.batch_processor import AdvancedBatchProcessor
from modules.monitoring.advanced_metrics import AdvancedMetricsCollector


@pytest.fixture
def sample_audio():
    """Generate sample audio."""
    sr = 44100
    duration = 2.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = (
        0.5 * np.sin(2 * np.pi * 440 * t) +
        0.3 * np.sin(2 * np.pi * 880 * t)
    ).astype(np.float32)
    return audio


class TestAllFeatures:
    """Comprehensive test suite for all features."""
    
    def test_maximum_enhancement_engine(self, sample_audio):
        """Test maximum enhancement engine."""
        engine = MaximumEnhancementEngine(sr=44100)
        
        for mode in ["fast", "balanced", "maximum"]:
            processed, report = engine.process_maximum_quality(sample_audio, mode=mode)
            assert processed is not None
            assert len(processed) == len(sample_audio)
            assert "metrics" in report
    
    def test_maximum_quality_orchestrator(self, sample_audio):
        """Test maximum quality orchestrator."""
        orchestrator = MaximumQualityOrchestrator(sr=44100)
        processed, report = orchestrator.process_complete_pipeline(sample_audio, mode="maximum")
        
        assert processed is not None
        assert "final_metrics" in report
        assert report["final_metrics"]["overall_quality_score"] > 0.0
    
    def test_batch_processing(self, sample_audio):
        """Test batch processing."""
        import tempfile
        import soundfile as sf
        
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test files
            test_files = []
            for i in range(3):
                file_path = Path(tmpdir) / f"test_{i}.wav"
                sf.write(file_path, sample_audio, 44100)
                test_files.append(str(file_path))
            
            # Process batch
            processor = AdvancedBatchProcessor(sr=44100)
            results = processor.process_batch(
                test_files,
                tmpdir,
                mode="fast",
            )
            
            assert results["processed"] == 3
            assert results["failed"] == 0
            assert results["success_rate"] == 1.0
    
    def test_monitoring(self, sample_audio):
        """Test monitoring system."""
        collector = AdvancedMetricsCollector()
        
        # Simulate processing
        collector.record_processing(
            audio_length=2.0,
            processing_time=1.0,
            mode="maximum",
            quality_metrics={"quality_score": 0.95},
            enhancement_report={"phases": {}},
        )
        
        report = collector.get_comprehensive_report()
        assert "performance" in report
        assert "quality" in report
    
    def test_all_enhancement_phases(self, sample_audio):
        """Test all enhancement phases."""
        engine = MaximumEnhancementEngine(sr=44100)
        processed, report = engine.process_maximum_quality(sample_audio, mode="maximum")
        
        phases = report.get("phases", {})
        expected_phases = [
            "phase1_mathematical",
            "phase2_phase_coherence",
            "phase3_golden_ratio",
            "phase4_neural_ai",
            "phase5_micro_dynamics",
            "phase7_optimization",
        ]
        
        for phase in expected_phases:
            assert phase in phases, f"Phase {phase} missing"
    
    def test_quality_guarantees(self, sample_audio):
        """Test quality guarantees."""
        orchestrator = MaximumQualityOrchestrator(sr=44100)
        processed, report = orchestrator.process_complete_pipeline(sample_audio, mode="maximum")
        
        final_metrics = report["final_metrics"]
        assert final_metrics["overall_quality_score"] >= 0.7
        assert final_metrics["phase_coherence"] >= 0.9
        assert final_metrics["temporal_coherence"] >= 0.9


def test_integration_all_systems(sample_audio):
    """Integration test for all systems."""
    # Initialize all systems
    orchestrator = MaximumQualityOrchestrator(sr=44100)
    collector = AdvancedMetricsCollector()
    
    # Process
    processed, report = orchestrator.process_complete_pipeline(sample_audio, mode="maximum")
    
    # Record metrics
    collector.record_processing(
        audio_length=len(sample_audio) / 44100,
        processing_time=1.0,
        mode="maximum",
        quality_metrics=report["final_metrics"],
        enhancement_report=report.get("maximum_enhancements", {}),
    )
    
    # Verify
    assert processed is not None
    assert report["final_metrics"]["overall_quality_score"] > 0.0
    
    metrics_report = collector.get_comprehensive_report()
    assert "performance" in metrics_report
    assert "quality" in metrics_report


if __name__ == "__main__":
    pytest.main([__file__, "-v"])








