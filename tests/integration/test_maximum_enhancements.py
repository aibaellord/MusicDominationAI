"""
Integration Tests for Maximum Enhancement Engine
Tests all 23 enhancements working together.
"""

import pytest
import numpy as np
from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator


@pytest.fixture
def sample_audio():
    """Generate sample audio for testing."""
    sr = 44100
    duration = 2.0
    t = np.linspace(0, duration, int(sr * duration))
    
    # Generate test signal
    audio = (
        0.5 * np.sin(2 * np.pi * 440 * t) +  # A4
        0.3 * np.sin(2 * np.pi * 880 * t) +  # A5
        0.2 * np.sin(2 * np.pi * 1320 * t)   # E6
    )
    
    # Normalize
    audio = audio / np.max(np.abs(audio)) * 0.8
    
    return audio.astype(np.float32)


@pytest.fixture
def enhancement_engine():
    """Create enhancement engine instance."""
    return MaximumEnhancementEngine(sr=44100, enable_all_enhancements=True)


@pytest.fixture
def orchestrator():
    """Create orchestrator instance."""
    return MaximumQualityOrchestrator(sr=44100, enable_maximum_enhancements=True)


def test_phase1_mathematical_enhancements(enhancement_engine, sample_audio):
    """Test Phase 1: Mathematical Foundations."""
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio, mode="maximum"
    )
    
    assert audio is not None
    assert len(audio) == len(sample_audio)
    assert "phase1_mathematical" in report["phases"]
    assert len(report["phases"]["phase1_mathematical"]["enhancements"]) > 0


def test_phase2_phase_coherence(enhancement_engine, sample_audio):
    """Test Phase 2: Phase & Coherence."""
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio, mode="maximum"
    )
    
    assert "phase2_phase_coherence" in report["phases"]
    phase_report = report["phases"]["phase2_phase_coherence"]
    assert len(phase_report["enhancements"]) > 0


def test_phase3_golden_ratio(enhancement_engine, sample_audio):
    """Test Phase 3: Golden Ratio & Fractal."""
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio, mode="maximum"
    )
    
    assert "phase3_golden_ratio" in report["phases"]
    phi_report = report["phases"]["phase3_golden_ratio"]
    assert len(phi_report["enhancements"]) > 0


def test_phase4_neural_ai(enhancement_engine, sample_audio):
    """Test Phase 4: Neural & AI."""
    emotion_vector = {"valence": 0.7, "arousal": 0.6}
    
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio,
        mode="maximum",
        emotion_vector=emotion_vector,
    )
    
    assert "phase4_neural_ai" in report["phases"]
    neural_report = report["phases"]["phase4_neural_ai"]
    assert len(neural_report["enhancements"]) > 0


def test_phase5_micro_dynamics(enhancement_engine, sample_audio):
    """Test Phase 5: Micro-Dynamics & Transients."""
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio, mode="maximum"
    )
    
    assert "phase5_micro_dynamics" in report["phases"]
    dynamics_report = report["phases"]["phase5_micro_dynamics"]
    assert len(dynamics_report["enhancements"]) > 0


def test_phase6_stem_innovations(enhancement_engine, sample_audio):
    """Test Phase 6: Stem Innovations."""
    stems = {
        "vocals": sample_audio * 0.5,
        "drums": sample_audio * 0.3,
        "bass": sample_audio * 0.2,
    }
    
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio,
        mode="maximum",
        stems=stems,
    )
    
    assert "phase6_stem_innovations" in report["phases"]
    stem_report = report["phases"]["phase6_stem_innovations"]
    assert "arrangements" in stem_report


def test_complete_pipeline(orchestrator, sample_audio):
    """Test complete maximum quality pipeline."""
    audio, report = orchestrator.process_complete_pipeline(
        sample_audio,
        mode="maximum",
    )
    
    assert audio is not None
    assert len(audio) == len(sample_audio)
    assert "input_analysis" in report
    assert "maximum_enhancements" in report
    assert "master_processing" in report
    assert "final_metrics" in report
    
    # Check quality metrics
    final_metrics = report["final_metrics"]
    assert "overall_quality_score" in final_metrics
    assert final_metrics["overall_quality_score"] > 0.0


def test_quality_metrics(enhancement_engine, sample_audio):
    """Test quality metrics calculation."""
    audio, report = enhancement_engine.process_maximum_quality(
        sample_audio, mode="maximum"
    )
    
    metrics = report["metrics"]
    assert "phase_coherence" in metrics
    assert "information_preservation" in metrics
    assert "temporal_coherence" in metrics
    assert "quality_score" in metrics
    
    # Quality should be high
    assert metrics["quality_score"] > 0.7


def test_different_modes(enhancement_engine, sample_audio):
    """Test different processing modes."""
    for mode in ["fast", "balanced", "maximum"]:
        audio, report = enhancement_engine.process_maximum_quality(
            sample_audio, mode=mode
        )
        
        assert audio is not None
        assert len(audio) == len(sample_audio)
        assert len(report["phases"]) > 0


def test_stereo_processing(enhancement_engine):
    """Test stereo audio processing."""
    sr = 44100
    duration = 1.0
    t = np.linspace(0, duration, int(sr * duration))
    
    left = np.sin(2 * np.pi * 440 * t).astype(np.float32)
    right = np.sin(2 * np.pi * 880 * t).astype(np.float32)
    stereo = np.column_stack([left, right])
    
    audio, report = enhancement_engine.process_maximum_quality(
        stereo, mode="maximum"
    )
    
    assert audio.ndim == 2
    assert audio.shape[1] == 2
    assert len(audio) == len(stereo)


def test_enhancement_capabilities(enhancement_engine):
    """Test enhancement capabilities reporting."""
    capabilities = enhancement_engine.get_enhancement_capabilities()
    
    assert "total_enhancements" in capabilities
    assert capabilities["total_enhancements"] == 23
    assert "phases" in capabilities
    assert len(capabilities["phases"]) == 7
    assert "modes" in capabilities
    assert "expected_improvements" in capabilities








