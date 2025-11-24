#!/usr/bin/env python3
"""
Maximum Quality Processing Example
Demonstrates how to use the maximum enhancement engine.
"""

import numpy as np
import soundfile as sf
from pathlib import Path

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator
from modules.performance.maximum_optimizer import MaximumPerformanceOptimizer


def example_basic_usage():
    """Basic usage example."""
    print("=" * 60)
    print("Example 1: Basic Maximum Quality Processing")
    print("=" * 60)
    
    # Generate or load audio
    sr = 44100
    duration = 3.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
    
    # Initialize engine
    engine = MaximumEnhancementEngine(sr=sr, enable_all_enhancements=True)
    
    # Process with maximum quality
    processed, report = engine.process_maximum_quality(audio, mode="maximum")
    
    # Check results
    print(f"Input length: {len(audio)} samples")
    print(f"Output length: {len(processed)} samples")
    print(f"Quality Score: {report['metrics']['quality_score']:.3f}")
    print(f"Phase Coherence: {report['metrics']['phase_coherence']:.3f}")
    print(f"Information Preservation: {report['metrics']['information_preservation']:.3f}")
    print("")
    
    return processed


def example_complete_pipeline():
    """Complete pipeline example."""
    print("=" * 60)
    print("Example 2: Complete Maximum Quality Pipeline")
    print("=" * 60)
    
    # Generate audio
    sr = 44100
    duration = 3.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = (
        0.5 * np.sin(2 * np.pi * 440 * t) +
        0.3 * np.sin(2 * np.pi * 880 * t)
    ).astype(np.float32)
    
    # Initialize orchestrator
    orchestrator = MaximumQualityOrchestrator(sr=sr)
    
    # Process through complete pipeline
    processed, report = orchestrator.process_complete_pipeline(
        audio,
        mode="maximum",
        emotion_target={"valence": 0.8, "arousal": 0.7},
    )
    
    # Check results
    final_metrics = report["final_metrics"]
    print(f"Overall Quality Score: {final_metrics['overall_quality_score']:.3f}")
    print(f"Quality Level: {final_metrics['quality_level']}")
    print(f"Phase Coherence: {final_metrics['phase_coherence']:.3f}")
    print(f"Temporal Coherence: {final_metrics['temporal_coherence']:.3f}")
    print("")
    
    return processed


def example_performance_optimized():
    """Performance-optimized example."""
    print("=" * 60)
    print("Example 3: Performance-Optimized Processing")
    print("=" * 60)
    
    # Generate audio
    sr = 44100
    duration = 3.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
    
    # Initialize optimizer
    optimizer = MaximumPerformanceOptimizer(
        sr=sr,
        enable_gpu=True,
        enable_caching=True,
    )
    
    # Process with optimizations
    processed, report = optimizer.process_optimized(audio, mode="maximum")
    
    # Check performance stats
    stats = optimizer.get_performance_stats()
    print(f"GPU Enabled: {stats['gpu_enabled']}")
    print(f"Caching Enabled: {stats['caching_enabled']}")
    print(f"From Cache: {report.get('from_cache', False)}")
    print(f"GPU Accelerated: {report.get('gpu_accelerated', False)}")
    print("")
    
    return processed


def example_different_modes():
    """Different processing modes example."""
    print("=" * 60)
    print("Example 4: Different Processing Modes")
    print("=" * 60)
    
    # Generate audio
    sr = 44100
    duration = 2.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
    
    engine = MaximumEnhancementEngine(sr=sr)
    
    for mode in ["fast", "balanced", "maximum"]:
        processed, report = engine.process_maximum_quality(audio, mode=mode)
        quality = report["metrics"]["quality_score"]
        print(f"{mode:10s}: Quality Score = {quality:.3f}")
    
    print("")


def example_custom_configuration():
    """Custom configuration example."""
    print("=" * 60)
    print("Example 5: Custom Configuration")
    print("=" * 60)
    
    # Generate audio
    sr = 44100
    duration = 2.0
    t = np.linspace(0, duration, int(sr * duration))
    audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
    
    # Custom configuration - enable only specific phases
    enhancement_config = {
        "phase1": True,  # Mathematical Foundations
        "phase2": True,  # Phase & Coherence
        "phase3": False,  # Golden Ratio (disabled)
        "phase4": True,  # Neural & AI
        "phase5": True,  # Micro-Dynamics
        "phase6": False,  # Stem Innovations (requires stems)
        "phase7": True,  # Optimization
    }
    
    engine = MaximumEnhancementEngine(
        sr=sr,
        enable_all_enhancements=False,
        enhancement_config=enhancement_config,
    )
    
    processed, report = engine.process_maximum_quality(audio, mode="maximum")
    
    print(f"Enabled Phases: {sum(enhancement_config.values())}/7")
    print(f"Quality Score: {report['metrics']['quality_score']:.3f}")
    print("")


def main():
    """Run all examples."""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║     MAXIMUM QUALITY PROCESSING EXAMPLES                    ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\n")
    
    examples = [
        example_basic_usage,
        example_complete_pipeline,
        example_performance_optimized,
        example_different_modes,
        example_custom_configuration,
    ]
    
    for example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"Error in {example_func.__name__}: {str(e)}\n")
    
    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)
    print("\n")


if __name__ == "__main__":
    main()








