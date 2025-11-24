#!/usr/bin/env python3
"""
Maximum Quality Validation Script
Validates all maximum enhancements are working correctly.
"""

import sys
import numpy as np
import soundfile as sf
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator


def generate_test_audio(duration: float = 2.0, sr: int = 44100) -> np.ndarray:
    """Generate test audio signal."""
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


def test_maximum_enhancement_engine():
    """Test maximum enhancement engine."""
    print("🧪 Testing Maximum Enhancement Engine...")
    
    engine = MaximumEnhancementEngine(sr=44100, enable_all_enhancements=True)
    audio = generate_test_audio()
    
    # Test all modes
    for mode in ["fast", "balanced", "maximum"]:
        print(f"  Testing {mode} mode...")
        processed, report = engine.process_maximum_quality(audio, mode=mode)
        
        assert processed is not None, f"Processed audio is None in {mode} mode"
        assert len(processed) == len(audio), f"Length mismatch in {mode} mode"
        assert "metrics" in report, f"Metrics missing in {mode} mode"
        
        # Check quality metrics
        metrics = report["metrics"]
        assert "quality_score" in metrics, "Quality score missing"
        assert metrics["quality_score"] > 0.0, "Quality score should be positive"
        
        print(f"    ✓ {mode} mode: Quality score = {metrics['quality_score']:.3f}")
    
    print("  ✓ Maximum Enhancement Engine: PASSED\n")
    return True


def test_maximum_quality_orchestrator():
    """Test maximum quality orchestrator."""
    print("🧪 Testing Maximum Quality Orchestrator...")
    
    orchestrator = MaximumQualityOrchestrator(sr=44100)
    audio = generate_test_audio()
    
    # Test complete pipeline
    processed, report = orchestrator.process_complete_pipeline(
        audio,
        mode="maximum",
    )
    
    assert processed is not None, "Processed audio is None"
    assert len(processed) == len(audio), "Length mismatch"
    assert "final_metrics" in report, "Final metrics missing"
    
    # Check final metrics
    final_metrics = report["final_metrics"]
    assert "overall_quality_score" in final_metrics, "Overall quality score missing"
    assert final_metrics["overall_quality_score"] > 0.0, "Quality score should be positive"
    
    quality_level = final_metrics.get("quality_level", "unknown")
    print(f"  ✓ Quality Level: {quality_level}")
    print(f"  ✓ Quality Score: {final_metrics['overall_quality_score']:.3f}")
    
    print("  ✓ Maximum Quality Orchestrator: PASSED\n")
    return True


def test_quality_guarantees():
    """Test quality guarantees."""
    print("🧪 Testing Quality Guarantees...")
    
    engine = MaximumEnhancementEngine(sr=44100)
    audio = generate_test_audio()
    
    processed, report = engine.process_maximum_quality(audio, mode="maximum")
    metrics = report["metrics"]
    
    # Check guarantees
    phase_coherence = metrics.get("phase_coherence", 0.0)
    assert phase_coherence >= 0.9, f"Phase coherence too low: {phase_coherence}"
    
    information_preservation = metrics.get("information_preservation", 0.0)
    assert information_preservation >= 0.9, f"Information preservation too low: {information_preservation}"
    
    quality_score = metrics.get("quality_score", 0.0)
    assert quality_score >= 0.7, f"Quality score too low: {quality_score}"
    
    print(f"  ✓ Phase Coherence: {phase_coherence:.3f}")
    print(f"  ✓ Information Preservation: {information_preservation:.3f}")
    print(f"  ✓ Quality Score: {quality_score:.3f}")
    
    print("  ✓ Quality Guarantees: PASSED\n")
    return True


def test_all_phases():
    """Test all enhancement phases."""
    print("🧪 Testing All Enhancement Phases...")
    
    engine = MaximumEnhancementEngine(sr=44100)
    audio = generate_test_audio()
    
    processed, report = engine.process_maximum_quality(audio, mode="maximum")
    
    # Check all phases are present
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
        phase_report = phases[phase]
        assert "enhancements" in phase_report, f"Enhancements missing in {phase}"
        assert len(phase_report["enhancements"]) > 0, f"No enhancements applied in {phase}"
        print(f"  ✓ {phase}: {len(phase_report['enhancements'])} enhancements")
    
    print("  ✓ All Phases: PASSED\n")
    return True


def main():
    """Run all validation tests."""
    print("╔════════════════════════════════════════════════════════════╗")
    print("║     MAXIMUM QUALITY VALIDATION                             ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("")
    
    tests = [
        ("Maximum Enhancement Engine", test_maximum_enhancement_engine),
        ("Maximum Quality Orchestrator", test_maximum_quality_orchestrator),
        ("Quality Guarantees", test_quality_guarantees),
        ("All Phases", test_all_phases),
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"  ✗ {test_name}: FAILED - {str(e)}\n")
            failed += 1
    
    print("╔════════════════════════════════════════════════════════════╗")
    print(f"║     VALIDATION COMPLETE                                    ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print(f"")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"")
    
    if failed > 0:
        print("⚠️  Some tests failed. Please review errors above.")
        sys.exit(1)
    else:
        print("🎉 All validation tests passed!")
        sys.exit(0)


if __name__ == "__main__":
    main()








