#!/usr/bin/env python3
"""
Performance Profiler
Profiles maximum quality processing for optimization.
"""

import sys
import cProfile
import pstats
import io
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import numpy as np
from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine


def generate_test_audio(duration: float = 5.0, sr: int = 44100) -> np.ndarray:
    """Generate test audio."""
    t = np.linspace(0, duration, int(sr * duration))
    audio = (
        0.5 * np.sin(2 * np.pi * 440 * t) +
        0.3 * np.sin(2 * np.pi * 880 * t)
    ).astype(np.float32)
    return audio


def profile_processing(mode: str = "maximum"):
    """Profile maximum quality processing."""
    print(f"Profiling {mode} mode processing...")
    
    # Generate test audio
    audio = generate_test_audio(duration=5.0)
    
    # Initialize engine
    engine = MaximumEnhancementEngine(sr=44100, enable_all_enhancements=True)
    
    # Profile
    profiler = cProfile.Profile()
    profiler.enable()
    
    # Process
    processed, report = engine.process_maximum_quality(audio, mode=mode)
    
    profiler.disable()
    
    # Get stats
    stats_stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stats_stream)
    stats.sort_stats('cumulative')
    stats.print_stats(20)  # Top 20 functions
    
    print(stats_stream.getvalue())
    
    # Save to file
    output_file = f"performance_profile_{mode}.prof"
    profiler.dump_stats(output_file)
    print(f"\nProfile saved to: {output_file}")
    print("View with: python -m pstats performance_profile_{mode}.prof")


def main():
    """Run performance profiling."""
    print("=" * 60)
    print("Performance Profiling - Maximum Quality Processing")
    print("=" * 60)
    print()
    
    for mode in ["fast", "balanced", "maximum"]:
        print(f"\n{'=' * 60}")
        profile_processing(mode)
        print(f"{'=' * 60}\n")


if __name__ == "__main__":
    main()








