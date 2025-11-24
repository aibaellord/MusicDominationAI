#!/usr/bin/env python3
"""
Performance Benchmarking Script
Comprehensive performance testing for all components.
"""

import sys
from pathlib import Path
import time
import numpy as np
import psutil
import os

# Add project root
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator
from dsp.realtime.maximum_realtime_engine import RealTimeMaximumQualityEngine


def benchmark_processing_speed():
    """Benchmark processing speed for different modes."""
    print("=" * 60)
    print("PROCESSING SPEED BENCHMARK")
    print("=" * 60)
    
    sr = 44100
    durations = [1.0, 5.0, 10.0, 30.0]  # seconds
    modes = ["fast", "balanced", "maximum"]
    
    orchestrator = MaximumQualityOrchestrator(sr=sr)
    
    results = {}
    
    for duration in durations:
        print(f"\nDuration: {duration}s")
        audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
        
        for mode in modes:
            start_time = time.time()
            try:
                processed, _ = orchestrator.process_complete_pipeline(audio, mode=mode)
                processing_time = time.time() - start_time
                
                speed = duration / processing_time if processing_time > 0 else 0
                
                results[f"{duration}s_{mode}"] = {
                    "processing_time": processing_time,
                    "speed": speed,
                    "real_time_factor": speed,
                }
                
                print(f"  {mode:10s}: {processing_time:6.2f}s ({speed:.2f}x real-time)")
            except Exception as e:
                print(f"  {mode:10s}: ERROR - {e}")
                results[f"{duration}s_{mode}"] = {"error": str(e)}
    
    return results


def benchmark_realtime_latency():
    """Benchmark real-time processing latency."""
    print("\n" + "=" * 60)
    print("REAL-TIME LATENCY BENCHMARK")
    print("=" * 60)
    
    sr = 44100
    buffer_size = 256
    num_buffers = 100
    
    engine = RealTimeMaximumQualityEngine(
        sr=sr,
        buffer_size=buffer_size,
        lookahead_samples=512,
    )
    
    # Generate test buffers
    test_buffer = np.sin(2 * np.pi * 440 * np.linspace(0, buffer_size/sr, buffer_size)).astype(np.float32)
    
    latencies = []
    
    for i in range(num_buffers):
        start_time = time.time()
        processed = engine.process_realtime(test_buffer)
        latency_ms = (time.time() - start_time) * 1000
        latencies.append(latency_ms)
    
    stats = engine.get_latency_stats()
    
    print(f"\nBuffer Size: {buffer_size} samples ({buffer_size/sr*1000:.2f}ms)")
    print(f"Lookahead: {512} samples ({512/sr*1000:.2f}ms)")
    print(f"Average Latency: {np.mean(latencies):.2f}ms")
    print(f"Max Latency: {np.max(latencies):.2f}ms")
    print(f"P95 Latency: {np.percentile(latencies, 95):.2f}ms")
    print(f"P99 Latency: {np.percentile(latencies, 99):.2f}ms")
    
    return {
        "avg_latency_ms": float(np.mean(latencies)),
        "max_latency_ms": float(np.max(latencies)),
        "p95_latency_ms": float(np.percentile(latencies, 95)),
        "p99_latency_ms": float(np.percentile(latencies, 99)),
    }


def benchmark_memory_usage():
    """Benchmark memory usage."""
    print("\n" + "=" * 60)
    print("MEMORY USAGE BENCHMARK")
    print("=" * 60)
    
    process = psutil.Process(os.getpid())
    initial_memory = process.memory_info().rss / 1024 / 1024  # MB
    
    sr = 44100
    duration = 30.0
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
    
    print(f"Initial Memory: {initial_memory:.2f} MB")
    
    # Process with maximum quality
    orchestrator = MaximumQualityOrchestrator(sr=sr)
    processed, _ = orchestrator.process_complete_pipeline(audio, mode="maximum")
    
    final_memory = process.memory_info().rss / 1024 / 1024  # MB
    memory_increase = final_memory - initial_memory
    
    print(f"Final Memory: {final_memory:.2f} MB")
    print(f"Memory Increase: {memory_increase:.2f} MB")
    print(f"Memory per Second: {memory_increase/duration:.2f} MB/s")
    
    return {
        "initial_memory_mb": initial_memory,
        "final_memory_mb": final_memory,
        "memory_increase_mb": memory_increase,
        "memory_per_second_mb": memory_increase / duration,
    }


def benchmark_concurrent_processing():
    """Benchmark concurrent processing."""
    print("\n" + "=" * 60)
    print("CONCURRENT PROCESSING BENCHMARK")
    print("=" * 60)
    
    from concurrent.futures import ThreadPoolExecutor
    
    sr = 44100
    duration = 2.0
    audio = np.sin(2 * np.pi * 440 * np.linspace(0, duration, int(sr * duration))).astype(np.float32)
    
    def process_audio():
        engine = MaximumEnhancementEngine(sr=sr)
        start_time = time.time()
        processed, _ = engine.process_maximum_quality(audio, mode="fast")
        processing_time = time.time() - start_time
        return processing_time
    
    num_concurrent = [1, 2, 4, 8]
    results = {}
    
    for num in num_concurrent:
        print(f"\nConcurrent Requests: {num}")
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=num) as executor:
            times = list(executor.map(lambda _: process_audio(), range(num)))
        
        total_time = time.time() - start_time
        avg_time = np.mean(times)
        
        results[f"{num}_concurrent"] = {
            "total_time": total_time,
            "avg_processing_time": avg_time,
            "throughput": num / total_time,
        }
        
        print(f"  Total Time: {total_time:.2f}s")
        print(f"  Avg Processing Time: {avg_time:.2f}s")
        print(f"  Throughput: {num/total_time:.2f} requests/s")
    
    return results


def main():
    """Run all benchmarks."""
    print("\n" + "=" * 60)
    print("AURORAMAXIMUS PERFORMANCE BENCHMARK")
    print("=" * 60)
    
    all_results = {}
    
    try:
        # Processing speed
        all_results["processing_speed"] = benchmark_processing_speed()
    except Exception as e:
        print(f"ERROR in processing speed benchmark: {e}")
        all_results["processing_speed"] = {"error": str(e)}
    
    try:
        # Real-time latency
        all_results["realtime_latency"] = benchmark_realtime_latency()
    except Exception as e:
        print(f"ERROR in real-time latency benchmark: {e}")
        all_results["realtime_latency"] = {"error": str(e)}
    
    try:
        # Memory usage
        all_results["memory_usage"] = benchmark_memory_usage()
    except Exception as e:
        print(f"ERROR in memory usage benchmark: {e}")
        all_results["memory_usage"] = {"error": str(e)}
    
    try:
        # Concurrent processing
        all_results["concurrent_processing"] = benchmark_concurrent_processing()
    except Exception as e:
        print(f"ERROR in concurrent processing benchmark: {e}")
        all_results["concurrent_processing"] = {"error": str(e)}
    
    # Summary
    print("\n" + "=" * 60)
    print("BENCHMARK SUMMARY")
    print("=" * 60)
    print("\nAll benchmarks completed. Check results above for details.")
    
    return all_results


if __name__ == "__main__":
    main()








